from agent import (HANDLED, branch_name, build_review, collect, diff_lines, guard, lint_set, listings_of, plan_replies,
                   preflight)
from status import Row

ROWS = [
    Row("ch01-03-hello-cargo.md", "yoxlanılıb", "x"),
    Row("ch02-00-guessing-game-tutorial.md", "başlanmayıb", "x"),
    Row("ch03-00-common-programming-concepts.md", "qaralama", "x"),
    Row("ch03-01-variables-and-mutability.md", "başlanmayıb", "x"),
    Row("ch03-02-data-types.md", "başlanmayıb", "x"),
    Row("foreword.md", "yoxlanılıb", "x"),
]


def test_preflight_ok_and_branch():
    assert preflight("ch03-01-variables-and-mutability.md", ROWS) == []
    assert branch_name("ch03-01-variables-and-mutability.md") == "translate/ch03-01-variables-and-mutability"


def test_preflight_needs_earlier_subchapters_first():
    problems = preflight("ch03-02-data-types.md", ROWS)
    assert any("ch03-01" in p for p in problems)


def test_preflight_rejects_started_and_unknown():
    assert preflight("ch03-00-common-programming-concepts.md", ROWS)
    assert preflight("nope.md", ROWS)


def test_lint_set_is_translated_chapter_files_plus_target():
    assert lint_set("ch03-01-variables-and-mutability.md", ROWS) == [
        "ch03-00-common-programming-concepts.md", "ch03-01-variables-and-mutability.md"]


def test_listings_of():
    md = ("{{#rustdoc_include ../listings/ch03-x/listing-03-01/src/main.rs}}\n"
          "{{#include ../listings/ch03-x/listing-03-01/output.txt}}\n"
          "{{#include ../listings/ch03-x/no-listing-02/src/main.rs:here}}\n")
    assert listings_of(md) == ["ch03-x/listing-03-01", "ch03-x/no-listing-02"]


DIFF = """diff --git a/rustbook-az/src/a.md b/rustbook-az/src/a.md
--- a/rustbook-az/src/a.md
+++ b/rustbook-az/src/a.md
@@ -3,4 +3,5 @@ heading
 context three
-old four
+new four
+new five
 context six
"""


def test_diff_lines_right_side():
    assert diff_lines(DIFF) == {"rustbook-az/src/a.md": {3, 4, 5, 6}}


def test_build_review_moves_out_of_diff_comments_to_body():
    review = {"body": "Ümumi", "comments": [
        {"path": "rustbook-az/src/a.md", "line": 4, "body": "ok"},
        {"path": "rustbook-az/src/a.md", "line": 40, "body": "far away"},
        {"path": "rustbook-az/src/a.md", "start_line": 3, "line": 5, "body": "range"},
    ]}
    p = build_review(review, DIFF)
    assert [c["line"] for c in p["comments"]] == [4, 5]
    assert p["comments"][1]["start_line"] == 3 and p["comments"][1]["side"] == "RIGHT"
    assert "far away" in p["body"] and p["event"] == "COMMENT"


def _c(cid, login, body="", at="2026-01-01T00:00:00Z", reply_to=None, path="rustbook-az/src/a.md", line=4):
    return {"id": cid, "user": {"login": login}, "body": body, "created_at": at,
            "in_reply_to_id": reply_to, "path": path, "line": line}


def test_collect_decisions():
    comments = [
        _c(1, "github-actions[bot]", "calque", "2026-01-01T01:00:00Z"),
        _c(2, "github-actions[bot]", "comma", "2026-01-01T01:01:00Z"),
        _c(3, "github-actions[bot]", "term", "2026-01-01T01:02:00Z"),
        _c(4, "github-actions[bot]", "nobody looked", "2026-01-01T01:03:00Z"),
        _c(5, "me", "my own remark", "2026-01-01T02:00:00Z"),
        _c(6, "me", "use X instead", "2026-01-01T02:01:00Z", reply_to=3),
    ]
    votes = {1: [{"user": {"login": "me"}, "content": "+1"}],
             2: [{"user": {"login": "me"}, "content": "-1"}, {"user": {"login": "other"}, "content": "+1"}]}
    out = collect(comments, [_c(9, "me", "/apply"), _c(10, "me", "general note")], [], "me",
                  lambda cid: votes.get(cid, []))
    got = {i["id"]: i["decision"] for i in out["items"]}
    assert got == {1: "apply", 2: "skip", 3: "owner-note", 4: "undecided", 5: "apply"}
    assert next(i for i in out["items"] if i["id"] == 3)["owner_notes"] == ["use X instead"]
    assert out["general"] == ["general note"]


def test_collect_skips_handled_threads_unless_owner_wrote_after():
    comments = [
        _c(1, "github-actions[bot]", "calque", "2026-01-01T01:00:00Z"),
        _c(2, "github-actions[bot]", f"done {HANDLED}", "2026-01-01T03:00:00Z", reply_to=1),
        _c(3, "github-actions[bot]", "other", "2026-01-01T01:01:00Z"),
        _c(4, "github-actions[bot]", f"done {HANDLED}", "2026-01-01T03:00:00Z", reply_to=3),
        _c(5, "me", "not quite, use Y", "2026-01-01T04:00:00Z", reply_to=3),
    ]
    issue = [_c(7, "me", "old note", "2026-01-01T02:00:00Z"),
             _c(8, "github-actions[bot]", f"summary {HANDLED}", "2026-01-01T03:00:00Z"),
             _c(9, "me", "new note", "2026-01-01T05:00:00Z")]
    out = collect(comments, issue, [], "me", lambda cid: [])
    assert [(i["id"], i["decision"]) for i in out["items"]] == [(3, "owner-note")]
    assert out["general"] == ["new note"]


def test_plan_replies_defaults_and_marker():
    fb = {"items": [{"id": 1, "decision": "apply"}, {"id": 2, "decision": "skip"}]}
    out = dict(plan_replies(fb, {"1": "Düzəldildi: X → Y."}))
    assert out[1].startswith("Düzəldildi") and HANDLED in out[1]
    assert "saxlanıldı" in out[2] and HANDLED in out[2]


def test_guard():
    porcelain = (" M rustbook-az/src/ch02-00-guessing-game-tutorial.md\n"
                 " M GLOSSARY.md\n"
                 "?? rustbook-az/listings/ch02-x/listing-02-01/src/main.rs\n"
                 " M STYLE.md\n"
                 " M rustbook-en\n")
    assert guard("translate", porcelain) == ["STYLE.md", "rustbook-en"]
    assert guard("apply", porcelain) == ["rustbook-en"]
