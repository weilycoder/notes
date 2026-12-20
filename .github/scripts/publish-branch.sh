#!/usr/bin/env bash
set -euo pipefail

# BRANCH and SOURCE are fixed by the workflow, never taken from a pull request.
case "$BRANCH:$SOURCE" in
  gh-pages:site/gh-pages|cf-pages:site/cf-pages) ;;
  *) echo "Unexpected publish target" >&2; exit 1 ;;
esac
test -f "$SOURCE/index.html"

git fetch origin "$BRANCH:refs/remotes/origin/$BRANCH"
target="$RUNNER_TEMP/publish-$BRANCH"
test ! -e "$target"
git worktree add --detach "$target" "refs/remotes/origin/$BRANCH"
test -f "$target/.git"
test "$(realpath "$target")" = "$(realpath "$RUNNER_TEMP")/publish-$BRANCH"

# Keep an existing CNAME, if one is configured on the Pages branch.
# All other stale generated files must disappear, including deleted pages.
rsync -a --delete --exclude='.git' --exclude='CNAME' "$SOURCE/" "$target/"
touch "$target/.nojekyll"
git -C "$target" add -A
if git -C "$target" diff --cached --quiet; then
  echo "$BRANCH is already up to date"
else
  git -C "$target" commit -m "Deploy ${GITHUB_SHA} with Zensical"
  git -C "$target" push origin "HEAD:$BRANCH"
fi
