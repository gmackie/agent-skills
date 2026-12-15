---
name: principle-boundary-discipline
description: >
  Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions.
license: MIT
metadata:
  tags: "execution,pstack,safety,scope"
  groups: "core-quality"
  invocation: "user"
  source: "https://github.com/cursor/plugins@7ec19946f5c1ff5b82155f0b52f60f3c57781abe:pstack/skills/principle-boundary-discipline"
---

# Boundary Discipline

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Business logic lives in pure functions with no framework dependencies. The shell that calls them is thin.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it.
