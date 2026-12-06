# Translation agents

Each subchapter file goes through one PR. Two Claude agents run in GitHub Actions; the human decides.

```
you: Run workflow "Translate subchapter" (file)
  └─ translate.yml   Claude drafts FILE on translate/<file>, checks pass → PR
       └─ review.yml   Claude reviews the PR → one review with inline comments (+ ```suggestion blocks)
you: 👍 / 👎 the reviewer's comments, add your own comments (inline or general), then comment /apply
  └─ apply.yml       Claude applies: your remarks + 👍'd ones (a reply from you in a thread wins over the
                     suggestion), skips 👎'd, records lessons in STYLE.md / GLOSSARY.md, replies per thread
you: final look → more remarks + /apply again, or Approve
  └─ approve.yml     sets FILE to `yoxlanılıb`, squash-merges, deploys Pages. It only comments instead of
                     merging when branch CI isn't green, the PR adds `təklif` glossary rows, or there's a conflict
```

## One-time setup

1. `claude setup-token` (locally), then store the token as a repo secret:
   `gh secret set CLAUDE_CODE_OAUTH_TOKEN` (paste it). Usage counts against your Claude plan.
2. Install the Claude GitHub App on the repo (`/install-github-app` in Claude Code, or
   https://github.com/apps/claude). The action uses it for its OIDC login.
3. Repo → Settings → Actions → General → Workflow permissions: **Read and write**, and tick
   **Allow GitHub Actions to create and approve pull requests**.
4. Repo → Settings → Pages → Source: **Deploy from a branch**, `gh-pages` / root (after the first CI run on
   `main` has created the branch). CI writes it with `tools/pages_deploy.sh`: `main` at the root, PR previews under `pr/<file>/`.

## Daily use

| You want to | Do |
| --- | --- |
| Start the next subchapter | `gh workflow run translate.yml -f file=ch02-00-guessing-game-tutorial.md` (or the Actions tab) |
| See the PR as it will look deployed | Open the `🔎 Önizləmə` link CI comments on the PR (updated on every CI run; removed after merge/close) |
| Agree with a reviewer remark | 👍 on it |
| Keep the translation as is | 👎 on it |
| Agree, but differently | Reply in the thread with what you want; your note wins |
| Add your own remark | Inline comment on the line, or a general PR comment |
| Hand over to the translator | Comment `/apply` (👀 = started, 🚀 = done; a failure posts a link to the run) |
| Re-run the reviewer | `gh workflow run review.yml -f pr=<n>` |
| Finish | Approve: sets `yoxlanılıb`, merges, deploys (or comments why it didn't merge) |

Remarks with no 👍/👎 and no reply are left alone and get a reply saying so. A second `/apply` only
looks at threads that are new or where you wrote after the translator's last reply.

## Rules the pipeline enforces

- **One file per PR**, in book order: `chNN-01` can't start before `chNN-00` is merged, because
  the first-use rule for glossary terms (English in parentheses) is tracked per chapter.
- The agents never touch git or GitHub. They only edit files. `tools/agent.py` does the rest, and
  `guard` makes the run fail if an agent changed anything outside its allowed paths (never
  `rustbook-en/`; `STYLE.md` and the skill only in `/apply`).
- All checks (`tools/agent.py checks`) must pass before anything is pushed. CI also runs on the branch.
- New terms come in as `təklif` rows and are listed in the PR body. Your decision in the PR makes them `təsdiqlənib`.
- Only `/apply` and approval from the repo owner trigger anything.

## Where things live

- Agent instructions (edit freely): `.github/agents/translate.md`, `review.md`, `apply.md`
- Workflows: `.github/workflows/translate.yml`, `review.yml`, `apply.yml`, `approve.yml`
- Helpers and tests: `tools/agent.py`, `tools/tests/test_agent.py`
- Model: Opus (`--model` in each workflow), per the project rule for translation work.
