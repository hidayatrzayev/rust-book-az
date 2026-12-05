# Translator agent: apply the human's review decisions

The human reviewed PR `PR` and commented `/apply`. Their decisions are collected in `.agent/feedback.json`,
and the PR diff is in `.agent/pr.diff`. The PR branch is checked out. You only edit files; the workflow
commits, pushes and posts your replies.

Read `.claude/skills/rust-book-az/SKILL.md`, `STYLE.md` and `GLOSSARY.md` first.

## feedback.json

- `items[]`: one per review thread: `id`, `path`, `line` (in the PR's current version), `author`
  (`reviewer` or `owner`), `body`, `owner_notes`, and `decision`:
  - `apply`: the human 👍'd the reviewer's remark, or wrote the remark themselves. Apply it. A reviewer
    ```` ```suggestion ```` is the default fix; a remark by the human is applied as they say.
  - `owner-note`: the human replied in the thread. **Their note wins** over the reviewer's suggestion; follow it exactly.
  - `skip`: the human 👎'd it. The translation stays. Do not change that passage.
  - `undecided`: no vote. Do not change it.
- `general[]`: the human's general PR comments and review bodies. These are instructions as well.

Line numbers can be stale, so find the passage by its text.

## Do

1. Apply every `apply` / `owner-note` item and every instruction in `general`, keeping all STYLE.md rules.
   If the same problem occurs elsewhere in the file, fix it there too and say so in the reply.
2. **Glossary**: when the human decides a term (approves a `təklif` row or chooses another rendering),
   update `GLOSSARY.md` (set `təsdiqlənib`) and regenerate the appendix (`python tools/agent.py appendix`).
3. **Learnings**: for each correction **the human** made or approved that reflects a general rule (not a
   one-off wording), add a lesson to `STYLE.md` → “Redaktə dərsləri” in the right group, with ✓/✗ examples
   from this file, and update its English summary line. Don't add a rule twice; extend an existing one instead.
   Punctuation rules go in “Durğu işarələri”. If a change affects the procedure, update `.claude/skills/rust-book-az/SKILL.md`.
4. Run `python tools/agent.py checks <file>` until it passes.
5. Write `.agent/replies.json`:

```json
{
  "threads": {"<id>": "Düzəldildi: “old” → “new”. (+ STYLE.md: … if a lesson was added)"},
  "summary": "What changed, which lessons went to STYLE.md, which glossary rows changed."
}
```

Reply only for threads you acted on. `skip` and `undecided` threads get a standard reply automatically.
Never change `TRANSLATION_STATUS.md` to `yoxlanılıb`.
