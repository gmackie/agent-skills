# Worked example · Send exactly the invoices I reviewed

All names, IDs and observations below are illustrative. The checks have not been run.

## How the boundary was chosen

A proposed billing PRD covers selecting invoices, downloading a file, scheduling a weekly report and protecting access. Existing SHIP S2 already lets a bookkeeper export invoices but leaves the selection ambiguous. Amend S2. A weekly report serves a separate recurring job. It can be evaluated without a manual download, and the bookkeeper can close the current period without scheduling anything.

| Outcome | PRD B, revision 4 | Decision |
|---|---|---|
| S2 · Download the reviewed invoices | R1 selection, R2 export, R4 access | Amend the existing outcome first. |
| Local proposal S3 · Receive the weekly exceptions report | R3 scheduling, R4 access | Separate proposal. Verify delivery and revocation independently. |

The permission check is shared. Making it a third SHIP would leave both customer journeys incomplete.

## S2 · Download exactly the invoices I reviewed

**Draft amendment** to Billing S2 revision 2. The billing product owner decides whether to pilot it with bookkeepers closing a period. Source requirements come from PRD B revision 4.

**Promise.** When a bookkeeper confirms invoices 7 and 9 for reconciliation, the downloaded file contains exactly those invoices. Today the bookkeeper compares the file to a screenshot. We expect fewer repeat exports, but we have no baseline yet.

**Journey.** The bookkeeper reviews two IDs and confirms the export. Invoice 12 arrives during processing. The file still contains 7 and 9. If permission to invoice 9 expires, the old download is refused. The bookkeeper can review the remaining authorized selection and explicitly request a new file.

**Scope.** Start with one company and one file format. An external accounting connection is optional. If the required authorization service is unavailable, withhold the file and offer a retry. Recurring delivery belongs to S3.

### Proposed release gates

| Gate | Starting condition and action | Expected result | Verifier and evidence |
|---|---|---|---|
| G1 · R1, R2 | Confirm 7 and 9, then add 12 before download. | Only 7 and 9 appear, once each. A file with 7 and 12 fails despite having two rows. | QA compares confirmation IDs and parsed file IDs on the pilot build. |
| G2 · R4 | Revoke access to 9 after generation and open the old link. | No file or restricted details are returned. | Access reviewer checks the denied response and redacted audit record. |
| G3 · R2, R4 | After denial, confirm 7 alone and retry the same request after a timeout. | One logical export with one row for 7. The earlier link remains unusable. | Bookkeeper compares the new selection, file and attempt history. |

### Decide whether to expand

For the first two weeks, divide confirmed selections reconciled correctly on the first attempt by all confirmed selections. Deduplicate retries by selection ID and count missing outcomes as unresolved in the denominator. Compare the confirmation log with the pilot participants' reconciliation records. Establish the manual baseline and agree on the improvement threshold before starting.

Track wrong or unauthorized files per delivered file and report the absolute count. Stop on any disclosure or incorrect selection. Disable new downloads, revoke outstanding links and investigate affected exports. Already downloaded copies may remain outside the service. Expand only after the gates pass and the pilot clears both the agreed value threshold and the safety check.

**Handoff.** Return S2, G1 through G3 and the unchanged R4 dependency to the PRD owner. Ask who can revoke downloads during the pilot. Keep S3 out of this amendment.
