# RMA dashboard v1.5 — process and quarterly workflow

**Status:** Draft process for the fictional v1.5 hands-on test, 23 December 2026. Sections describing a future quarterly process are proposed and require approval and source mapping before actual use. Keep the existing valuation calculations and MAR 8.1 review and sign-off unchanged.

## 1. Roles and records

Suggested roles, subject to the team's existing controls: the **preparer** assembles and validates source data, the **reviewer** independently checks mapping, movements and narrative, and the **process owner** resolves exceptions and confirms the approved version. The dashboard does not verify identities or assign formal responsibilities.

Keep the dashboard HTML, approved source records, populated CSV, separate mapping register, reviewer-owned controls, benchmark-decision JSON, exception log and prior-quarter exports under the applicable approved version and retention controls. The dashboard's browser state is temporary: explicitly export files to retain them.

## 2. Run tonight's fictional test

1. Download the v1.5 hands-on ZIP, unzip it, and open `RMA-dashboard-v1.5.html` in Edge or Chrome. This build has not yet been tested in a real browser by the developer; report any rendering or file-picker issue.
2. Select **Load fictional eight-quarter demo**. Alternatively select `RMA-synthetic-test-data.csv` under **Load canonical CSV**.
3. Select the reporting context, quarter and movement driver. Use the quarter buttons beneath the chart to navigate. Check the bridge, original synthetic commentary, source page and the separately labelled draft. The average and sample SD require four eligible earlier observations; excluded event quarters and missing periods are not zero.
4. To test a revision, select `RMA-synthetic-revision.csv` under **Append CSV** and confirm after reviewing the fictional reviewer, date and reason. Select **2025-Q1**: the revision history lists the replacements while the original rows remain in the CSV. Select **2025-Q2** to see the deliberately created continuity exception. This example demonstrates a control, not a completed correction of the underlying history.
5. To test import exceptions, reload the demo first. Load `RMA-invalid-fixture.csv` or `RMA-exception-misclassified.csv` separately; they should be rejected. Load `RMA-exception-rounded.csv` or `RMA-exception-missing.csv` and select **2025-Q1**; the bridge should be pending. The previous dataset remains when an import is rejected.
6. Select **Export loaded CSV** to save a new CSV version. If you excluded benchmark observations, select **Export benchmark decisions** as well; reload that JSON with **Load benchmark decisions** when needed. These are separate files and are not automatically saved.

## 3. Proposed initial historical population — later, after approval

1. Agree the approved environment, one closed historical quarter, product/segment, legal entity, jurisdiction, reserve basis, measure, perspective and currency. Identify the original report, supporting analysis and a genuinely independent control source.
2. Prepare one source-to-dashboard mapping using the blank 49-column register. Record source locations, source line roles, units and signs, hierarchy and whether rows are additive. Have an appropriate reviewer approve the mapping. The prototype does not import or execute this register.
3. Populate the 93-column canonical template by record type: balances, movements, commentary, controls, events and sources. Keep original reported values and units; mark rounded or unavailable values rather than inventing exact cents or treating missing values as zero. Provide unique IDs, source version, reporting context and applicable commentary links. Preserve verbatim commentary and page references.
4. Load the proposed data only after the organization has authorized the environment and use. Reconcile opening and closing reserves and **each** movement driver to source and independently maintained controls. Review original and adjusted unexplained, segment rollups, basis-change inclusion and source commentary. Resolve or document exceptions; an arithmetic tie by itself is insufficient.
5. Obtain review under existing procedures. Only after the first quarter's mapping and reconciliation work as intended should the process owner consider extending it to the remaining historical quarters. Retain older records outside the eight-quarter display for history.

**Current gate:** The build is synthetic only. Real historical mapping, enterprise workbook input, source completeness, independent controls, browser/accessibility checks and formal actuarial acceptance remain open.

## 4. Proposed recurring quarter-end process — later

1. Start from a controlled copy of the most recent reviewed CSV and its source/mapping version. Preserve a read-only prior copy according to company policy. Identify the new quarter's approved Excel analysis, source report and independently prepared controls.
2. Map and prepare new quarter rows with stable IDs, reporting dimensions, original values/units, precision, source metadata and commentary associations. Confirm no inappropriate summation across reserve measures or gross/net perspectives. Apply approved source-defined aggregation rules; the current prototype only supports a fictional rule.
3. Open the dashboard and load the existing CSV. Use **Append CSV** for new rows with the identical headers. The importer retains history and blocks duplicate record IDs and conflicting source keys. The display shows the latest eight calendar quarters; the export retains older underlying rows.
4. Verify source completeness, opening-to-closing and driver-by-driver movement, basis changes exactly once, original/adjusted unexplained, continuity and segment totals against independent controls. Investigate all errors and pending checks. Rounded values do not receive a fabricated exact-cent reconciliation.
5. Review the historical trend and any flagged movements, document comparison exclusions and export the decisions file. Review current-quarter commentary and supporting evidence; historical notes are precedent only. Resolve or explicitly escalate open issues.
6. Export a new CSV and decisions JSON into the approved controlled location. Record the dashboard build, source versions, mapping version, controls, reviewer, exceptions and approval evidence. Complete the existing MAR 8.1 preparation and sign-off separately.

## 5. Correcting a record

For a supported financial record, prepare a separate CSV with the same headers and a **new** `record_id`, the existing `source_record_key`, and `source_revision_of` pointing to the predecessor. Maintain the same record type, quarter, reporting context and movement driver. Populate `mapping_decision_owner`, `mapping_decision_date` and `exception_disposition` with the reviewer, valid date and reason. Preserve the original source values and references; provide new source metadata when appropriate.

Load the existing dataset, append the revision CSV and review the confirmation. The prototype retains predecessors and shows a revision history; it rejects forks, disconnected chains and missing reviewer details. It does not authenticate the reviewer or prove authorization. Source and commentary records are not replaced through this revision mechanism: retain original wording and add separately identified commentary where needed. Reconcile all affected totals and subsequent-quarter continuity, and have an independent reviewer approve the change using existing controls. Export a new version only after review.

## 6. Decisions and unresolved issues

The benchmark-exclusion JSON records an owner and reason, but does not identify or bind itself to the precise source version. Reload it only after checking it against the current data. When inputs are corrected, revisit prior exclusions. The dashboard does not provide full lifecycle management, authenticated approvals, a complete source mapping engine, or formal report generation. Maintain the exception and review trail in the approved work system.
