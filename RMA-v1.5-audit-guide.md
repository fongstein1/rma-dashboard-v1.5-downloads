# RMA dashboard v1.5 — audit and control guide

**Document status:** Draft for a synthetic prototype review, 23 December 2026. **Build:** v1.5 hands-on test, packaged alongside this guide. **Use:** orient a reviewer to evidence and open controls. It is not an audit opinion, a control certification, an approved production procedure, or a replacement for the existing MAR 8.1 review and sign-off.

## 1. Purpose and boundary

The offline HTML presents reserve movement data and source commentary supplied in a local CSV. It does not generate the underlying valuation, independently verify its inputs, or execute the source mapping register. It must be tested with fictional data until the organization approves the environment, source access, mappings, controls and intended use. Actual company figures, policies and internal commentary stay in approved corporate systems. Do not use public sites or personal repositories for actual work material unless explicitly approved.

The dashboard displays one exact combination of segment, product, company, jurisdiction, basis, reserve measure, perspective, treaty and currency. Measures such as NPR, DR and SR may overlap; gross and net are not interchangeable. Never treat a displayed total as evidence that unverified classifications or completeness are correct.

## 2. Evidence inventory

The following items are **proposed records to retain under the organization's existing retention policies**; the prototype does not create or secure a complete audit trail.

| Evidence | Purpose / reviewer action |
|---|---|
| Reviewed dashboard ZIP, HTML version and checksum | Identify exactly which build ran; record the SHA-256 and retain the same version used in the review. |
| Approved source files and version identifiers | Identify the original PDFs/workbooks and independent controls, report periods, owners, dates and, where permitted, hashes. Confirm their provenance and independence. |
| Source-to-dashboard mapping register | Record source page/table/row or workbook sheet/cell, mapping rule and version, units, signs, hierarchy, treatment of adjustments and reviewer decisions. The provided 49-column register is a blank template; the dashboard does **not** apply or validate it. |
| Input and export CSV versions | Preserve original records, schema and source metadata, plus dated prior and current exports. Record who produced each version and how completeness was checked. |
| Revision batch and review decision | Preserve each proposed correction, original record ID, `source_revision_of`, stable source key, reviewer, review date and reason; retain evidence of authorization separately. The prototype does not authenticate the reviewer. |
| Independent reconciliations | Retain reviewer-owned opening, closing and movement controls, detailed driver comparisons, residual analysis, segment rollups and explanations for every difference. Confirm their source is genuinely independent. |
| Commentary review | Retain original wording and exact citation, linkage decisions, unresolved mappings, and human review of current-quarter draft narrative. Historical commentary is context, not proof of the current cause. |
| Benchmark decisions | Preserve the exported exclusions JSON plus source version, reviewer, reasons and revalidation evidence. The sidecar is not bound to source hashes and is not an authenticated approval trail. |
| Exceptions, tests and approvals | Retain import messages, unresolved issues, test outputs and existing MAR review/sign-off records. Do not treat dashboard statuses as formal approval. |

## 3. Control matrix

| Risk | What this build does | What an independent reviewer must establish |
|---|---|---|
| Missing or duplicated records | Rejects duplicate IDs and certain invalid fields; retains previous dataset on rejected import. | Reconcile complete source populations and expected drivers; a clean import does not prove completeness. |
| Incorrect units, signs or false precision | Uses signed integer cents for exact, reported amounts; missing, rounded or unknown-precision values hold the exact bridge pending. | Trace original values, unit scale, sign conventions and conversions; resolve rounding without inventing precision or distributing differences. |
| Wrong driver offset by another | Compares additive movements with the balance change and one reported movement control. A one-cent total difference fails. | Compare each driver and source row against a separate control; equal and opposite errors can leave the total unchanged. |
| Double counting | Holds duplicate additive driver codes, certain additive subtotal/total/control rows and parent/child pairs pending; restricts bridge to its fictional rule. | Independently establish complete source hierarchy, source adjustments and basis-change inclusion exactly once. The synthetic rule is not an approved production mapping. |
| Independence | Describes a match as an arithmetic tie even where a separate source is asserted. | Inspect the underlying source and preparation process; different IDs or an independence label alone do not establish independence. |
| Continuity | Compares prior closing and selected-quarter opening in exact cents where available. | Investigate any differences, missing period, population change or source revision. A tie is arithmetic only. |
| Historical commentary | Displays original or source text with scope, link status and source references; multi-driver links are possible. | Check exact wording, source page, linked drivers and broader scope; resolve provisional or missing links. Do not infer current-period causation. |
| Revisions | Financial revisions require a new ID, matching predecessor/key/context/quarter/driver, reviewer, date, reason and confirmation. Original rows remain. | Verify reviewer authority, evidence and sequence externally. Authentication, immutable audit logging and formal approval are not implemented. |
| Benchmark | Uses at least four eligible earlier points, sample SD, and excludes flagged event quarters. Exportable exclusions record a reason and owner. | Confirm comparability, selection and reasons; bind decisions to the reviewed input externally. A band breach is an investigation prompt, not a conclusion. |
| Formal reporting | Shows an assembly placeholder and explicitly indicates no MAR approval. | Retain the existing MAR reporting, review, attestation and sign-off process. Full report/PDF assembly is not implemented. |

## 4. Suggested review sequence

1. **Identify the build:** Record ZIP and HTML checksum and input versions; verify the intended reporting quarter and reporting context.
2. **Review the mapping:** Sample source rows and commentary against the mapping register; inspect all unmapped, provisional, rounded and unavailable inputs. Confirm that additions, deletions, basis changes and adjustments are not double counted.
3. **Reconcile independently:** Agree opening and closing balances, each driver, original and adjusted unexplained, and segment rollups to independently maintained controls. Review adjacent-quarter continuity. Stop on unexplained differences; do not declare the source reconciled merely because the dashboard shows an arithmetic tie.
4. **Review commentary and benchmark:** Check source text and citation, quarter and link scope; document exclusions and review generated draft observations separately. Do not carry a historical explanation forward as an established current cause.
5. **Disposition and sign-off:** Record evidence, owner, date and unresolved issues in the approved work system. Apply existing MAR review and sign-off. The prototype neither authorizes nor records formal approval.

## 5. Verified evidence and open gates

The test package's JavaScript core and simulated-DOM checks exercised fictional imports, CSV round-trip, source commentary, one-cent discrepancies, rounded/missing inputs, revision preservation and chain/fork rejection, overlap checks, continuity exceptions and a benchmark exclusion. These results do not verify actual Edge/Chrome rendering, assistive technology, enterprise files or production controls. No real MAR historical quarter or Excel-to-CSV mapping was tested. The sample movement control uses the same fictional source and is explicitly **not independent**.

Before any real-data pilot, complete and approve environment and confidentiality arrangements; source-field and hierarchy mappings; independent control design; source-change and decision versioning; access-controlled review; a reviewed one-quarter reconciliation at both total and individual-driver level; actual browser/accessibility tests; and the organization's existing security and model/tool reviews. Record open exceptions and obtain the relevant owners' approval under existing procedures. Do not infer that this list substitutes for corporate policy.
