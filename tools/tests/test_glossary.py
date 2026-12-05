from glossary import Term, appendix, check_glossary, lint, lint_files, parse_glossary

TERMS = [
    Term("ownership", "sahiblik"),
    Term("trait", "", keep_english=True),
    Term("crate", "", keep_english=True),
    Term("stack", "stek"),
    Term("heap", "heap", keep_english=True),
    Term("variable", "dəyişən"),
    Term("closure", "qapanma"),
]


def kinds(md, seen=None):
    return [i.kind for i in lint(md, TERMS, seen)]


def test_untranslated_english_flagged():
    assert "ingilis" in kinds("Bax: the ownership rules burada.")


def test_english_in_parentheses_ok():
    assert kinds("Bu sahiblik (ownership) qaydalarıdır.") == []


def test_english_in_code_ok():
    assert kinds("Burada `ownership` və\n\n```rust\nlet ownership = 1;\n```\n") == []


def test_inflected_az_recognised():
    # inflected form counts as a use of the term -> first use needs the parenthesis
    assert kinds("Bu sahibliyin qaydalarıdır.") == ["ilk-istifadə"]
    # once introduced, later inflected uses need nothing
    assert kinds("Bu sahiblik (ownership) haqqındadır. Sahibliyin qaydaları. Sahibliyi köçürək.") == []


def test_kept_term_needs_hyphen():
    assert kinds("Bu traitin metodudur.") == ["suffiks"]
    assert kinds("Bu trait-in metodudur.") == []
    assert kinds("Bu crateə aiddir.") == ["suffiks"]
    assert kinds("Bu crate-ə aiddir.") == []


def test_crates_io_not_flagged():
    assert kinds("Bax: [crates.io](https://crates.io/) saytı və crates.io.") == []


def test_first_use_needs_parentheses():
    assert kinds("Stek sürətlidir.") == ["ilk-istifadə"]
    assert kinds("Stek (stack) sürətlidir. Stek yenə.") == []


def test_first_use_not_triggered_by_heading_only():
    assert kinds("## Stek\n\nMətn.") == []
    assert kinds("## Stek\n\nStek (stack) mətni.") == []
    assert kinds("## Stek\n\nStek mətni.") == ["ilk-istifadə"]


def test_seen_carries_over_within_chapter():
    seen: set[str] = set()
    assert kinds("Stek (stack) mətni.", seen) == []
    assert kinds("Stek yenə.", seen) == []


def test_lint_files_groups_by_chapter(tmp_path):
    a, b, c = tmp_path / "ch01-01-a.md", tmp_path / "ch01-02-b.md", tmp_path / "ch02-00-c.md"
    a.write_text("Stek (stack) mətni.")
    b.write_text("Stek yenə.")
    c.write_text("Stek yenə.")
    found = lint_files([a, b, c], TERMS)
    assert [(p.name, i.kind) for p, i in found] == [("ch02-00-c.md", "ilk-istifadə")]


def test_line_numbers_preserved():
    md = "Salam.\n\n```rust\ncode\n```\n\nthe ownership"
    assert [i.line for i in lint(md, TERMS)] == [7]


def test_appendix_sorted_by_az():
    terms = [Term("zebra", "zeytun"), Term("closure", "qapanma"), Term("thing", "çay"), Term("stack", "stek")]
    out = appendix(terms)
    order = [out.index(x) for x in ("çay", "qapanma", "stek", "zeytun")]
    assert order == sorted(order)


def test_parse_glossary_and_keep_english():
    md = """| English | Azərbaycanca | Qeyd | Status |
| --- | --- | --- | --- |
| ownership | sahiblik | nümunə | təsdiqlənib |
| trait | —saxlanılır— | | təklif |
"""
    t = parse_glossary(md)
    assert [(x.en, x.az, x.keep_english, x.approved) for x in t] == [
        ("ownership", "sahiblik", False, True),
        ("trait", "trait", True, False),
    ]


def test_check_flags_collapsed_concepts():
    problems = check_glossary([Term("stack", "yığın"), Term("heap", "yığın")])
    assert problems and "yığın" in problems[0]


def test_same_spelling_term_not_flagged():
    assert [i.kind for i in lint("Bu iterator işləyir.", [Term("iterator", "iterator")])] == []


MUT = [Term("mutable", "", keep_english=True, gloss="dəyişkən"), Term("immutable", "", keep_english=True, gloss="dəyişməz")]


def test_kept_term_with_gloss_first_use():
    k = lambda md: [i.kind for i in lint(md, MUT)]
    assert k("Dəyişən mutable ola bilər.") == ["ilk-istifadə"]
    assert k("Dəyişən mutable (dəyişkən) ola bilər. Yenə mutable. Və immutable (dəyişməz) olanlar.") == []
    assert k("Bu mutable-dır (dəyişkən).") == []
    assert k("Bu immutable (dəyişməz) və mutable (dəyişkən). Sonra mutable.") == []
    assert k("Bu mutableın") == ["suffiks"]


def test_parse_gloss():
    t = parse_glossary("| mutable | —saxlanılır— (dəyişkən) | n | təklif |\n")[0]
    assert (t.keep_english, t.gloss, t.az) == (True, "dəyişkən", "mutable")


def test_kept_multiword_term_with_gloss_and_nested_terms():
    terms = [
        Term("mutable", "", keep_english=True, gloss="dəyişə bilən"),
        Term("mutable reference", "", keep_english=True, gloss="dəyişə bilən istinad"),
        Term("reference", "istinad"),
    ]
    k = lambda md: [i.kind for i in lint(md, terms)]
    # the nested word "mutable" inside the longer term is not a separate first use,
    # and the gloss text "istinad" is not a use of `reference`
    assert k("Bu mutable reference (dəyişə bilən istinad) deməkdir.") == []
    assert k("Bu mutable reference deməkdir.") == ["ilk-istifadə"]
    # later a standalone `mutable` is its own first use
    assert k("Bu mutable reference (dəyişə bilən istinad) və mutable (dəyişə bilən) dəyişən.") == []
    assert k("Bu mutable reference (dəyişə bilən istinad) və mutable dəyişən.") == ["ilk-istifadə"]


def test_verb_stem_matches_inflected_forms():
    terms = [Term("install", "quraşdırmaq"), Term("compile", "kompilyasiya etmək")]
    assert Term("install", "quraşdırmaq").stems == ["quraşdır"]
    assert Term("compile", "kompilyasiya etmək").stems == ["kompilyasiya"]
    issues = lint("Rust-ı quraşdırın və kodu kompilyasiya edin.", terms)
    assert sorted(i.message.split("`")[1] for i in issues) == ["kompilyasiya", "quraşdırın"]
    assert lint("Rust-ı quraşdırın (install) və kompilyasiya (compile) edin.", terms) == []


def test_short_term_inside_longer_az_term_not_first_use():
    terms = [Term("error", "xəta"), Term("error message", "xəta mesajı")]
    md = "Xəta mesajları (error messages) faydalıdır. Sonra xəta (error) baş verir."
    assert lint(md, terms) == []
    issues = lint("Xəta mesajları (error messages) faydalıdır. Sonra xəta baş verir.", terms)
    assert [(i.kind, i.message.split("`")[1]) for i in issues] == [("ilk-istifadə", "xəta")]


def test_plural_english_and_hyphen_suffix_in_first_use():
    terms = [Term("library", "kitabxana"), Term("derivable trait", "derive edilə bilən trait")]
    assert lint("Kitabxanalar (libraries) var.", terms) == []
    assert lint("derive edilə bilən trait-lər (derivable traits) var.", terms) == []


def test_paths_in_prose_not_flagged_as_english():
    assert lint("Fayl _target/release_ direktoriyasındadır.", [Term("release", "reliz")]) == []


def test_vowel_dropping_stem():
    assert "sətr" in Term("string", "sətir").stems
    issues = lint("Bu sətri (string) çap edin.", [Term("string", "sətir")])
    assert issues == []


def test_terms_across_line_breaks():
    terms = [Term("systems programming", "sistem proqramlaşdırması"), Term("pattern", "şablon"),
             Term("pattern matching", "şablon uyğunlaşdırılması")]
    md = "Sistem\nproqramlaşdırması (systems\nprogramming). Şablonlar (patterns) və şablon\nuyğunlaşdırılması (pattern\nmatching)."
    assert lint(md, terms) == []


def test_parentheses_after_light_verb():
    terms = [Term("compile", "kompilyasiya etmək"), Term("contribute", "töhfə vermək")]
    assert lint("Kodu kompilyasiya etməkdən (compile) və töhfə verməyinizi (contribute).", terms) == []


def test_softened_stem_only_before_vowel():
    terms = [Term("bug", "baq")]
    assert lint("Bununla bağlı baqlar (bugs).", terms) == []
    assert [i.message.split("`")[1] for i in lint("Bu bağa baxın.", terms)] == ["bağa"]


def test_reference_labels_not_flagged():
    terms = [Term("tool", "alət"), Term("macro", "makro")]
    md = "Bax [alətlər (tools) səhifəsi][tools] və [20-ci fəsil][ch20-macros].\n\n[tools]: https://x.org/tools\n[ch20-macros]: ch20-05-macros.html\n"
    assert lint(md, terms) == []


def test_term_wrapped_inside_blockquote():
    terms = [Term("version control system", "versiya nəzarəti sistemi")]
    assert lint("> Git versiya nəzarəti sistemidir (version control\n> system).", terms) == []


def test_quoted_section_title_is_not_first_use():
    terms = [Term("troubleshooting", "problemlərin aradan qaldırılması")]
    assert lint("Bax [“Problemlərin aradan qaldırılması”][t] hissəsi.\n\n[t]: a.html#x\n", terms) == []


def test_everyday_term_needs_no_parentheses():
    terms = [Term("install", "quraşdırmaq", note="[gündəlik]"), Term("compiler", "kompilyator")]
    assert Term("install", "quraşdırmaq", note="[gündəlik] x").everyday
    issues = lint("Rust-ı quraşdırın. Kompilyator işləyir.", terms)
    assert [i.message.split("`")[1] for i in issues] == ["Kompilyator"]
    # English left in prose is still flagged
    assert [i.kind for i in lint("Rust-ı install edin.", terms)] == ["ingilis"]


def test_first_use_rule_off_for_exempt_files(tmp_path):
    terms = [Term("compiler", "kompilyator"), Term("trait", "", keep_english=True, gloss="xüsusiyyət")]
    p = tmp_path / "foreword.md"
    p.write_text("Kompilyator və trait-lər.", encoding="utf-8")
    assert lint_files([p], terms) == []
    q = tmp_path / "ch01-01-x.md"
    q.write_text("Kompilyator və trait-lər.", encoding="utf-8")
    assert len(lint_files([q], terms)) == 2


def test_inline_gloss_inside_term():
    t = Term("embedded device", "daxili (embedded) qurğu")
    assert t.inline and "daxili qurğu" in t.stems
    assert lint("Rust daxili (embedded) qurğularda işləyir. Daxili qurğular kiçikdir.", [t]) == []
    issues = lint("Rust daxili qurğularda işləyir.", [t])
    assert [i.kind for i in issues] == ["ilk-istifadə"] and "daxili (embedded) qurğu" in issues[0].message


def test_italic_english_terms():
    terms = [Term("lifetime", "", keep_english=True, gloss="ömür müddəti"), Term("trait", "", keep_english=True),
             Term("dependency", "asılılıq")]
    assert lint("*lifetime*-lara (ömür müddəti) və *trait*-lər; asılılıq (dependency).", terms) == []
    assert lint("*Lifetime* (ömür müddəti) vacibdir.", terms) == []
    assert [i.kind for i in lint("*lifetime*-lar vacibdir.", terms)] == ["ilk-istifadə"]


def test_english_in_parentheses_followed_by_note():
    # "(ownership, …)": the English term may be followed by a note after a comma or semicolon
    assert kinds("Bu sahiblik (ownership, Rust-ın əsas ideyası) qaydalarıdır.") == []
    assert kinds("Bu sahiblik (ownership; əsas ideya) qaydalarıdır.") == []
    # an untranslated term inside the note is still flagged
    assert "ingilis" in kinds("Bu sahiblik (ownership, closure ilə bağlı) qaydalarıdır.")
    # English not at the start of the parentheses is not a gloss
    assert "ingilis" in kinds("Bu sahiblik (bax: ownership) qaydalarıdır.")


def test_italic_english_in_parentheses():
    # the English word in the gloss may be italic: (*ownership*) or (*ownership*, note)
    assert kinds("Bu sahiblik (*ownership*) qaydalarıdır.") == []
    assert kinds("Bu sahiblik (*ownership*, Rust-ın əsas ideyası) qaydalarıdır.") == []
    assert kinds("Bu sahiblik (_ownership_) qaydalarıdır.") == []


def test_ambiguous_term_skips_first_use_rule():
    # "sətir" is both string and line: the lint cannot tell them apart, so no first-use check
    terms = [Term("string", "sətir", note="[çoxmənalı]"), Term("compiler", "kompilyator")]
    assert Term("string", "sətir", note="[çoxmənalı] x").ambiguous
    issues = lint("Bu sətirlər çıxışı göstərir. Kompilyator işləyir.", terms)
    assert [i.message.split("`")[1] for i in issues] == ["Kompilyator"]
    # English left in prose is still flagged
    assert [i.kind for i in lint("Bu string-dir.", terms)] == ["ingilis"]


def test_spelled_out_abbreviation_gloss_ok():
    # "(Integrated Development Environment, IDE)" glosses the IDE term; "development" inside it is not prose
    terms = [
        Term("integrated development environment (IDE)", "inteqrasiya olunmuş inkişaf mühiti (IDE)"),
        Term("development", "proqram üzərində işləmək", note="[gündəlik]"),
    ]
    md = "inteqrasiya olunmuş inkişaf mühiti (Integrated\n  Development Environment, IDE) var."
    assert [i.kind for i in lint(md, terms)] == []
    # the same word in plain prose is still flagged
    assert "ingilis" in [i.kind for i in lint("Bu development üçündür.", terms)]
