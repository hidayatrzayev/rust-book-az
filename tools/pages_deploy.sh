#!/usr/bin/env bash
# Publish the built book to the gh-pages branch, which GitHub Pages serves.
#
#   tools/pages_deploy.sh main <book-dir>
#       site root = the book; keeps pr/, but drops pr/<name>/ previews whose PR is no longer open
#   tools/pages_deploy.sh preview <name> <book-dir>
#       pr/<name>/ = the book (preview of an open PR's branch); everything else untouched
#   tools/pages_deploy.sh name <branch>
#       prints the preview name for a branch (translate/ prefix dropped)
#
# The branch is always a single commit (force-pushed with a lease), so it doesn't grow with every deploy.
# Concurrent deploys (main + previews) retry on a lost lease. Needs push rights on origin; main mode needs gh.
set -euo pipefail

# preview dir name for a branch; main mode uses it to find previews whose PR is closed
sanitize_branch() { printf '%s' "${1#translate/}" | tr -c 'A-Za-z0-9._-' '-'; }

mode=${1:?usage: pages_deploy.sh main <book-dir> | preview <name> <book-dir> | name <branch>}
case "$mode" in
  name) sanitize_branch "${2:?branch}"; echo; exit 0 ;;
  main) name=""; book=${2:?book dir} ;;
  preview) name=${2:?preview name}; book=${3:?book dir} ;;
  *) echo "unknown mode: $mode" >&2; exit 2 ;;
esac
[[ "$name" =~ ^[A-Za-z0-9._-]*$ ]] || { echo "bad preview name: $name" >&2; exit 2; }
book=$(cd "$book" && pwd)
[ -f "$book/index.html" ] || { echo "$book has no index.html: build the book first" >&2; exit 1; }

work=$(mktemp -d)
cleanup() { git worktree remove --force "$work" 2>/dev/null || rm -rf "$work"; }
trap cleanup EXIT

git_id=(-c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com")

for attempt in 1 2 3 4 5; do
  git worktree remove --force "$work" 2>/dev/null || rm -rf "$work"
  if git fetch --quiet --depth 1 origin gh-pages 2>/dev/null; then
    old=$(git rev-parse FETCH_HEAD)
    git worktree add --quiet --detach "$work" "$old"
  else
    old=""  # first deploy: the lease below requires the branch to still not exist
    git worktree add --quiet --detach "$work" HEAD
    git -C "$work" rm -rfq --ignore-unmatch .
  fi

  if [ "$mode" = main ]; then
    find "$work" -mindepth 1 -maxdepth 1 ! -name .git ! -name pr -exec rm -rf {} +
    cp -R "$book/." "$work/"
    if [ -d "$work/pr" ]; then
      open=$(gh pr list --state open --limit 200 --json headRefName -q '.[].headRefName' |
             while read -r b; do sanitize_branch "$b"; echo; done)
      for d in "$work"/pr/*/; do
        [ -d "$d" ] || continue
        n=$(basename "$d")
        grep -qxF "$n" <<<"$open" || { echo "removing stale preview pr/$n"; rm -rf "$d"; }
      done
    fi
    msg="Deploy main $(git rev-parse --short HEAD)"
  else
    rm -rf "$work/pr/$name"
    mkdir -p "$work/pr/$name"
    cp -R "$book/." "$work/pr/$name/"
    msg="Preview $name $(git rev-parse --short HEAD)"
  fi
  touch "$work/.nojekyll"

  git -C "$work" add -A
  tree=$(git -C "$work" write-tree)
  if [ -n "$old" ] && [ "$tree" = "$(git rev-parse "$old^{tree}")" ]; then
    echo "gh-pages already up to date"; exit 0
  fi
  commit=$(git "${git_id[@]}" -C "$work" commit-tree "$tree" -m "$msg")
  if git push --quiet --force-with-lease="refs/heads/gh-pages:$old" origin "$commit:refs/heads/gh-pages"; then
    echo "pushed gh-pages: $msg"; exit 0
  fi
  echo "gh-pages moved meanwhile, retrying ($attempt)" >&2
  sleep $((attempt * 3))
done
echo "could not update gh-pages" >&2
exit 1
