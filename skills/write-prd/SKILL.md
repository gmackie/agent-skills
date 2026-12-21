---
name: write-prd
description: Write, deepen or review a long-form product requirements document for a product launch. Connect requirements to customer outcomes, including Kanbanger SHIPs, or audit suite launch coverage. Use for product discovery and launch planning, including requests for write-PRD.
metadata:
  tags: "planning,product,requirements"
  groups: "issue-workflow"
  invocation: "model"
---

# Write a product PRD

Start with the decision the reader needs to make. For an initial launch, find the smallest useful result a specific customer can achieve independently. A SHIP describes that result. A PRD defines what the product must do to produce it. Engineering objectives belong in EPICs and implementation steps in issues.

## Choose the deliverable

- **Full PRD is the default.** Read [Long-form PRD guide](references/long-form.md) and follow it for new drafts and substantial revisions. Aim for 3,500–6,000 words for a focused launch and go deeper for multiple audiences or SHIPs. Adjust depth to the decisions at stake. Make the first page easy to skim and give product, design, engineering and QA enough detail to make decisions independently. Deliver the complete document even when the chat summary is short.
- **Revision.** Read the whole draft and feedback first. Preserve decisions, local IDs, source links and useful detail. Recheck current behavior before proposing new features. Explain changes to scope or acceptance and keep old IDs traceable when splitting work. Never inflate a narrow edit into a rewrite.
- **Review only.** Use the challenge pass in the guide. Rank decision blockers, cite the affected passage, give a counterexample and propose a repair. Leave the document unchanged unless asked to edit.
- **Brief, SHIP card or coverage audit.** Keep the requested output compact. A suite inventory does not require a full PRD for every row.

## Establish the scope

- Resolve the product from the request, working directory and registry. Distinguish the suite from any product sharing its name. If several products fit, ask which one. Preserve any audience, launch cohort, constraints and non-goals the user supplied.
- For a mono registry, verify the expected Forgejo remote against repository guidance and compare the local tracking ref with remote main. Fetch main if needed and authorized. Use a requested historical revision when specified. If offline, disclose the snapshot and freshness gap.
- In repositories with `registry/products.json` and `products/<id>/product.json`, run `python3 <skill-dir>/scripts/inventory.py <mono-path> --product <id>`, omitting the product filter for suite work. The helper reads local `forgejo/main` by default and accepts `--ref <sha>`. Read the returned manifest and product-specific docs, tests and user flows **at that commit**. A worktree may be much older. For other layouts use equivalent pinned sources or mark the evidence missing.
- Read the owning project's guide and related plans. For Kanbanger use [Kanbanger planning](references/kanbanger.md). Otherwise map SHIPs to the project's own outcome records. Match by actor, job and success condition. Preserve the original request and existing decisions. Distinguish observed behavior, documented intent, proposed changes and unresolved assumptions. Cite the source revision behind material claims.

## Shape the launch

Follow one real example from the user's starting state through first value. What is painful today? What can they do afterward? Which failure would destroy their trust? Resolve factual questions from evidence. Ask a focused question when different answers materially change scope. Otherwise make assumptions explicit and continue with a draft.

Prefer an existing SHIP that covers the same journey. Explain partial matches and propose only the missing behavior. Split outcomes when a customer can independently use and evaluate each one. Multiple SHIPs can share a PRD and a SHIP may need several PRDs. Keep roles, endpoints and screens together when they serve one result.

For suite coverage, return one row per current registry ID with project evidence, existing SHIP/PRD and stage, proposed outcome or gap, decisive test and next decision. Reconcile missing and duplicate IDs against the inventory. Flag uncertain project bindings. For a coverage request, stop at this review unless asked to draft full PRDs. For multiple full PRDs, keep product ownership and evidence separate and cross-link shared journeys.

## Deliver and verify

For a complete document, use the user's location or revise the existing draft in place. Otherwise save a local Markdown draft outside the product checkout when possible. Link the file and summarize the recommendation, largest uncertainty and what was checked. If no file output is available, provide the full draft inline.

Read the result once as a customer and once as a skeptical release owner. Check for orphan requirements, overstated evidence and contradictions across the narrative, criteria, rollout and metrics. Test the proposed rules against a near miss that looks successful. Fix issues before handoff. Keep the draft local unless the user requests publication. Follow [Kanbanger planning](references/kanbanger.md) for authorized writes.
