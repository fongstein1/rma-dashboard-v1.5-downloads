# RMA v1.5 data dictionary

93-column proposed data template; exact fields preserved. Required headers are validated; field requirements vary by record type. Several vocabularies require actuarial approval and are not completely enforced. Actual data remains in the approved environment.

| Field | Definition and current rule |
|---|---|
| `record_id` | Unique immutable record identifier; required. |
| `record_type` | BALANCE, MOVEMENT, COMMENTARY, CONTROL, EVENT or SOURCE. |
| `schema_version` | 1.5; required. |
| `fiscal_quarter` | Reporting quarter, YYYY-Q1 through YYYY-Q4. |
| `quarter_end_date` | Quarter end, YYYY-MM-DD. |
| `segment_id` | Stable reporting segment identifier. |
| `product_code` | Stable product code. |
| `product_name` | Source product label. |
| `statutory_company` | Legal reporting entity. |
| `jurisdiction` | Applicable reporting jurisdiction. |
| `regulatory_basis` | Source regulatory classification; do not aggregate without approved rules. |
| `reserve_measure` | Reserve measure, potentially non-additive across NPR, DR and SR. |
| `reserve_perspective` | Gross, net or affiliate perspective; do not combine by default. |
| `treaty_id` | Treaty identifier where relevant. |
| `opening_cents` | Signed integer cents if source supports normalization; blank is missing. |
| `closing_cents` | Signed integer cents if source supports normalization; blank is missing. |
| `driver_code` | Source-defined movement classification code. |
| `driver_name` | Original or approved movement classification name. |
| `driver_parent_code` | Optional parent code; hierarchy is not automatically additive. |
| `amount_cents` | Signed integer cents if justified, with original source value retained. |
| `is_additive` | true or false; source total/parent relationships require independent validation. |
| `aggregation_rule_id` | Approved rule identifier; prototype supports only SYNTHETIC_BRIDGE. |
| `source_reported_amount` | Original numeric value as reported, before conversion. |
| `source_reported_unit` | Original reported unit and scale, such as dollars or thousands. |
| `source_currency` | Three-letter currency for financial rows. |
| `reported_precision` | Reported precision where known. |
| `commentary_id` | Stable identifier for the commentary. |
| `commentary_type` | HISTORICAL_SOURCE / CURRENT_SOURCE / GENERATED_OBSERVATION / GENERATED_DRAFT / REVIEWED_COMMENTARY. |
| `commentary_text` | Commentary or draft text; do not overwrite original source text. |
| `related_record_ids` | Pipe-delimited movement IDs; multiple associations allowed. |
| `commentary_scope` | DRIVER, PRODUCT, ENTITY, RESERVE_BASIS, BASIS or QUARTER for matching. |
| `commentary_status` | Source/review workflow status; proposed vocabulary requires approval. |
| `current_cause_verified` | true or false where established; never infer cause from historical text. |
| `investigation_question` | Open actuarial question. |
| `investigation_owner` | Explicit investigation assignee, if known. |
| `reviewer_comment` | Review note; controlled source versioning remains to be designed. |
| `review_timestamp` | ISO timestamp when reviewed. |
| `source_id` | Identifier shared with corresponding SOURCE row. |
| `source_filename` | Original source filename. |
| `source_type` | PDF, XLSX or CONTROLLED_EXPORT. |
| `source_version` | Immutable source version identifier. |
| `source_hash` | SHA-256 hash when available; not validated by prototype. |
| `source_page` | Positive page number for PDF rows. |
| `source_table_id` | Source table identifier where available. |
| `source_row_id` | Source row identifier where available. |
| `source_worksheet` | Workbook worksheet name. |
| `source_cell` | Workbook cell reference. |
| `source_original_label` | Source label prior to mapping. |
| `extraction_method` | Extraction method, controlled vocabulary to be approved. |
| `mapping_status` | Source-to-target mapping status; controlled vocabulary to be approved. |
| `data_quality_status` | VERIFIED / PARTIAL / UNRESOLVED; only VERIFIED enters benchmark. |
| `comparability_status` | INCLUDE / EXCLUDE / PENDING; only INCLUDE enters benchmark. |
| `comparability_reason` | Reason for inclusion, exclusion or pending comparability. |
| `basis_change_flag` | true / false; true excludes the quarter from prototype benchmark. |
| `methodology_change_flag` | true / false; true excludes the quarter from prototype benchmark. |
| `population_change_flag` | true / false; true excludes the quarter from prototype benchmark. |
| `known_event_id` | Related event identifier. |
| `reconciliation_status` | PASS / FAIL / PENDING; source assertion is not dashboard approval. |
| `review_status` | IMPORTED / MAPPED / RECONCILED / INVESTIGATED / REVIEWED; not formal sign-off. |
| `last_updated` | ISO timestamp of record update. |
| `source_record_key` | Stable logical source record key for detecting collisions. |
| `source_line_role` | DETAIL / SUBTOTAL / TOTAL / ADJUSTMENT / CONTROL; additive subtotal, total or control rejected. |
| `source_value_status` | REPORTED for an available source amount; other states require approved vocabulary and review. |
| `source_precision_status` | EXACT / ROUNDED / UNAVAILABLE; only EXACT supports exact-cent bridge. |
| `source_reported_total_cents` | Normalized source-reported subtotal or total when justified. |
| `source_reported_total_role` | Role of the source-reported total; mapping policy not implemented. |
| `expected_movement_cents` | Source actuarial expectation, signed integer cents where justified. |
| `unexplained_stage` | Original or adjusted unexplained classification as approved. |
| `adjustment_stage` | Stage of source adjustment within reporting bridge. |
| `source_commentary_verbatim` | Exact original source wording, preserved without generating replacements. |
| `commentary_availability` | AVAILABLE / NOT_REPORTED / EXTRACTION_FAILED / LINK_UNRESOLVED. |
| `commentary_link_status` | CONFIRMED / PROVISIONAL / UNRESOLVED. |
| `commentary_evidence_type` | Category of supporting evidence; vocabulary awaits review. |
| `source_commentary_page` | Original commentary source page. |
| `source_commentary_table_id` | Original commentary table identifier. |
| `source_commentary_row_id` | Original commentary row identifier. |
| `source_commentary_excerpt_id` | Stable identifier for source excerpt where available. |
| `mapping_rule_version` | Version of reviewed mapping rule. |
| `mapping_decision_owner` | Explicit mapping decision owner. |
| `mapping_decision_date` | Date of mapping decision. |
| `aggregation_group_id` | Grouping identifier for reviewed aggregation rules. |
| `aggregation_role` | Role within reviewed aggregation group; no implicit summation. |
| `comparability_decision_owner` | Explicit owner of comparability decision. |
| `comparability_decision_date` | Date of comparability decision. |
| `comparability_rule_version` | Version of comparability rule. |
| `benchmark_eligible` | true / false; prototype requires true for benchmark inclusion. |
| `reconciliation_control_id` | Identifier of related control. |
| `control_independence_status` | INDEPENDENT / NOT_INDEPENDENT / UNKNOWN, subject to evidence; not inferred. |
| `exception_code` | Stable identifier for unresolved issue. |
| `exception_disposition` | Recorded resolution or unresolved status. |
| `exception_owner` | Owner responsible for resolving an exception. |
| `source_revision_of` | ID of the immutable predecessor; financial revisions must use same logical key/context/driver and record reviewer, date and reason. |
| `input_batch_id` | Identifier of the import batch. |

## Mapping register

The 49-column blank register is a separate proposed source-to-target ledger, including page/table/row and sheet/cell references, mapping version, aggregation role, reviewer and control links. It is not imported or enforced by the prototype.

## v1.5.1 controlled candidate notes (supersede earlier limitations)

- File layout and 93 canonical columns unchanged; schema_version remains `1.5`. Structural preflight validates exact reporting dimensions, source manifest identity and unique active balance, stable financial keys, source amount conversion, declared mapping data, and selected-quarter/revision consistency. Nonreported/rounded/missing data hold. A source hash can be verified against the supplied file bytes locally; it is not an authenticity assertion.
- Signed original amount and currency code are distinct: e.g. `123.45` `USD` → 12,345 cents; `12345` `USD_CENTS` → 12,345; `1.23456` `USD_THOUSANDS` → 123,456. Negative signs retained as reported; fractional cents or unsupported units rejected. Actual sign reversal requires an explicitly approved mapping adapter, not a fabricated original amount.
- Use `CONTROL` `CHECK_OPENING`, `CHECK_CLOSING`, `CHECK_<driver_code>`, `MOVEMENT_TOTAL` and `CHECK_EXPECTED_TOTAL` / `CHECK_EXPECTED_<driver_code>` when expected supplied; exact scope, separate source ID and `reconciliation_control_id`, original amount/unit, REPORTED/EXACT and declared independence. The existing synthetic example contains NEW, DEATH, BASIS, UNEXPLAINED_ADJ (additive once) and UNEXPLAINED_ORIG (non-additive); different real source rosters require a separately reviewed adapter. Source conditions do not establish actual independence.
- In the mapping register each financial target slot (`opening_cents`, `closing_cents`, `amount_cents`, `expected_movement_cents` when present) and available source commentary target requires an exact one-to-one declared mapping. Map source identity, row/cell/page, version, context, normalized unit/sign, hierarchy and control ID; declared `REVIEWED`/`APPROVED` and reviewer are provenance, not authenticated approval.
- A downloaded complete audit session carries canonical CSV, local hash, declared mappings and SHA, source manifest, benchmark decisions and prior source checks. Hash and record binding prevent an accidental cross-dataset restore; source-check history remains unverified until rechecked. Keep real session files in the approved environment.
