from check_chapter import broken_anchors, compare, heading_anchors

EN = """## What Is Ownership?

Ownership is about `String` values. See [the guide](ch04-02.html#what-is-ownership).

```rust
let x = 5; // five
```

```text
let x = 5; // five
```

{{#rustdoc_include ../listings/a/src/main.rs:here}}
"""


def az_variant(**subs):
    out = EN
    for old, new in subs.items():
        out = out.replace(old.replace("__", " "), new)
    return out


def test_translated_prose_passes():
    az = EN.replace("## What Is Ownership?", "## Sahiblik nədir?").replace("Ownership is about", "Sahiblik bunlar haqqındadır:")
    assert compare(az, EN) == []


def test_fence_change_fails():
    assert compare(EN.replace("let x = 5; // five\n```\n\n```text", "let x = 6; // five\n```\n\n```text"), EN)


def test_rust_fence_comment_translation_passes():
    az = EN.replace("```rust\nlet x = 5; // five", "```rust\nlet x = 5; // beş")
    assert compare(az, EN) == []
    az = EN.replace("```text\nlet x = 5; // five", "```text\nlet x = 5; // beş")
    assert compare(az, EN)


def test_cmd_fence_comment_translation_passes():
    en = "```cmd\n> dir /B %= only names =%\nmain.rs\n```\n"
    assert compare(en.replace("only names", "yalnız adlar"), en) == []
    assert compare(en.replace("dir /B", "dir /A"), en)
    assert compare(en.replace("main.rs", "lib.rs"), en)


def test_shell_prompt_comment_translation_passes():
    en = "```console\n$ ./main # or .\\main on Windows\nHello, world!\n```\n"
    assert compare(en.replace("or .\\main on Windows", "Windows-da: .\\main"), en) == []
    assert compare(en.replace("$ ./main", "$ ./mian"), en)
    assert compare(en.replace("Hello, world!", "Salam!"), en)
    url = "```console\n$ curl https://x.org/#a\n```\n"
    assert compare(url.replace("#a", "#b"), url)


def test_fence_lang_change_fails():
    assert compare(EN.replace("```rust", "```Rust"), EN)


def test_fence_length_change_fails():
    assert compare(EN.replace("```rust\nlet x = 5; // five\n```", "````rust\nlet x = 5; // five\n````"), EN)


def test_directive_change_fails():
    assert compare(EN.replace("a/src/main.rs:here", "b/src/main.rs:here"), EN)


def test_inline_code_changed_fails():
    assert compare(EN.replace("`String`", "`Sətir`"), EN)


def test_inline_code_reordered_passes():
    en = "A `a` then `b`."
    assert compare("B `b` sonra `a`.", en) == []
    assert compare("`a` yalnız.", en)


def test_listing_caption_may_change_but_not_number():
    en = '<Listing number="1-1" file-name="main.rs" caption="A program">\n\n</Listing>'
    assert compare(en.replace("A program", "Proqram"), en) == []
    assert compare(en.replace("1-1", "1-2"), en)


def test_ignore_marker_and_link_target():
    en = "[x](ch01.html)<!-- ignore --> y"
    assert compare("[x](ch01.html) y", en)
    assert compare("[x](ch02.html)<!-- ignore --> y", en)


def test_broken_anchor_reported(tmp_path):
    md = "## Sahiblik Nədir?\n\n[a](#what-is-ownership)\n"
    errs = broken_anchors(md, tmp_path, "x.md")
    assert errs and "what-is-ownership" in errs[0]
    assert broken_anchors("## Sahiblik Nədir?\n\n[a](#sahiblik-nədir)\n", tmp_path, "x.md") == []


def test_cross_file_anchor(tmp_path):
    (tmp_path / "ch04.md").write_text("## Sahiblik\n", encoding="utf-8")
    assert broken_anchors("[a](ch04.html#sahiblik)", tmp_path, "x.md") == []
    assert broken_anchors("[a](ch04.html#ownership)", tmp_path, "x.md")


def test_slug_keeps_azerbaijani_letters():
    assert heading_anchors("## Dəyişənlər və Dəyişkənlik") == {"dəyişənlər-və-dəyişkənlik"}


def test_slug_ignores_fenced_hashes_and_dedups():
    md = "## A\n\n```console\n# not a heading\n```\n\n## A\n"
    assert heading_anchors(md) == {"a", "a-1"}


def test_html_anchor_and_listing_ids():
    md = '<a id="old"></a>\n\n<Listing number="3-1" caption="x">\n</Listing>\n'
    assert {"old", "listing-3-1"} <= heading_anchors(md)


def test_blockquote_heading_and_generics_in_code():
    md = "> ### Where’s the `->` Operator?\n\n#### Shared Access to `Mutex<T>`\n"
    assert heading_anchors(md) == {"wheres-the---operator", "shared-access-to-mutext"}


def test_inherited_broken_anchor_not_reported(tmp_path):
    from check_chapter import check_file

    en_dir, az_dir = tmp_path / "en", tmp_path / "az"
    en_dir.mkdir(), az_dir.mkdir()
    (en_dir / "a.md").write_text("## A\n\n[x](#gone)\n", encoding="utf-8")
    (az_dir / "a.md").write_text("## B\n\n[x](#gone)\n", encoding="utf-8")
    assert check_file(az_dir / "a.md", en_dir, az_dir) == []


def test_heading_in_html_comment_ignored():
    assert heading_anchors("## A\n\n<!-- x\n# copy the output here\n-->\n") == {"a"}


def test_summary_az_only_entry_allowed(tmp_path):
    from check_chapter import check_file

    en_dir, az_dir = tmp_path / "en", tmp_path / "az"
    en_dir.mkdir(), az_dir.mkdir()
    (en_dir / "SUMMARY.md").write_text("- [A](a.md)\n", encoding="utf-8")
    (az_dir / "SUMMARY.md").write_text("- [A](a.md)\n- [Lüğət](appendix-08-glossary.md)\n", encoding="utf-8")
    assert check_file(az_dir / "SUMMARY.md", en_dir, az_dir) == []


def test_shortcut_reference_may_get_translated_text():
    en = "Several [translations] exist.\n\n[translations]: appendix-06-translation.html\n"
    az = "Bir neçə [tərcümə][translations] var.\n\n[translations]: appendix-06-translation.html\n"
    assert compare(az, en) == []
    assert compare("Bir neçə tərcümə var.\n\n[translations]: appendix-06-translation.html\n", en) != []


def test_shortcut_reference_defined_after_a_fence():
    en = "See [translations].\n\n```text\nx\n```\n\n[translations]: a.html\n"
    az = "Bax [tərcümələr][translations].\n\n```text\nx\n```\n\n[translations]: a.html\n"
    assert compare(az, en) == []


def test_inline_code_may_be_repeated_but_not_added():
    en = "Install `rustup`, a tool."
    # repeating inline code the English already has is fine
    assert compare("`rustup` ilə quraşdırın. `rustup` alətdir.", en) == []
    # new inline code is still an error
    assert compare("`rustup` ilə quraşdırın. `cargo` alətdir.", en)
    # and losing it entirely is still an error
    assert compare("Quraşdırın.", en)


def test_inline_code_repeat_may_be_dropped():
    en = "Using `cargo run` is easier, so most use `cargo run`."
    # keeping one mention of code the English repeats is fine
    assert compare("Çoxu `cargo run`-dan istifadə edir, çünki rahatdır.", en) == []
    # dropping it entirely is still an error
    assert compare("Çoxu bundan istifadə edir.", en)


def test_inline_code_line_break_is_a_space():
    # a code span broken across lines renders the same as one with a space
    en = "Run `cargo\nbuild` first."
    assert compare("Əvvəlcə `cargo build` işə salın.", en) == []
    assert compare("Əvvəlcə `cargo  build` işə salın.", en)  # other changes still count
