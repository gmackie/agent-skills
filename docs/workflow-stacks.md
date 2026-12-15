# Workflow stack imports

The catalog includes Theo Browne’s complete [tstack](https://github.com/t3dotgg/tstack) and Lauren Tan’s complete official [pstack](https://github.com/cursor/plugins/tree/main/pstack). Exact revisions, skill paths, tree hashes, and licenses live in [upstream-sources.json](../catalog/upstream-sources.json).

The tstack collection has 10 skills for resuming threads, PR delivery and review. It supports Codex and Claude Code, requires authenticated `gh`, and uses `python3` for the PR helper. `council` and `sol-loop` also require access to other providers’ models through the harness. Installing those skills does not select models or start delegates.

The pstack collection has 60 skills, including 24 principles and 22 playbooks under `poteto-mode`. Its workflow metadata retains Cursor compatibility; the portable principles and existing cross-agent skills retain their supported agents. Cursor workflows that name `poteto-agent` or `comment-sicko` require the official pstack plugin to register those native agent types. Cursor-only services and external `cursor-team-kit` skills remain upstream prerequisites. Skillfleet catalog publication does not register plugins, agents, or automations. Claude Code users can install the official plugin through `cursor/plugins`; its generated Claude adapter is separate from these original Cursor payloads.

All supporting files inside each skill directory are copied, including executable helpers, references, playbooks, and OpenAI agent metadata. Markdown links outside the installed skills tree point to the pinned upstream revision. Sibling skill links stay local, so install the whole collection when using its router. Local frontmatter records tags, invocation, and provenance, and the repository’s mechanical unslop overlay remains applied. Existing group activation and skill IDs stay intact; new entries live in manual groups. Skillfleet’s `tstack` and `pstack` config profiles select each complete collection.

## Catching up

Use tstack’s `catch-up` with `leaving-pr-comments` for “catch up”, “catch me up”, or “catchup”. This workflow checks live PRs and the default branch. Where permitted, it can close obsolete work, post a handoff, clean up task resources, settle a thread, or rebase and push with `--force-with-lease`.

Use Cursor’s `/recall` to reconstruct a topic across chats, for example “recall my work on the importer this week”. The portable description omits the broad upstream triggers for returning to a thread, including when `core-quality` adds `recall` alongside tstack.

For a read-only chat recap, explicitly request `/ketchup` in Cursor. The separate `/ketchup-video` command also renders a video. Both the video command and the autopilot playbook still call `ketchup` by name. The importer records these preferences in the portable descriptions and preserves the upstream workflows.

## Refresh the collections

Update the two source pins and expected skill counts in the provenance manifest, then check out those exact commits in clean source clones. Run:

```bash
python3 scripts/import-workflow-stacks.py --tstack /path/to/tstack --pstack /path/to/cursor-plugins
python3 tests/verify-workflow-stacks.py
./tests/verify-skill-selection.sh
./tests/verify-unslop-style.sh
./tests/verify-unslop-overlay.sh
./scripts/verify-installable-skills-config.sh
npx --yes skills add . --list
```

The importer rejects a checkout at a different revision, modified upstream files, source collisions, symbolic links, and removed upstream skills. It preserves existing selection groups and regenerates the smol-agent catalog. Review changed instructions and update the pinned expectations and notices before publishing.
