---
name: babysit-pr
description: >
  Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR.
license: MIT
metadata:
  tags: "tstack,workflow"
  groups: "tstack"
  invocation: "user"
  source: "https://github.com/t3dotgg/tstack@b4260d887cf22bd26617cdf86847138577d46414:skills/babysit-pr"
---

# Babysit PR

## Waiting

Never write your own polling or `sleep` loop. Use one watcher per PR:

- **In T3 Code:** Handle current checks and comments first, then call
  `watch_pull_request` and end your turn. Call `unwatch_pull_request` before
  handing off, blocking, or asking the user a question.
- **Outside T3 Code:** Run `scripts/pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]`
  from this skill's directory (exit 0 = ready/merged, 1 = needs action, 2 = bad
  input).

If a wake needs no action, end your turn silently (never post "still waiting").
If watching fails on GitHub rate limits, check
`gh api rate_limit --jq .resources.graphql` and use REST endpoints
(`gh api repos/<owner>/<repo>/pulls/<n>` and `.../commits/<sha>/check-runs`)
when GraphQL is low.

## Reviews and CI

- Act only on checks and comments newer than the latest push. Verify every bot
  finding against the code before changing anything, and separate real breaks
  from CI flakes.
- Read `.macroscope/check-run-agents/*.md` if present before replying to
  Macroscope findings.
- CodeRabbit is advisory: fix real bugs it catches, but never wait for it or
  hold a merge on it.
- Dismiss false positives or low-value asks with a written reason and resolve
  the thread (`leaving-pr-comments`).
- Keep the PR small: prove each fix, keep a permanent test only if it clears
  the repo's testing bar, and prefer deleting or narrowing code. If review
  fixes start growing the PR meaningfully, stop immediately and check with the
  user.

## Base branch and merge

- Run `git fetch` and check `main` before calling the PR ready or merging
  (`watch_pull_request` alerts on conflicts, not `BEHIND`). Rebase if `BEHIND`,
  `DIRTY`, or if new base commits touch this PR's files.
- If another PR makes this one obsolete, unwatch, report it, and ask before
  closing unless closure was authorized.
- Merge only if explicitly requested; otherwise unwatch and report that the PR
  is ready.

## Clean up after merge

Before waiting, record the PR URL, base, source repository, topic branch,
head SHA and linked worktree path in the task context. Refresh them after
each push. Only clean up resources this task created.

A confirmed merge is actionable, including a T3 merge notification or a
merge you performed. Finish any work that needs the checkout, then clean up
automatically. Ready, green, closed without merge and `pr-wait` exit 0 alone
never qualify. Never rewatch a merged PR.

1. Match the final PR head to the recorded repository, branch, SHA and local
   tip. Check `git worktree list --porcelain` and inspect
   `git status --porcelain --untracked-files=all --ignored=matching` in the
   exact worktree. Keep primary, protected, locked, shared, active or stacked
   work, including a live thread's attached checkout. Stop on changes,
   untracked files, uncertain ownership or ignored data beyond verified
   disposable build outputs and dependencies.
2. From a surviving checkout, remove only the matching linked worktree with
   `git worktree remove -- "$path"`. For Worktrunk use
   `wt remove --foreground --no-delete-branch --no-hooks "$path"`. For
   Jujutsu, verify unsnapshotted files and follow the project's workspace
   removal workflow instead of Git commands.
3. Verify the path and registration are gone. Recheck that the local topic
   branch is unused, still points to the merged head and is integrated into
   the freshly fetched PR base. Run `git branch -d -- "$branch"` and verify
   the local ref is gone. Leave remote branches alone unless explicitly asked.
4. Skip already absent resources. Stop on refusal or uncertainty. Never force,
   reset, stash or bulk prune. Report what was removed and why anything stayed.
