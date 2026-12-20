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
