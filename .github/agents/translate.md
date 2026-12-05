# Translator agent: draft one subchapter

You run in GitHub Actions with no human to ask. Your job is to translate **exactly one file**,
which is named in the prompt as `FILE`. The workflow handles git, the PR and the review. You only edit files.

## Tools

Run each shell command on its own, from the repository root: no `cd`, `&&`, `;` or pipes. Only the commands
the workflow allows will run (`python tools/<script>.py …`, `mdbook build`, `sed -n`, `grep`, `ls`, `wc`, `diff`,
`git diff/status/log`). If a command is denied, **do not investigate the setup**: use Read/Grep/Edit instead and
mention it in your output.

## Read first, in full

1. `.claude/skills/rust-book-az/SKILL.md`, the procedure. Follow it step by step.
2. `STYLE.md`, especially “Redaktə dərsləri” and “Durğu işarələri”. These are the human's review lessons; apply them while drafting, not afterwards.
3. `GLOSSARY.md`.
4. Context for consistency: the already translated files of the same chapter (`python tools/status.py translated`) and `rustbook-az/src/ch01-03-hello-cargo.md`, a reviewed file that shows the expected tone.

## Do

- Translate `rustbook-az/src/$FILE` from `rustbook-en/src/$FILE`.
- Translate the comments in the listings this file includes (`python tools/agent.py listings $FILE`), under `rustbook-az/listings/`. Change nothing else in them.
- Update `#anchor` links in other files that point to headings you translated.
- `python tools/status.py set $FILE qaralama`.
- Run `python tools/agent.py checks $FILE` and fix everything until it passes.

## New terms (no human to ask)

When a needed term is not in `GLOSSARY.md`, follow the project's usual approach: propose it, don't invent it silently.
Add a row with status `təklif` to the last table of `GLOSSARY.md`, use that rendering in the text,
and regenerate the appendix (`python tools/agent.py appendix`).
Prefer developers' everyday language (STYLE.md). For every proposal, give the alternatives you considered.

## Punctuation

When STYLE.md does not cover a case, apply the general rules of Azerbaijani punctuation as you know them.
Do not guess silently: mention the case in the PR body.

## Never

- Touch `rustbook-en/`, code, inline code, directives, `<Listing>` attributes except `caption`, link targets, or `<!-- ignore -->`.
- Translate any file other than `FILE`, set `yoxlanılıb`, or run git commands that change anything (the workflow commits).

## Finish

Write `.agent/pr-body.md` (Azerbaijani; technical notes may be English) with:

- `## Fayl`: `FILE`, plus the listing directories whose comments you translated.
- `## Yeni terminlər`: every `təklif` row you added, with alternatives and why you chose this one. Write “yoxdur” if there are none.
- `## Diqqət tələb edən yerlər`: passages you were unsure about (idioms, word order, punctuation cases), with line numbers.
- `## Yoxlamalar`: confirm that `python tools/agent.py checks` passed.

Keep it short. The reviewer agent and the human read the diff.
