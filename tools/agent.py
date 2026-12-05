#!/usr/bin/env python3
"""Deterministic helpers for the translation / review agents in GitHub Actions.

The agents (Claude) only read and write files. Everything that touches GitHub or git
goes through this script, so it is predictable and testable.

    python tools/agent.py preflight <file>          # can <file> be translated now? prints the branch name
    python tools/agent.py checks <file>             # all checks for <file>, lint over its whole chapter
    python tools/agent.py listings <file>           # listing directories <file> includes
    python tools/agent.py appendix                  # regenerate rustbook-az/src/appendix-08-glossary.md
    python tools/agent.py guard translate|apply     # fail if the agent changed paths outside its allowed set
    python tools/agent.py post-review <pr> <json>   # post Claude's review as one PR review with inline comments
    python tools/agent.py collect <pr> <owner> <out.json>   # what the owner decided on the review
    python tools/agent.py post-replies <pr> <feedback.json> <replies.json>

`gh` must be authenticated (GH_TOKEN) and GITHUB_REPOSITORY set for the GitHub commands.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from status import DRAFT, NOT_STARTED, STATUS_PATH, load_rows  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
AZ_SRC = ROOT / "rustbook-az" / "src"
HANDLED = "<!-- agent:handled -->"  # marker in the translator's replies, so a second /apply skips handled threads
INCLUDE_RE = re.compile(r"\{\{#(?:rustdoc_)?include \.\./listings/([^/}]+/[^/}]+)/")


# ---------------------------------------------------------------- chapter / preflight

def chapter_of(name: str) -> str:
    m = re.match(r"(ch\d+)-", name)
    return m.group(1) if m else name


def chapter_files(name: str, rows) -> list[str]:
    """Files of `name`'s chapter in book order (chNN-00, chNN-01, …)."""
    ch = chapter_of(name)
    return sorted(r.file for r in rows if chapter_of(r.file) == ch)


def branch_name(name: str) -> str:
    return "translate/" + name.removesuffix(".md")


def preflight(name: str, rows) -> list[str]:
    """Reasons why `name` cannot be translated now (empty list = go)."""
    by_file = {r.file: r for r in rows}
    if name not in by_file:
        return [f"`{name}` TRANSLATION_STATUS.md-də yoxdur"]
    problems = []
    if by_file[name].status != NOT_STARTED:
        problems.append(f"`{name}` artıq `{by_file[name].status}` statusundadır")
    if not name.startswith("ch"):
        return problems
    for earlier in chapter_files(name, rows):
        if earlier == name:
            break
        if by_file[earlier].status == NOT_STARTED:
            problems.append(f"əvvəlcə `{earlier}` tərcümə olunub merge edilməlidir "
                            "(ilk işlənmə qaydası fəsil üzrə izlənir)")
    return problems


def listings_of(md: str) -> list[str]:
    """Listing directories (relative to rustbook-az/listings) a chapter file includes."""
    return sorted(set(INCLUDE_RE.findall(md)))


def lint_set(name: str, rows) -> list[str]:
    """Files to lint together with `name`: its chapter's translated files plus `name` itself."""
    by_file = {r.file: r for r in rows}
    return [f for f in chapter_files(name, rows) if f == name or by_file[f].status != NOT_STARTED]


def run_checks(name: str, build: bool = True) -> int:
    rows = load_rows(STATUS_PATH)
    py = sys.executable
    lint = [str(AZ_SRC / f) for f in lint_set(name, rows)] if name.startswith("ch") else [str(AZ_SRC / name)]
    steps = [
        [py, "tools/check_chapter.py", str(AZ_SRC / name)],
        [py, "tools/check_listings.py"],
        [py, "tools/glossary.py", "check"],
        [py, "tools/glossary.py", "lint", *lint],
    ]
    failed = 0
    for cmd in steps:
        print("$", " ".join(cmd[1:]), flush=True)
        failed |= subprocess.run(cmd, cwd=ROOT).returncode != 0
    appendix = subprocess.run([py, "tools/glossary.py", "appendix"], cwd=ROOT, capture_output=True, text=True).stdout
    if appendix != (AZ_SRC / "appendix-08-glossary.md").read_text(encoding="utf-8"):
        print("appendix-08-glossary.md köhnədir: python tools/glossary.py appendix > rustbook-az/src/appendix-08-glossary.md")
        failed = 1
    if build:
        print("$ mdbook build rustbook-az", flush=True)
        failed |= subprocess.run(["mdbook", "build", "rustbook-az"], cwd=ROOT).returncode != 0
    if {r.status for r in rows if r.file == name} == {NOT_STARTED}:
        print(f"`{name}` hələ `{NOT_STARTED}`: python tools/status.py set {name} {DRAFT}")
        failed = 1
    return failed


ALLOWED = {
    # paths an agent may change, per workflow (prefix match)
    "translate": ("rustbook-az/src/", "rustbook-az/listings/", "rustbook-az/TRANSLATION_STATUS.md", "GLOSSARY.md"),
    "apply": ("rustbook-az/src/", "rustbook-az/listings/", "rustbook-az/TRANSLATION_STATUS.md", "GLOSSARY.md",
              "STYLE.md", ".claude/skills/rust-book-az/"),
}


def changed_paths(porcelain: str) -> list[str]:
    """Paths from `git status --porcelain` (renames give the new path)."""
    out = []
    for line in porcelain.splitlines():
        if len(line) > 3:
            out.append(line[3:].split(" -> ")[-1].strip('"'))
    return out


def guard(mode: str, porcelain: str) -> list[str]:
    """Changed paths the agent was not allowed to touch."""
    return [p for p in changed_paths(porcelain) if not p.startswith(ALLOWED[mode])]


# ---------------------------------------------------------------- diff / review

HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def diff_lines(diff: str) -> dict[str, set[int]]:
    """Lines on the new (RIGHT) side of a unified diff that a review comment may target."""
    out: dict[str, set[int]] = {}
    path, line = None, 0
    for raw in diff.split("\n"):
        if raw.startswith("+++ "):
            p = raw[4:]
            path = p[2:] if p.startswith("b/") else None
            if path:
                out.setdefault(path, set())
            continue
        if raw.startswith("--- ") or raw.startswith("diff --git"):
            continue
        m = HUNK_RE.match(raw)
        if m:
            line = int(m.group(1))
            continue
        if path is None or not raw:
            continue
        if raw[0] in "+ ":
            out[path].add(line)
            line += 1
        # "-" lines exist only on the old side; "\" is "No newline at end of file"
    return out


def _valid(c: dict, lines: dict[str, set[int]]) -> bool:
    ok = c.get("path") in lines and isinstance(c.get("line"), int) and c["line"] in lines[c["path"]]
    if ok and isinstance(c.get("start_line"), int):
        ok = c["start_line"] < c["line"] and c["start_line"] in lines[c["path"]]
    return ok


def build_review(review: dict, diff: str) -> dict:
    """GitHub review payload: comments on lines outside the diff move into the body instead of failing."""
    lines = diff_lines(diff)
    comments, loose = [], []
    for c in review.get("comments", []):
        if _valid(c, lines):
            item = {"path": c["path"], "line": c["line"], "side": "RIGHT", "body": c["body"]}
            if isinstance(c.get("start_line"), int):
                item.update(start_line=c["start_line"], start_side="RIGHT")
            comments.append(item)
        else:
            loose.append(f"- **{c.get('path')}:{c.get('line')}** — {c.get('body', '').strip()}")
    body = review.get("body", "").strip()
    if loose:
        body += "\n\n### Sətrə bağlana bilməyən qeydlər\n\n" + "\n".join(loose)
    return {"event": "COMMENT", "body": body or "Avtomatik yoxlama.", "comments": comments}


# ---------------------------------------------------------------- GitHub I/O

def gh_json(args: list[str]):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, check=True)
    return json.loads(r.stdout) if r.stdout.strip() else None


def gh_paginated(path: str) -> list:
    r = subprocess.run(["gh", "api", "--paginate", "--slurp", path], capture_output=True, text=True, check=True)
    return [x for page in json.loads(r.stdout) for x in page]


def repo() -> str:
    return os.environ["GITHUB_REPOSITORY"]


# ---------------------------------------------------------------- collect the owner's decisions

def collect(comments: list[dict], issue_comments: list[dict], reviews: list[dict], owner: str,
            reactions: Callable[[int], list[dict]]) -> dict:
    """Turn the PR conversation into instructions for the translator.

    Reviewer (bot) comment + owner 👍 → apply; owner 👎 → skip (translation stays);
    owner reply in the thread → follow the owner's note; nothing → undecided (left as is).
    Owner's own inline comments, review bodies and PR comments are always instructions.
    Threads the translator already answered (HANDLED) are skipped unless the owner wrote after that.
    """
    roots = [c for c in comments if not c.get("in_reply_to_id")]
    replies: dict[int, list[dict]] = {}
    for c in comments:
        if c.get("in_reply_to_id"):
            replies.setdefault(c["in_reply_to_id"], []).append(c)

    items = []
    for root in sorted(roots, key=lambda c: c["created_at"]):
        thread = sorted(replies.get(root["id"], []), key=lambda c: c["created_at"])
        handled = [c for c in thread if HANDLED in c.get("body", "")]
        last_handled = handled[-1]["created_at"] if handled else ""
        owner_notes = [c["body"] for c in thread if c["user"]["login"] == owner and c["created_at"] > last_handled]
        by_owner = root["user"]["login"] == owner
        if handled and not owner_notes:
            continue
        if by_owner and not handled:
            decision = "apply"
        elif owner_notes:
            decision = "owner-note"
        else:
            votes = {r["content"] for r in reactions(root["id"]) if r["user"]["login"] == owner}
            decision = "apply" if "+1" in votes and "-1" not in votes else \
                       "skip" if "-1" in votes and "+1" not in votes else "undecided"
        items.append({
            "id": root["id"], "path": root.get("path"), "line": root.get("line") or root.get("original_line"),
            "author": "owner" if by_owner else "reviewer", "decision": decision,
            "body": root.get("body", ""), "owner_notes": owner_notes,
        })

    done_at = max((c["created_at"] for c in issue_comments
                   if c["user"]["login"] != owner and HANDLED in c.get("body", "")), default="")
    general = [c["body"] for c in sorted(issue_comments, key=lambda c: c["created_at"])
               if c["user"]["login"] == owner and c["created_at"] > done_at
               and not c["body"].lstrip().startswith(("/apply", "/review"))]
    general += [r["body"] for r in reviews
                if r["user"]["login"] == owner and r.get("body", "").strip()
                and (r.get("submitted_at") or "") > done_at]
    return {"items": items, "general": general}


def fetch_and_collect(pr: str, owner: str) -> dict:
    base = f"repos/{repo()}"
    return collect(
        gh_paginated(f"{base}/pulls/{pr}/comments"),
        gh_paginated(f"{base}/issues/{pr}/comments"),
        gh_paginated(f"{base}/pulls/{pr}/reviews"),
        owner,
        lambda cid: gh_paginated(f"{base}/pulls/comments/{cid}/reactions"),
    )


DEFAULT_REPLY = {
    "apply": "Tətbiq olundu.",
    "owner-note": "Qeydinizə uyğun düzəldildi.",
    "skip": "👎 — tərcümə olduğu kimi saxlanıldı.",
    "undecided": "Qərar verilməyib (👍/👎 yoxdur) — dəyişdirilmədi.",
}


def plan_replies(feedback: dict, replies: dict) -> list[tuple[int, str]]:
    """One reply per collected thread: Claude's text if it wrote one, otherwise a default by decision."""
    out = []
    for it in feedback["items"]:
        text = (replies.get(str(it["id"])) or DEFAULT_REPLY[it["decision"]]).strip()
        out.append((it["id"], f"{text}\n\n{HANDLED}"))
    return out


# ---------------------------------------------------------------- main

def main(argv: list[str]) -> int:
    cmd, args = (argv[0], argv[1:]) if argv else ("", [])
    if cmd == "preflight" and len(args) == 1:
        problems = preflight(args[0], load_rows(STATUS_PATH))
        for p in problems:
            print(p, file=sys.stderr)
        if not problems:
            print(branch_name(args[0]))
        return 1 if problems else 0
    if cmd == "checks" and len(args) in (1, 2):
        return run_checks(args[0], build="--no-build" not in args)
    if cmd == "appendix" and not args:
        out = subprocess.run([sys.executable, "tools/glossary.py", "appendix"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout
        (AZ_SRC / "appendix-08-glossary.md").write_text(out, encoding="utf-8")
        return 0
    if cmd == "guard" and len(args) == 1 and args[0] in ALLOWED:
        porcelain = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT,
                                   capture_output=True, text=True, check=True).stdout
        bad = guard(args[0], porcelain)
        for p in bad:
            print(f"agent changed a path it may not touch: {p}", file=sys.stderr)
        return 1 if bad else 0
    if cmd == "listings" and len(args) == 1:
        print("\n".join(listings_of((AZ_SRC / args[0]).read_text(encoding="utf-8"))))
        return 0
    if cmd == "post-review" and len(args) == 2:
        pr, path = args
        diff = subprocess.run(["gh", "pr", "diff", pr], capture_output=True, text=True, check=True).stdout
        payload = build_review(json.loads(Path(path).read_text(encoding="utf-8")), diff)
        subprocess.run(["gh", "api", "-X", "POST", f"repos/{repo()}/pulls/{pr}/reviews", "--input", "-"],
                       input=json.dumps(payload), text=True, check=True, capture_output=True)
        print(f"{len(payload['comments'])} inline comment(s) posted")
        return 0
    if cmd == "collect" and len(args) == 3:
        pr, owner, out = args
        Path(out).write_text(json.dumps(fetch_and_collect(pr, owner), ensure_ascii=False, indent=2), encoding="utf-8")
        return 0
    if cmd == "post-replies" and len(args) == 3:
        pr, fb, rp = args
        feedback = json.loads(Path(fb).read_text(encoding="utf-8"))
        replies = json.loads(Path(rp).read_text(encoding="utf-8")) if Path(rp).exists() else {}
        for cid, body in plan_replies(feedback, replies.get("threads", {})):
            subprocess.run(["gh", "api", "-X", "POST", f"repos/{repo()}/pulls/{pr}/comments/{cid}/replies",
                            "-f", f"body={body}"], check=True, capture_output=True)
        summary = (replies.get("summary") or "Düzəlişlər tətbiq olundu.").strip()
        subprocess.run(["gh", "pr", "comment", pr, "--body", f"{summary}\n\n{HANDLED}"], check=True)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
