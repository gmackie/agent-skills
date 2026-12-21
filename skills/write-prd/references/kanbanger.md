# Kanbanger planning

## Find existing work

1. Confirm workspace and project with authorized tools. For the CLI use `kanbanger auth whoami` and `kanbanger project list --all-teams --limit all --json`. Match the project ID with project descriptions, the product guide or recent owning issues. Check historical names in the registry and project documentation. A registry binding and a Kanbanger project are different records.
2. With the Kanbanger MCP tools, use `list_documents`, `get_document`, `get_document_revision` and, where available, `query_workgraph_references`. Check project and workspace plans, including documents under older names. Follow pagination. Read the actual SHIP and PRD revisions before calling them a match. Include the project, document ID, head revision, metadata version and editorial stage in evidence.
3. If MCP is unavailable, use the authorized Kanbanger Documents API. On the configured Kanbanger host the base path is `/api/workspaces/{workspaceId}/documents`. GET the collection, follow `nextCursor` with `cursor` until null, then GET `/{documentId}` and `/{documentId}/revisions/{headRevisionId}`. Check workspace, project, archive state and revision parent document. Use existing credentials through a protected client. Keep credentials and private document bodies out of logs. Never substitute Linear SaaS.
4. Look for kinds `ship` and `prd`. Treat guides, roadmaps, EPICs and issues as supporting evidence. A draft or active document alone establishes no approval. Report missing access or partial reads as unknown. With a complete visible inventory, say “no matching visible SHIP” when appropriate. Do not infer absence from a CLI error.

## Write only when requested

Keep the original idea intact. For publication use separate typed documents for the PRD and each new SHIP. Link exact revisions and preserve existing access. Check capability and governance first. Use the authorized proposal and review path for governed records. Where unsupported, leave a local draft and explain the gap.

For allowed direct writes, use the confirmed project, intended visibility, draft stage and stable idempotency key per logical change. For edits re-read head and version, use expectedVersion and the matching parentRevisionId for content, and preserve unrelated edits. After an uncertain response, reconcile before retrying. On conflict re-read, compare and resolve the changes before resubmitting. Verify the saved content, project, links and new revision. Report exactly what changed. Drafting or publishing grants no approval, work dispatch or release authority.
