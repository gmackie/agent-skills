---
name: write-ship
description: Draft, revise, split or review a customer-facing SHIP for product planning. Turn an idea or PRD into independently useful launch outcomes with release criteria and measures of customer value. Use for Kanbanger SHIP documents and PRD-to-SHIP mapping. Exclude requests to ship code, deploy, merge or publish a release.
metadata:
  tags: "planning,product,outcomes"
  groups: "issue-workflow"
  invocation: "model"
---

# Write a SHIP

A SHIP is a unit of value a customer can experience and a team can evaluate. Lead with the result in the customer's words. A PRD explains the behavior needed to deliver it. An EPIC describes engineering work. A team can finish that work while the customer still fails.

## Start from the evidence

- **From an idea**, identify the specific customer, the moment that prompts action, how they cope today and what they should be able to do afterward. A developer or internal operator can be the customer. Name the accountable person when an agent acts for them. A PRD is optional.
- **From a PRD**, read the actual revision, including exclusions, stories, acceptance criteria and open decisions. Preserve identifiers and existing commitments. Map the relevant requirements and criteria to each outcome. Flag contradictions or missing coverage instead of silently changing the PRD.
- **For a revision**, read the current SHIP and its linked plans. Keep its identity, working links and criterion IDs. State what changed, which evidence needs to be collected again and what still holds.
- **For review only**, report the highest-impact gap first, a concrete way the promise could fail and the smallest correction. Leave documents unchanged.

Check the owning project, product guide, existing SHIPs and relevant user flows or tests. Cite exact revisions where available. Use [Kanbanger planning](references/kanbanger.md) when working with Kanbanger. If a source is inaccessible, identify the resulting uncertainty. Distinguish customer evidence from documented intent, observed behavior and proposals. Resolve factual questions from the available sources. Ask a focused question if a choice prevents a meaningful draft. Otherwise state the assumption and proceed.

## Decide what belongs together

Compare the actor, trigger, end result and proof with existing SHIPs. Reuse a match. Propose an amendment if the same customer needs a stronger version of the same result. Explain the gap before proposing a new SHIP. Never infer uniqueness from a title search alone.

Use this split test. If the second part disappeared, could a customer still complete a useful job and could a reviewer measure its success independently? Apply the test in both directions. Separate independent outcomes, link dependencies and explain delivery order. Keep necessary steps, clients and safeguards together. A screen, API, migration or set of tickets rarely delivers a whole outcome by itself.

A PRD can support several SHIPs and one SHIP can draw on several PRDs. When splitting a plan, give a short mapping of outcome, source requirement IDs, shared criteria and exclusions. Identify unmapped launch requirements and explain deferrals. See the [worked example](references/example.md) for a split, a partial match and a false success.

## Write one readable document per outcome

Use the requested format or the structure below. Make each SHIP understandable without opening the PRD. Put the customer promise first and keep detailed design and implementation in linked artifacts.

1. **Title and identity.** Use a verb and a result. Include the existing ID or a clearly provisional local key, owning project, decision owner if known, status, audience and linked revisions. Explain whether this is a new proposal, reuse or amendment.
2. **Promise and value.** Describe the trigger, current workaround, cost and changed outcome. Give a concrete before-and-after example. Label unverified demand and identify what would change the recommendation.
3. **Customer journey.** Walk through an example from the starting condition to observable completion. Explain what the person sees, decides and can recover. Include the most consequential interruption or denial and a safe next action.
4. **Boundary.** Separate the smallest useful release, pilot limitations, later outcomes and explicit exclusions. Name dependencies, who controls them and what happens when they fail. For suite products, show standalone value and preserve required authorization even when an optional integration is absent.
5. **Release criteria.** Give each gate a stable ID, initial condition, action, observable result, independent verifier and expected evidence. Link applicable PRD criteria. Include success, a plausible false success, failure and recovery. Cover permissions, isolation and revocation where relevant. Distinguish proposed checks, observed passes, failures and missing evidence. Name the candidate, environment and scope a pass covers.
6. **Customer measures.** Specify a value measure and a harm measure. Define cohort, numerator, denominator or unit, time window, data source, handling of missing observations and a target or calibration plan. State what would justify expanding, holding or withdrawing. Delivery receipts alone cannot establish adoption.
7. **Decision and recovery.** Name the next decision, who can make it, remaining blockers and the evidence that would resolve them. Give a stop condition and recovery path. Say what cannot be undone. Link related SHIPs, requirements and engineering objectives without inventing tracker records.

## Check the promise and hand off

Try to satisfy every gate while leaving the customer worse off. Test the wrong version, wrong audience, a retry, or a metric that improves when failures vanish. Repair the weakest criterion. Check that each gate protects the outcome and every launch claim has evidence or an explicit gap.

Return the draft locally in the requested location or inline. Include a short summary of the decision and unresolved questions. For a follow-on PRD, pass the SHIP key and revision, scope, gate IDs, measures and uncertainties to `$write-prd` when available. Preserve the same IDs on the return path. Only create or update live planning documents when requested. Writing a SHIP grants no authority to approve, schedule, implement or release it.
