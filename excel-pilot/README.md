# Reserve Movement Analysis — Excel pilot (v1.5.2 review)

**Synthetic research candidate only; not a production valuation system or sign-off tool.** This is an isolated test of the single-workbook handoff. It keeps the v1.5.1 canonical CSV calculations, controls, source trace and audit-session flow intact. The actual Copilot population exercise and corporate mapping/acceptance are still pending.

## Try it in about five minutes

1. Put `dashboard.html` and `sample.xlsx` in a folder on your machine. Double-click the HTML in Chrome. The reader is embedded; no installation, server, upload service or internet is required.
2. Select **Load Excel workbook**, choose `sample.xlsx`, and wait for **Excel imported 137 canonical records and local mapping register**. The synthetic 2025-Q1 to 2026-Q4 data includes 129 declared source-to-target mappings. Click a quarter and driver to explore the movements, trace, commentary and prior comparability band.
3. Make a COPY of the workbook and edit a literal value in Reasonability Thresholds (e.g. change the default SD multiplier from 1 to 2). Save and reopen via the same file picker. Compare the band. To avoid overwriting the included evidence example, always copy it before modifying it.
4. Export complete audit session to retain the normalized canonical CSV, mapping, bound comparison exclusions and threshold policy. Restore it from the existing control. A CSV-only export does not save threshold overrides; do not open untrusted exported CSV directly in Excel as its spreadsheet interpretation may differ from the dashboard.
5. When preparing a new reporting quarter, give this workbook to approved Copilot inside the corporate environment; ask it to make a copy, populate it from approved sources, then use the Excel file picker on this dashboard. **Do not rely on a plausible-looking dashboard or an arithmetic tie as approval.** This pilot supports the fictional SYNTHETIC_BRIDGE only; a corporate mapping and validation adaptation is required before real use.

## Workbook structure

Every tab has one named table with one header row at row 1; no merged fields. The workbook contains one reporting context; use Product Mapping to declare additional approved contexts. A historical canonical record's `canonical_order` must be unique, contiguous, and stable. All canonical columns are present in the four record tabs (unused columns are hidden, not deleted; unhide for additional supported fields).

| Tab | Named table | Purpose |
| --- | --- | --- |
| Reserve Movements | tblReserveMovements | BALANCE, MOVEMENT canonical rows, amounts, scope, source keys |
| Commentary | tblCommentary | COMMENTARY rows, related record IDs, source excerpts, review status |
| Validation | tblValidation | CONTROL, EVENT rows, independent declared controls and exception records |
| Source Register | tblSourceRegister | SOURCE records, filename, version, SHA-256, source identity |
| Product Mapping | tblProductMapping | Unique exact context key and product name (separate gross/net etc.) |
| Reasonability Thresholds | tblReasonabilityThresholds | Global default and optional specific context/driver overrides |
| Mapping Register | tblMappingRegister | Existing v1.5.1 49-field declared source-to-target mapping slots |
| Metadata | tblMetadata | Workbook schema 1.0, canonical schema 1.5, reporting quarter, source, prep date |
| Data Dictionary | tblDataDictionary | Canonical field definitions and input conventions |

Numeric amount fields ending in _cents are signed integer cents (Excel numeric cells only if exact, safely representable, and fewer than 16 digits; otherwise decimal integer text). Preserve source-reported amount/unit as literal text, and retain signs. Dates are literal ISO YYYY-MM-DD strings; quarters YYYY-Qn. Blank means missing, not zero. Use text for identifiers, codes, hashes, exact source amounts, and dates. No formulas, Excel errors, calculated columns, merged cells, or external lookups: the importer rejects any formula (even cached values), so Copilot must supply values. Keep column order, sheet names and header rows exactly; append rows inside tables without leaving blank rows. Use separate stable record IDs and source keys; do not merge gross/net, currency or non-additive reserve measures. For thresholds, `*` is the default wildcard; exact context + driver takes precedence over context-wide, driver-wide, then global. SD multipliers 0.1–10 and at least 4–7 eligible prior quarters; an SD band is not a determination that movement is reasonable.

## Copy-ready Copilot prompt (inside approved environment)

I want to test whether a single structured Excel file can feed my reserve movement dashboard reliably. Please make a COPY of sample.xlsx and populate its existing nine named tables from my approved inputs. Preserve the sheet names, exact header order, record types, schema versions, stable IDs and canonical_order sequence; update metadata to the latest quarter. Retain values as literal cells, signed integer cents, ISO text dates, and exact source identifiers, filenames, versions, units, original labels, original amounts and locators. Record commentary verbatim, explicitly link record IDs, and distinguish source facts from draft commentary. Do not fabricate research, source hashes, independent controls, checks, mapping approvals or missing values; blank is missing. Before presenting the workbook, reconcile opening-to-closing and each driver independently against the actual approved mapping, and record exceptions rather than forcing a tie. Don't reuse SYNTHETIC_BRIDGE as a real aggregation rule. Preserve multiple statutory companies, jurisdictions, products, reserve measures, currencies and gross/net as distinct contexts. Do not use formula cells or formula cached values; populate literal validated values. If the workbook or dashboard cannot represent a required mapping or driver, list the limitation separately. Return the populated workbook and a brief exception/reconciliation summary. I will use the offline Excel picker as the actual acceptance test. Do not transmit company files outside my approved environment.

## Reader and offline behavior

SheetJS Community Edition 0.20.3 (Apache 2.0) is pinned and embedded entirely in dashboard.html. Official distribution: https://cdn.sheetjs.com/xlsx-0.20.3/package/dist/xlsx.full.min.js ; original SHA-256 CC015130AA8521E7F088F88898EBA949CCDCBFB38DF0BD129B44B7273C3A6F41. Full license is included in the HTML comment. Content security policy disallows network connections. Actual table metadata, header order, extent and worksheet relationships are checked; external relationships are rejected. Workbook limits: 15 MB compressed, 80 MB declared ZIP expansion, 2,000 entries, up to 15,000 canonical rows. These limits are defensive checks, not a formal malicious-file sandbox; use trusted workbooks from your approved preparation workflow.

## Review boundary

Chrome file:// synthetic parity confirmed across all eight quarters and 48 quarter/driver combinations, including the identical canonical export. 38 targeted cases passed, including reconciled edited amount and commentary, stale cached formula rejection, exact large integers and a 12-context 1,644-row / 1,548-mapping workbook. Independent source-byte checks are deliberately pending because source files are not part of these three clean handoff files. Mapping PASS is declared consistency, not source authenticity or approval. Real Excel desktop/Copilot authoring, corporate inputs, separate browser execution (Edge launch blocked in test environment), hosted staging and production deployment are not certified by this pilot. Do not replace the prior CSV version unless David reviews and approves after the Copilot experiment.

