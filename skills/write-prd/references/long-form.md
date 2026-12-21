# Long-form launch PRDs

Use this as an editorial guide. Adapt headings and examples to the product. Keep one decision at the center of each section. Depth comes from resolving ambiguity about what people can accomplish, where a promise ends and how a team will know it worked.

## Gather evidence before writing

Read the existing PRD, related SHIPs, real user instructions, representative screens or commands, relevant enforcement code and tests. Look for an example fixture that can expose failure. Search for earlier decisions and contradictory evidence, including functionality that already solves part of the problem. Record the exact source and what each observation can establish. A repository test describes expected behavior. A fresh run establishes only what that run exercised. Customer demand needs separate evidence.

If a market claim drives the decision, check current primary sources and cite them beside the claim. Use public search terms that reveal no private information. Inspect the existing workaround as a competing solution. Never invent interviews, quotes, market sizes, adoption numbers, costs, launch dates or named owners. Turn missing evidence into a research question, an inexpensive way to answer it and the decision that would change.

For a material fork, describe the choices and recommend a default. Ask for user input if the choice prevents responsible drafting. Otherwise label the assumption and show what changes if it is wrong.

## Write the document

### 1. Decision and boundaries

Open with a short recommendation, intended customer, scope, decision owner or responsible role, draft status and strongest reason to wait. Explain why this matters for the launch and what stays useful outside the suite. Give the reader a way to navigate the longer document. For revisions, summarize changed scope and preserve previous decisions or flag them for reconsideration.

### 2. Problem, customer and value

Show how the job gets done today, where it breaks down and who pays the cost. Separate observed facts from hypotheses. For each material audience, identify the trigger, constraints, current alternative, unmet need, expected change and reason to switch. Explain who benefits, who authorizes, who operates and whose needs are deferred. Distinguish an agent acting on a person's behalf from the person accountable for the result.

Connect customer value to a product goal. Compare the proposal with doing nothing and at least one smaller intervention on common criteria such as time, reliability, cost and trust. State when the alternative wins. Support the choice with evidence or a way to challenge it.

### 3. SHIPs and scope

Write independently readable SHIP cards with stable local IDs or linked Kanbanger records, reuse or amendment status, actor, trigger, journey, result, measure, launch gates and dependencies. Explain the order of delivery and why a customer would use each slice on its own.

Separate pilot essentials, wider release obligations, later improvements and exclusions. For each consequential exclusion explain the cost of deferring it and what would reopen it. Preserve the user's priorities. Explain the smallest useful fallback if the preferred solution slips.

### 4. Journeys and the experience

Walk through a realistic named example with concrete input, the information visible at each decision, permitted actions and the final evidence. Include a first use, a repeat or handoff, a failure and recovery, and a denied action when relevant. Show what changes if an important dependency disappears. Use sample labels, messages or a small state table where they remove ambiguity.

Group numbered stories by role or job. Explain why each matters, its priority and how a reviewer can demonstrate the result. Write enough to cover materially different outcomes. Avoid a story for every click. In workflows with persistence, distinguish empty, pending, partial, stale, denied, failed and completed results where relevant. Specify which result wins if updates arrive late, an action repeats or permissions change.

### 5. Requirements and independent acceptance

Give every important rule an ID and priority. Link it to its SHIP, relevant story and acceptance scenarios. Describe observable behavior, rationale and limits. Use concise tables for traceability and prose for complex interactions. Keep product decisions distinct from engineering tasks.

For each acceptance criterion, specify initial conditions, actor and action, observable result, verifier and evidence. Include a counterexample that would fool a naive implementation. Check failure, cancellation, retry, permission changes and restoration where relevant. Trace shared rules once and add surface-specific differences. Reconcile inherited IDs explicitly.

Example of the desired precision for a hypothetical export feature

> **R3 · Export the reviewed selection.** The reviewer must be able to reproduce the exact set shown at confirmation.\
> **AC3a.** Given a selection of invoices 7 and 9, when a third invoice appears during export, the reviewer receives only 7 and 9. QA compares the confirmation and exported IDs.\
> **AC3b.** If access to invoice 9 is revoked before download, the old link yields no file. An authorized reviewer can start again. QA checks the denied response and verifies that the replacement omits 9.

### 6. Constraints, surfaces and trust

Identify the objects a customer recognizes, who owns each one and what changes its identity or visibility. Cover privacy, accessibility, retention, portability, response times, reliability and support burden where they change a decision. Give meaningful quality targets a measurement method. Label provisional thresholds and specify how to calibrate them.

Use the product contract to identify required interfaces. For the Gmacko suite, distinguish declared status, observed capabilities and proposed parity on web, iOS, Android and remote OAuth MCP. Include essential local interfaces. Document required smoke evidence and gaps. Identify agent delegation, human review, revocation and recovery. Test direct and portal access under the same product authorization and tenant boundaries. Explain safe behavior without optional Gmacko services, with a standard provider and during loss of a required authority. A limited pilot cannot establish full product qualification.

### 7. Measurement and learning

Define activation, sustained value and potential harm separately. For each material measure give the population, numerator, denominator or unit, window, source, exclusions, baseline, target or calibration plan and resulting decision. Cover missing events, duplicate attempts and selection bias. Include a worked example for any ambiguous denominator. Minimize data collection.

Separate controlled acceptance tests from evidence of actual adoption. Choose a comparison, decide how to handle inconclusive results and state what would make the team prefer the existing workflow. Document unresolved tradeoffs between safety, usefulness and speed.

### 8. Release, risks and decisions

Specify rollout phases with entry and exit conditions, accountable roles, dependencies, support or training needs, and evidence required to advance. Name the most serious failure modes, the first signal, who can stop expansion, how to recover and what cannot be undone. Include a safe route for existing users and data.

Rank the assumptions that could invalidate the plan. Give each a cheap test and a result that changes the recommendation. End with open questions tied to a decision, the role able to resolve it and the last responsible point to decide. Include a short evidence index with revisions and limitations.

## Challenge pass

Read the draft from the perspectives of a first-time customer, a skeptical operator and a reviewer who must accept or reject it. Do this directly. No independent review is implied.

- Can the team meet every criterion while the customer still fails? Write out the most plausible case and repair the gap.
- Can a successful result for the wrong user, version or environment be mistaken for success? Which visible behavior prevents it?
- Does each SHIP map to a customer measure, a demonstrable journey and acceptance evidence? Does every required behavior serve a SHIP? Check every ID in both directions.
- Could the metric improve because users stop trying, retries disappear or failures go unobserved? Identify the companion measure.
- Which claims are unsupported, and what could falsify the most important one? Correct unsupported claims and report remaining uncertainty.
- Remove repeated summaries and generic filler. If the draft still reads like a brief, deepen the decisions, alternative journeys, concrete examples and release evidence before handing it over.

## Public methods consulted

These references explain the editorial choices. They are optional reading and provide no authority to publish or execute a plan.

- [Anthropic · Write Spec](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/write-spec/SKILL.md) informed persona coverage, priority and early versus long-term measures.
- [Matt Pocock · To Spec](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/to-spec/SKILL.md) informed broad story coverage and testing at observable boundaries.
- [Paweł Huryn · Create PRD](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/create-prd/SKILL.md) informed customer segments, alternatives and the change in value for each job.
- [GitHub · Spec Kit](https://github.com/github/spec-kit/blob/b99507125d854013ce545171d85d563da5be76cc/templates/spec-template.md) informed independently demonstrable journeys and acceptance scenarios.
- [Ralph · PRD](https://github.com/snarktank/ralph/blob/6c53cb0b831ebe8739c6a003e22af14902d8b0b5/skills/prd/SKILL.md) informed numbered requirements and verifiable criteria.
- [PM Skills · Red Team PRD](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/commands/red-team-prd.md) informed assumptions and inexpensive ways to disprove them.
- [PM Skills · Pre-Mortem](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/pre-mortem/SKILL.md) informed release risks and response priorities.
