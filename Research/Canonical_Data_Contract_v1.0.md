# CANONICAL DATA CONTRACT v1.4
## Shopee Consumer Intelligence Research Pipeline

**Contract ID:** `CDC-SHOPEE-001`  
**Contract Version:** `1.4`  
**Status:** Normative — source of truth for cross-document data exchange  
**Applies to:** CekDulu intake / WA Brief; Product Discovery and Product Research modes; SidePanel Skills 01–04; Buyer-Need-Based Product Discovery; Field Reality & Buyer Needs Research; Google AI Mode Master Prompt 4.2; Alternative Product Discovery v2.3; NotebookLM Synthesis Prompt v1.6 / JSON Schema v1.2; CekDulu Web App, WordPress reference hub, backend, and database.

---

## 1. Tujuan dan prioritas

Dokumen ini menetapkan istilah, identitas, provenance, Evidence ID, struktur pertukaran, enum, dan aturan kompatibilitas lintas pipeline.

Urutan otoritas:
1. Dokumen ini mengatur kontrak lintas sistem.
2. Prompt/skill mengatur cara kerja masing-masing tahap dan tidak boleh mendefinisikan kontrak yang bertentangan.
3. Product Manifest dan raw data adalah data sumber, bukan spesifikasi kontrak.
4. Blueprint Web App menjelaskan implementasi dan harus mengikuti kontrak ini.

Jika ditemukan konflik, jangan menebak atau melakukan normalisasi diam-diam. Pertahankan nilai sumber, catat conflict, dan tandai kebutuhan human review.

## 2. Prinsip identitas

### 2.1 Identifier yang berbeda fungsi

| Field | Makna | Aturan |
|---|---|---|
| `request_id` | ID satu permintaan/intake CekDulu | Scope permintaan; tidak mengidentifikasi produk atau research run |
| `discovery_run_id` | Satu eksekusi Product Discovery | Scope untuk satu set kandidat; bukan research_run_id produk |
| `candidate_id` | ID kandidat dalam satu proses discovery | Stabil dalam satu discovery run; bukan Product ID atau canonical identity |
| `alternative_product_id` | ID artefak/entitas alternatif pada output APD bila disediakan | Terpisah dari product_id produk utama; tidak boleh dipakai silang |
| `product_id` | ID satu listing Shopee | Primary listing key; satu ID hanya untuk satu listing |
| `research_key` | Penghubung proses riset | Bukan identitas produk |
| `canonical_product_id` | ID produk kanonis lintas listing | Null sampai identitas produk/model benar-benar diverifikasi |
| `product_url` | URL listing | Pertahankan URL sumber dan jangan samakan listing berbeda |
| `variant_id` | ID varian jika sumber menyediakannya | Jangan dibuat dari tebakan nama varian |
| `research_run_id` | Satu pelaksanaan riset | Stabil dalam satu research run |

`UNKNOWN` berarti nilai atribut tidak diketahui. `NOT_VERIFIED` berarti status verifikasi belum ditetapkan atau belum berhasil dibuktikan. Keduanya tidak dapat saling menggantikan.

### 2.2 Identity matching enum

Gunakan:
- `EXACT_LISTING_MATCH`
- `EXACT_PRODUCT_MATCH`
- `PROBABLE_PRODUCT_MATCH`
- `VARIANT_MATCH`
- `PRODUCT_FAMILY_MATCH`
- `SIMILAR_PRODUCT`
- `MISMATCH`
- `UNKNOWN`

Sumber yang hanya cocok pada keluarga/kemiripan produk tidak boleh diperlakukan sebagai bukti produk target.

### 2.3 Canonical identity status

- `VERIFIED`
- `PARTIALLY_VERIFIED`
- `NOT_VERIFIED`
- `CONFLICTING`
- `NOT_APPLICABLE`

Hanya status `VERIFIED` yang mengizinkan pengisian `canonical_product_id`. Status lain wajib menggunakan null untuk ID kanonis.

### 2.4 Listing-to-Manifest identity status

Untuk membandingkan input listing/review dengan Product Manifest gunakan:
- `MATCH`
- `PARTIAL_MATCH`
- `CONFLICT`
- `NOT_VERIFIED`
- `NOT_APPLICABLE`

Status ini bukan status canonical identity. Dalam JSON NotebookLM gunakan nama field `listing_identity_status`; jangan memakai field generik `identity_status` untuk dua makna berbeda.

### 2.5 Provenance status

- `COMPLETE`
- `PARTIAL`
- `CONFLICT`
- `NOT_PROVIDED`
- `NOT_ASSESSABLE`

### 2.6 Evidence mapping status

- `AVAILABLE`
- `PARTIAL`
- `UNAVAILABLE`

`PARTIAL` berarti bukti dapat ditelusuri ke record tetapi satu atau lebih locator/content fields tidak lengkap.

## 3. Provenance dan ID namespace

### 3.1 Source ID

ID sumber mempertahankan namespace asal:
- `SRC-SP-###` — sumber/capture SidePanel.
- `SRC-AI-###` — sumber eksternal yang ditemukan melalui AI Mode.
- `SRC-MAN-###` — dokumen produsen/manual/datasheet jika dialokasikan oleh workflow.
- `SRC-MI-###` — input manual pengguna jika perlu diregistrasikan.

Jangan mengganti ID yang sudah ada. Jangan mengklaim bahwa namespace menentukan reliabilitas sumber.

### 3.2 Evidence ID

ID bukti juga mempertahankan namespace asal:
- `EV-SP-###` — bukti turunan dari record review SidePanel atau metadata listing.
- `EV-AI-###` — bukti spesifik dari sumber riset AI Mode.
- `EV-MAN-###` — bukti spesifik dari dokumen produsen.
- `EV-MI-###` — bukti dari input manual pengguna.

**Local evidence identifiers are not canonical Evidence IDs:** Field Reality menggunakan `FR-EV-###` sebagai Local Evidence Register di dalam dossier. ID ini hanya stabil dalam dossier tersebut dan tidak boleh diubah menjadi `EV-AI-*`, `EV-SP-*`, atau `EV-MI-*`. Jika Field Reality mengutip sumber yang juga diregistrasikan dalam AI Mode dossier utama, kedua artefak boleh menunjuk URL/sumber yang sama, tetapi jangan menganggap ID lokal sebagai canonical evidence reference. NotebookLM wajib mempertahankan asal dan scope ID.

Satu Source dapat memiliki banyak Evidence. Satu Evidence harus menunjuk tepat ke satu Source. Evidence bukan ringkasan bebas; ia harus memiliki locator yang dapat ditelusuri.

### 3.3 Deterministic SidePanel evidence mapping

Skill 04 wajib membuat `evidence_mapping` di Export Package Summary dan NotebookLM Raw Text tanpa menambah kolom CSV.

Untuk setiap review row yang memenuhi syarat, urutkan deterministik berdasarkan:
1. `collection_id` secara leksikografis;
2. `source_page` numerik jika tersedia (nilai tidak diketahui setelah nilai numerik);
3. `source_position` numerik jika tersedia (nilai tidak diketahui setelah nilai numerik);
4. `review_id` secara leksikografis sebagai tie-breaker.

Alokasikan `EV-SP-000001`, `EV-SP-000002`, dan seterusnya dalam satu export package. Simpan mapping persis; jangan mengalokasikan ulang ID saat package yang sama diekspor ulang. Bila package baru menggabungkan data lama, pertahankan ID lama dan lanjutkan nomor dari nomor tertinggi yang sudah tercatat. Jika ID lama tidak tersedia, buat mapping baru dan catat `mapping_version` serta bahwa ID tersebut baru dialokasikan.

Contoh:
```yaml
evidence_mapping_version: "1.0"
evidence_mapping:
  - evidence_id: "EV-SP-000001"
    source_id: "SRC-SP-001"
    evidence_origin: "SIDEPANEL_REVIEW"
    product_id: "P001"
    collection_id: "P001-R1"
    review_id: "P001-R1-P02-REV04"
    locator:
      source_page: 2
      source_position: 4
    evidence_status: "AVAILABLE"
```

Mapping wajib menyertakan semua record yang diekspor, termasuk record parsial, tetapi gunakan `evidence_status: "PARTIAL"` bila teks/locator tidak lengkap. Record yang tidak memiliki review_id stabil tidak boleh diberi Evidence ID; catat pada mapping exceptions. Evidence ID menunjuk ke record mentah, bukan menyatakan review tersebut benar atau autentik.

### 3.4 AI Mode evidence mapping

Master Prompt membuat source/evidence records dengan ID deterministik dalam satu research run:
- `SRC-AI-001...` per sumber unik.
- `EV-AI-001...` per klaim/bukti atomik yang memiliki locator.
ID yang sudah ditetapkan tidak boleh berubah pada revisi dossier yang sama. Satu bukti harus mencatat source_id, locator, exact/short excerpt atau paraphrase terlabel, product/variant match, verification status, dan limitations.

### 3.5 Synthesis-generated IDs

NotebookLM boleh membuat ID hanya untuk entitas sintesis baru, bukan untuk mengganti Source ID/Evidence ID input:
- `FND-<research_run_id>-001`
- `SOL-<research_run_id>-001`
- `CNF-<research_run_id>-001`
- `QST-<research_run_id>-001`

Jika `research_run_id` tidak tersedia, gunakan `UNASSIGNED` dalam ID dan set publication status ke `NEEDS_HUMAN_REVIEW`. ID sintesis harus stabil pada revisi output untuk input dan urutan yang sama. Jangan mengarang Source ID/Evidence ID untuk menutup referensi yang hilang.

## 4. Kontrak CSV review

Header CSV Skill 02–04 tetap persis seperti berikut dan tidak boleh diubah tanpa versi kontrak baru dan migrasi:
```csv
review_id,collection_id,product_id,product_name,product_url,rating_filter,sort_order,source_page,source_position,rating,variant,review_date,usage_duration,original_text,sentiment,tags,review_type,has_image,has_video,purchase_badge,seller_response,extraction_status,duplicate_status
```

Evidence mapping disimpan sebagai metadata terpisah. `original_text` harus dipertahankan verbatim. CSV adalah data review mentah/terstruktur, bukan hasil sintesis atau penilaian kualitas produk.

## 5. Canonical enum registry

### 5.1 General value and access status
- Unknown scalar: `UNKNOWN` atau null sesuai tipe/schema; jangan gunakan placeholder bebas.
- Access status: `FULL_ACCESS`, `PARTIAL_ACCESS`, `SEARCH_SNIPPET_ONLY`, `NOT_ACCESSIBLE`, `NOT_SEARCHED`, `NO_RELEVANT_FINDINGS`.

### 5.2 Source type
- `SIDE_PANEL_MANIFEST`
- `SIDE_PANEL_REVIEW`
- `SIDE_PANEL_AUDIT`
- `AI_MODE_RESEARCH`
- `MANUFACTURER_DOCUMENT`
- `SELLER_LISTING`
- `INDEPENDENT_REVIEW`
- `COMMUNITY_REPORT`
- `REGULATORY_SOURCE`
- `MANUAL_INPUT`
- `FIELD_REALITY_RESEARCH`
- `BUYER_NEED_DISCOVERY`
- `ALTERNATIVE_PRODUCT_DISCOVERY`
- `OTHER`

### 5.3 Verification status
- `MANUFACTURER_CONFIRMED`
- `INDEPENDENTLY_TESTED`
- `MULTI_SOURCE_CORROBORATED`
- `USER_REPORTED`
- `SELLER_CLAIM`
- `MANUFACTURER_CLAIM`
- `HYPOTHESIS`
- `CONFLICTING`
- `UNVERIFIED`
- `NOT_AVAILABLE`

### 5.4 Confidence and evidence quality
Confidence: `HIGH`, `MEDIUM`, `LOW`, `UNVERIFIED`. Confidence is qualitative, not a probability.
Source reliability: `HIGH`, `MEDIUM`, `LOW`, `UNKNOWN`.
Evidence relevance: `HIGH`, `MEDIUM`, `LOW`, `NOT_RELEVANT`.

### 5.5 Dataset audit status
- `PASS`
- `PASS_WITH_WARNINGS`
- `NEEDS_REVIEW`
- `FAIL`
- `AUDIT_NOT_PROVIDED`

`AUDIT_NOT_PROVIDED` is a downstream missing-input state, not a successful audit result.

### 5.6 Audit finding severity
- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`

### 5.7 Export readiness
- `READY_FOR_EXPORT`
- `READY_WITH_WARNINGS`
- `NOT_READY`
- `PARTIAL_EXPORT`

Skill 03 handoff remains limited to `READY_FOR_EXPORT`, `READY_WITH_WARNINGS`, `NOT_READY`. Skill 04 may assign `PARTIAL_EXPORT` when only a clearly bounded subset can be exported. Do not relabel a Skill 03 handoff value as export readiness without this explicit mapping.

### 5.8 Coverage status
- `TARGET_REACHED`
- `IN_PROGRESS`
- `NOT_SPECIFIED`
- `PRIOR_DATA_NOT_AVAILABLE`
- `POTENTIAL_COVERAGE_GAP`
- `NOT_ASSESSABLE`

Coverage of a sample is not proof of a complete review census.

### 5.9 Extraction and duplicate status
Extraction: `EXTRACTED`, `PARTIAL`, `UNREADABLE`.
Duplicate: `UNASSESSED`, `UNIQUE`, `POSSIBLE_DUPLICATE`, `EXACT_DUPLICATE`.

### 5.10 Solution dimensions

Do not combine solution authority, action type, verification, and safety into one enum.

**solution_type**
- `MAINTENANCE`
- `REPAIR`
- `TROUBLESHOOTING`
- `WORKAROUND`
- `PREVENTION`

**implementation_method**
- `DIY`
- `PROFESSIONAL`
- `USER_ACTION`
- `NOT_APPLICABLE`

`DIY_FIX` pada prompt lama bukan lagi nilai solution_type. Petakan menjadi solution_type sesuai tindakan aktual, lalu set implementation_method=`DIY`. `BASIC_TROUBLESHOOTING` dipetakan ke solution_type=`TROUBLESHOOTING`; `TEMPORARY_WORKAROUND` ke `WORKAROUND`; `MAINTENANCE_PROCEDURE` ke `MAINTENANCE`; `REPAIR_PROCEDURE` ke `REPAIR`.

**solution_source**
- `MANUFACTURER`
- `USER`
- `COMMUNITY`
- `PROFESSIONAL`
- `INDEPENDENT_TEST`
- `UNKNOWN`

**solution_verification_status** uses the Verification Status enum in §5.3.

**safety_status**
- `REVIEWED_SAFE`
- `NEEDS_REVIEW`
- `UNSAFE`
- `NOT_ASSESSED`

A user workaround is never labeled as official manufacturer guidance unless the manufacturer independently confirms it.

### 5.11 Recommendation
- `SUITABLE`
- `SUITABLE_WITH_CONDITIONS`
- `NOT_RECOMMENDED_FOR_STATED_NEED`
- `INSUFFICIENT_EVIDENCE`
- `NEEDS_HUMAN_REVIEW`

### 5.12 Publication status
- `DRAFT`
- `VALIDATION_FAILED`
- `NEEDS_HUMAN_REVIEW`
- `APPROVED`
- `PUBLISHED`
- `ARCHIVED`
- `BLOCKED_IDENTITY`

NotebookLM may emit only `DRAFT`, `VALIDATION_FAILED`, `NEEDS_HUMAN_REVIEW`, or `BLOCKED_IDENTITY`. Only the authorized Web App editorial workflow may set `APPROVED`, `PUBLISHED`, or `ARCHIVED`.

### 5.13 Conflict status
- `OPEN`
- `RESOLVED`
- `NEEDS_HUMAN_REVIEW`

## 6. AI Mode 4.2 → NotebookLM mapping

Master Prompt 4.2 may produce a Markdown research dossier. NotebookLM must treat it as a research source and normalize it into the canonical synthesis JSON. The Markdown dossier is not itself the canonical JSON schema.

| Master Prompt 4.2 concept/section | Canonical NotebookLM destination | Mapping rule |
|---|---|---|
| research_id / research_date / method | research_metadata.research_run_id / researched_at / research_method | Preserve exact values; missing values null |
| Product identity and listing reconciliation | product_identity + listing_snapshot | Keep listing identity separate from canonical identity |
| Manufacturer and seller claims | evidence + findings | Preserve claim attribution and verification status |
| Technical profile | findings.product_utility / strengths / risks_and_limitations | Split atomic statements; cite evidence |
| Reality checks / independent tests | findings + evidence | Preserve test conditions and limitations |
| User experiences | findings + evidence | Mark USER_REPORTED; do not infer population prevalence |
| Failure modes | findings.risks_and_limitations + root_cause_assessments | Root cause remains hypothesis unless proven |
| Problem-solution intelligence | root_cause_assessments + solutions | Use multidimensional solution fields |
| Workstream G — Product Value & Problem Solving Intelligence | `product_value_problem_solving_intelligence` | Preserve `CAP-AI`, `NEED-AI`, `UP-AI`, `PRB-AI`, `MAP-AI`, `VAL-AI`; distinguish user problems from product defects |
| `CAP-AI` / `NEED-AI` / `UP-AI` | `.capabilities` / `.needs` / `.problems` | Preserve typed records, evidence, statement class, confidence and scope |
| `PRB-AI` | `.product_limitations` | Do not infer a product defect merely from an unmet user need |
| `MAP-AI` | `.mappings` | Preserve linked IDs, mapping status, rationale and evidence |
| `VAL-AI` | `.practical_value_assessments` / `.value_gaps` | Separate claims, observed outcomes, interpretation and unknown |
| Buyer verdict | `.buyer_verdict` and `findings.buyer_fit` | Conditional fit with evidence and limitations |
| Alternatives / competitors | findings.buyer_fit and open_questions, plus product references if schema supports | Never merge alternative identity into target product |
| Evidence ledger | sources + evidence | One source record per source; one evidence record per atomic claim/locator |
| Recommendation | recommendation | Use canonical recommendation enum; retain rationale/evidence |
| Research limitations / unanswered questions | open_questions + conflicts | Do not discard unresolved items |

Field mapping for source records:
- Master Prompt `source_name` → canonical `title`
- `original_url` → `url`
- `publication_date` → `published_at`
- access label → `source_status` using §5.1
- product/variant match → `product_id_scope` and `variant_scope` plus identity_match
- source_type → canonical Source Type; map `MANUFACTURER_DOCUMENTATION` to `MANUFACTURER_DOCUMENT`.

Field mapping for evidence:
- `evidence_id`, `source_id` preserved exactly.
- `finding_statement` / `claim` → evidence statement or linked finding statement, not source title.
- `supporting_evidence` → finding.evidence_ids.
- `contradicting_evidence` → finding.counter_evidence_ids.
- Locator, excerpt, context, verification, confidence, limitations must be preserved.

If the AI Mode dossier contains no explicit source/evidence IDs, NotebookLM must not fabricate them. Set the affected record references empty/null, add an open question, and set `publication_status: NEEDS_HUMAN_REVIEW` when material findings cannot be traced.

### 6.1 Product Value & Problem Solving Intelligence — canonical mapping

Workstream G Master Prompt 4.2 adalah output riset AI Mode, bukan tanggung jawab SidePanel. NotebookLM JSON Schema v1.2 wajib mempertahankan record typed dalam object khusus. ID `CAP-AI` (capability), `NEED-AI` (user need), `UP-AI` (user problem), `PRB-AI` (product limitation/defect), `MAP-AI` (mapping), dan `VAL-AI` (value/outcome) harus dipertahankan bersama Source/Evidence ID, statement class, verification status, confidence, scope, dan limitations.

Mapping status: `DIRECTLY_SUPPORTED`, `PARTIALLY_SUPPORTED`, `CLAIM_ONLY`, `INFERRED`, `CONTRADICTED`, `UNKNOWN`. Statement class: `VERIFIED_FACT`, `MANUFACTURER_CLAIM`, `SELLER_CLAIM`, `USER_REPORTED_EXPERIENCE`, `INDEPENDENT_TEST_RESULT`, `TECHNICAL_INTERPRETATION`, `HYPOTHESIS`, `UNKNOWN`. Tanpa bukti/locator yang dapat ditelusuri, jangan menyajikan record sebagai fakta; tambahkan open question.

## 7. NotebookLM canonical JSON contract

NotebookLM Synthesis Prompt v1.6 currently defines JSON Schema v1.2. Its top-level required keys are:
`schema_version`, `synthesis_prompt_version`, `research_metadata`, `product_identity`, `listing_snapshot`, `dataset_audit`, `sources`, `evidence`, `findings`, `product_value_problem_solving_intelligence`, `solutions`, `recommendation`, `conflicts`, `open_questions`, `affiliate`.

Rules:
- `schema_version` remains `1.2`; `synthesis_prompt_version` is `1.4`. Canonical Data Contract version is `1.3`. Contract versioning and NotebookLM JSON schema versioning are independent.
- Contract v1.4 does not silently add new top-level JSON keys to the existing NotebookLM schema v1.2. New discovery and Field Reality data must be carried as typed sidecar artifacts and registered in `research_metadata.input_inventory` until a separately versioned NotebookLM schema migration is implemented.
- Source and evidence references must resolve, preserve upstream identifiers, and retain product scope.
- Every finding and solution must cite at least one valid evidence item unless explicitly marked as an unresolved question or insufficient evidence.
- Synthesis-generated IDs follow §3.5.
- Null is used for unknown scalar values; empty arrays for known-empty collections; do not use empty string as a substitute for null.
- Preserve original records and sidecar artifacts separately; synthesis never overwrites raw input.

## 8. Migration and compatibility

### 8.1 v1.3 APD v2.3 alignment

This Contract v1.4 revision aligns the normative contract with APD v2.3 and NotebookLM Prompt v1.6. It refreshes workflow routing and downstream version references and formalizes allocator ownership, candidate lifecycle, the three separate identity dimensions, canonical evidence namespaces versus legacy APD-local references, and NotebookLM sidecar/version metadata. It does not change the review CSV header, NotebookLM JSON Schema v1.2, or the stable input inventory artifact type.

1. Keep the canonical review CSV header unchanged.
2. Add Evidence ID mapping only in export metadata.
3. Existing packages without `evidence_mapping` are `PARTIAL_EXPORT` or require mapping regeneration from stable review IDs and source metadata; do not claim full evidence traceability.
4. Preserve existing IDs and append newly allocated IDs; never renumber previously exported evidence.
5. A change to key names, required fields, or enum meaning requires a new contract/schema version and migration notes.
6. A prompt wording change that does not change JSON shape increments prompt version, not schema version.
7. Validate identity, source/evidence referential integrity, enum membership, and safety before import.
8. Dataset audit, export readiness, product quality, and publication status are separate state dimensions.

## 9. Release checklist

- [ ] All downstream documents reference this contract.
- [ ] Master Prompt emits stable AI source/evidence identifiers and uses compatible source types.
- [ ] NotebookLM maps the Master Prompt dossier using §6 and does not invent upstream IDs.
- [ ] Skill 04 emits deterministic SidePanel evidence mapping without modifying CSV.
- [ ] Skill 03 and Skill 04 distinguish handoff status from export readiness.
- [ ] Solution fields use the multidimensional taxonomy in §5.10.
- [ ] Blueprint validator checks enum membership and referential integrity.
- [ ] Existing raw data and previously allocated IDs remain unchanged.


---

# 10. CekDulu request and buyer brief contract

## 10.1 Request-level identity

A CekDulu intake is a request, not a product. Keep these entities separate:

| Entity / field | Scope | Rule |
|---|---|---|
| `request_id` | One form/WA request | Preserve exactly across WhatsApp, manual research, NotebookLM, and buyer report |
| `request_mode` | Intake intent | `PRODUCT_DISCOVERY` or `PRODUCT_RESEARCH`; do not infer from URL alone if explicit mode exists |
| `buyer_brief` | User-stated context | Intent, budget, priority, concerns, permission and additional information |
| `candidate_id` | One candidate in one discovery run | Unique within the run; candidate is not yet a verified listing/product |
| `product_id` | One Shopee listing | Created/used only when a concrete listing is identified |
| `canonical_product_id` | Verified product identity across listings | Null unless independently verified under §2.3 |
| `research_run_id` | One research execution for a product target | Not a request ID and not a candidate ID |

A single request may produce zero, one, or multiple candidates. A request may lead to one or more separate product research runs only after the operator selects and resolves a target. Never assign one product_id to an entire discovery request.

## 10.2 Request mode enum and workflow boundary

Canonical request modes:
- `PRODUCT_DISCOVERY` — user describes a need/category/problem; a product URL is not required. The product/category text is a discovery brief, not product identity.
- `PRODUCT_RESEARCH` — user supplies a product URL/listing to investigate. Preserve the URL exactly and reconcile it against the Product Manifest.

The current CekDulu form may expose human-readable labels such as “Product Discovery” and “Product Research”. Normalize them to the canonical values above only in structured exchange; do not change the UI labels merely to satisfy this contract.

## 10.3 Buyer brief field mapping

| Intake field | Canonical meaning | Downstream handling |
|---|---|---|
| Request ID | `request_id` | Preserve exactly |
| Mode | `request_mode` | Required when explicitly collected |
| Product/category sought | Discovery query/category | Discovery context only; not product_url |
| Product URL | Target listing URL | Product Research only; reconcile with Manifest |
| Purchase Goal | Buyer-stated desired outcome | Buyer fit / recommendation context, not product evidence |
| Problem to Solve / Avoid | Buyer-stated problem | Need context, not proof of product defect |
| Budget | Buyer-stated budget | Do not infer from listing price |
| Main Priority | Buyer-stated priority | Not automatically a technical specification |
| Main Concerns | Questions / risk areas | Not established findings |
| Willing to consider alternatives | Alternative permission | `YES`, `NO`, or `UNKNOWN`; permission unknown is not consent |
| Additional Information | Buyer context | Preserve explicit statements separately from analyst interpretation |

The WA Brief is a `MANUAL_INPUT` artifact. It is not evidence of product performance, reliability, safety, defect, specification, or market prevalence. If a source/evidence record is required for traceability, register the artifact without fabricating evidence IDs for buyer statements.

## 10.4 Intake completeness states

Use the existing general access/provenance values where appropriate and record missing intake fields explicitly:
- `PROVIDED`
- `NOT_PROVIDED`
- `UNKNOWN`
- `NOT_ASSESSABLE`
- `CONFLICT`

Do not create synthetic buyer preferences to fill missing form fields. A default UI value must be tagged as an application default, not as a buyer-stated preference.

---

# 11. Product Discovery Candidate Contract

This section applies to Buyer-Need-Based Product Discovery and any other discovery stage that produces candidate products from a need before the buyer/operator selects a target.

## 11.1 Candidate lifecycle

`REQUEST_RECEIVED` → `DISCOVERY_IN_PROGRESS` → `CANDIDATES_RETURNED` → `CANDIDATE_SELECTED` or `NO_SUITABLE_CANDIDATE` → `LISTING_VERIFICATION` → `PRODUCT_RESEARCH_READY`.

Not every request reaches every state. Use explicit stage status:
- `NOT_RUN`
- `PENDING`
- `PARTIAL`
- `COMPLETED`
- `NOT_APPLICABLE`

Candidate discovery output is not proof of listing availability, exact identity, local stock, suitability, or product quality.

## 11.2 Candidate record minimum

A discovery candidate should preserve, when available:

```yaml
request_id: "..."
discovery_run_id: "..."
candidate_id: "..."
candidate_name: "..."
brand: null
model: null
variant: null
category_or_function: "..."
candidate_rationale: "..."
official_product_url: null
shopee_product_url: null
listing_identity_status: "NOT_VERIFIED"
candidate_status: "DISCOVERY_LEAD"
source_ids: []
evidence_ids: []
confidence: "UNVERIFIED"
limitations: []
selection_status: "NOT_SELECTED"
```

This is a logical exchange contract, not a mandate that every skill emit identical YAML. Map only fields actually present in a source artifact. Never invent URLs, brand/model/variant, source IDs, or evidence IDs.

## 11.3 Candidate and listing identity

- `candidate_id` identifies a discovery result, not a listing.
- `product_id` may be assigned only after a concrete marketplace listing is identified under the Product Manifest / SidePanel identity rules.
- `canonical_product_id` remains null until independently verified.
- `official_product_url` and `shopee_product_url` are distinct URL roles; do not substitute one for the other.
- Use the listing identity enum in §2.4 when comparing a candidate with a specific listing.
- A discovery lead or candidate with `NOT_VERIFIED` is not a qualified product recommendation or a verified alternative.

## 11.4 Discovery output and selection

- Respect the candidate count and ranking actually produced by the discovery skill; do not force a fixed number.
- Preserve evidence, confidence, limitations, and buyer-need fit for each candidate separately.
- A selected candidate must pass listing/identity resolution before it enters the Product Research pipeline.
- Record the operator/buyer selection as a selection event; do not rewrite the discovery ranking to make the selected candidate appear to have ranked first.
- If no candidate is supported, return no candidate or an explicit insufficient-evidence result rather than fabricating options.

---

# 12. Field Reality & Buyer Needs Research Contract

Applies to `Field_Reality_Buyer_Needs_Research_v1.2.md`.

## 12.1 Role and scope

Field Reality uses a Product Manifest as a research lens to investigate real-world problems, user needs, workarounds, unmet needs, segments, and criteria for subsequent product research. The Product Manifest is not evidence that the category is needed or that the target product is a solution.

The dossier is a separate research artifact. It must not be merged into the SidePanel Product Manifest or raw review CSV.

## 12.2 Dossier identity and linkage

Preserve:
- `product_id`, `research_key`, `product_url`, `manifest_version` and Manifest snapshot date exactly as supplied;
- Field Reality skill version, research date, market/geographic scope, language, and research scope;
- a reference to the Manifest artifact and the resulting dossier;
- local Problem IDs, Need IDs, and `FR-EV-###` identifiers as dossier-local identifiers.

Problem IDs, Need IDs, persona IDs, and Local Evidence IDs are not canonical Product IDs, Source IDs, or Evidence IDs. Do not reuse them in other namespaces.

## 12.3 Local Evidence Register

Field Reality's `FR-EV-###` is a dossier-local pointer. Each entry should retain source title/name, source type, URL, author/organization if known, publication/access dates, access status, geographic/population context, methodology, statement class, direction, evidence strength, source independence, and limitations as provided.

If a Field Reality source is also used in the main AI Mode dossier:
- register it independently in the main dossier's canonical `sources` and `evidence` only if that workflow actually performs the registration;
- preserve both references and their relationship in notes;
- do not silently equate `FR-EV-001` with `EV-AI-001`;
- do not claim the same source was independently corroborated merely because it appears in two artifacts.

## 12.4 Problem, need, unmet-need and prevalence semantics

Keep distinct:
- observed/reported real-life problem;
- user-stated need;
- analyst interpretation or hypothesis;
- product limitation/defect;
- unmet need;
- problem-to-solution criteria.

Field Reality evidence about a category-level problem is not evidence that the target product fails or succeeds. Prevalence statuses are:
- `REPRESENTATIVE_EVIDENCE_AVAILABLE`
- `QUANTITATIVE_BUT_NON_REPRESENTATIVE`
- `REPEATED_COMMUNITY_REPORTS_ONLY`
- `ISOLATED_REPORTS_ONLY`
- `PREVALENCE_UNKNOWN`

Do not convert source counts, search results, community posts, or anecdotal reports into population prevalence without a defensible sampling method.

## 12.5 Synthetic persona and CekDulu MultiMode payload

Personas generated by Field Reality are synthetic research scenarios, not real respondents, customers, interviews, or testimonials.

Persona status:
- `EVIDENCE_SUPPORTED_SYNTHETIC`
- `HYPOTHETICAL_EXPLORATORY`

Preserve persona-local ID, label, synthetic notice, evidence basis, context, trigger, problem, desired outcome, workaround, unmet need, solution criteria, concerns, unknowns, confidence, and limitations.

Form payload mapping:
- Product Discovery uses category/function in the product text field and no listing URL.
- Product Research uses the exact Product Manifest URL.
- Buyer budget, concerns, priority, and alternative permission must not be invented.
- Application defaults must be marked `APP_DEFAULT_NOT_EVIDENCE` or the relevant fallback provenance.
- Every simulated payload must carry a synthetic-scenario notice. It must never be represented or sent as a real customer request.

The payload must use the existing CekDulu form fields and choices. This contract does not authorize adding new user-facing form inputs.

## 12.6 Market Demand & Purchase Potential Meta Score

The assessment scope is the category/function and segment/context researched, not the quality or likely sales of one SKU.

Components:
- `user_demand.score`: 1–10 or `INSUFFICIENT_EVIDENCE`.
- `willingness_to_buy.score`: 1–10 or `INSUFFICIENT_EVIDENCE`.
- `meta_score.value`: numeric only if both component scores are defensible.
- `research_decision`: `LANJUT`, `TIDAK_LANJUT`, `PERLU_REVIEW`, or `BELUM_CUKUP_BUKTI`.
- `publication_status`: separate from research decision.

Required assessment context:
- category/function, target segment/context, geography, assessment period;
- supporting and counter-signals;
- local evidence IDs, rationale, confidence and limitations for each component;
- WTB purchase accessibility: `ACCESSIBLE`, `CONSTRAINED`, or `UNKNOWN`;
- decision rationale and next action.

Canonical scoring constraints:
1. User Demand measures strength of need signals, not listing popularity.
2. Willingness to Buy measures evidence of paid behavior, commercial action, or explicit purchase intent; need or interest alone is insufficient.
3. Listing price, sold count, ratings, reviews, seller claims, search volume, views, likes, and engagement are not sufficient as standalone evidence for either score.
4. A category-level purchase is not proof that the buyer will purchase the target SKU.
5. Confidence is separate from score.
6. Do not convert `INSUFFICIENT_EVIDENCE` into 0, 5, an average, or a default.
7. Compute only when both numeric component scores exist:
   `META_SCORE = (USER_DEMAND_SCORE * 0.55) + (WILLINGNESS_TO_BUY_SCORE * 0.45)`.
8. Round the result to one decimal. The weights and thresholds are initial operational heuristics, not validated statistical models.

Decision thresholds from Field Reality v1.2:
- `LANJUT`: Meta Score ≥ 6.5, User Demand ≥ 6, WTB ≥ 5, both scores evidence-supported, and no unresolved material counter-evidence.
- `TIDAK_LANJUT`: Meta Score < 4.5 and adequate research supports weak demand and WTB within the stated scope.
- `PERLU_REVIEW`: middle-range scores, contradictory component signals, material counter-evidence, or a segment requiring human review.
- `BELUM_CUKUP_BUKTI`: one or both components cannot responsibly be scored or research coverage is inadequate.

A high Meta Score or `LANJUT` does not mean the target product is suitable, recommended to buy, or approved for publication. Product Reality Check and human editorial review remain mandatory.

## 12.7 Field Reality dossier status

Keep the dossier handoff status separate from Meta Score decision:
- `READY_FOR_PRODUCT_RESEARCH`
- `READY_WITH_EVIDENCE_LIMITATIONS`
- `INSUFFICIENT_FIELD_EVIDENCE`
- `INSUFFICIENT_PRODUCT_CONTEXT`
- `CLARIFICATION_REQUIRED`

These values describe readiness for downstream product research, not market demand, product recommendation, or publication approval.

---

# 13. Alternative Product Discovery v2.3 Contract

## 13.1 Gate and authorization

Alternative Product Discovery (APD) is a conditional stage after the main-product research decision gate. It is not the same as Buyer-Need-Based Product Discovery.

Allowed gate outcomes:
- `RUN_ALTERNATIVE_PRODUCT_DISCOVERY`
- `NO_DISCOVERY_NEEDED`
- `NOT_AUTHORIZED_BY_BUYER`
- `PERMISSION_UNKNOWN`
- `INSUFFICIENT_MAIN_RESEARCH`

Run APD only when the gate explicitly authorizes it. Buyer permission `UNKNOWN` is not permission. APD must not be used to conceal an incomplete or insufficient main-product dossier.

### 13.1.1 Product Discovery selected-main-product adapter

For a real-buyer `PRODUCT_DISCOVERY` request, the original WA Brief remains immutable and keeps `product_url: null`. APD may be considered only after:
- a BNBPD Discovery Dossier exists;
- one candidate has an explicit selection event (`candidate_id`, `selection_status: SELECTED`);
- a separate selected-main-product reference links that candidate to the selected listing;
- the Product Manifest and Master Prompt 4.2 dossier identify the same listing and variant;
- the original WA Brief's `willing_to_consider_alternatives` is explicitly `YES`.

The selection reference is a product-target pointer, not a buyer brief and not product-quality evidence. Do not overwrite or enrich the original Product Discovery WA Brief with a URL. If the selection reference is absent or conflicts with the Manifest/dossier, stop with an identity conflict before APD search.

For Field Reality synthetic Product Discovery personas, BNBPD is the required route. That persona is not directly APD-compatible. A later simulation requires a separate validated Product Research-mode synthetic context plus `SIMULATION_DISCOVERY_AUTHORIZATION: YES`.

## 13.2 Alternative identity separation

- Keep each alternative candidate's `candidate_id`, `alternative_product_id` (if provided), product/listing URL, brand, model, variant, source IDs, evidence IDs, verification, confidence, buyer fit, and limitations separate from the main product.
- Do not place an alternative's identifiers in `product_identity.product_id`, `research_key`, or `canonical_product_id` for the main product.
- Do not merge evidence across candidates or with the main product merely because category, brand, or model names appear similar.
- A discovery lead is not a qualified alternative. Only candidates actually verified/evaluated by APD may be called evaluated alternatives.
- Do not infer superiority from price, rating, sold count, review count, or source count alone.
- Preserve the output's actual candidate count; do not invent a best alternative where evidence is insufficient.

## 13.3 Identifier allocation and candidate lifecycle

APD v2.3 follows the identifier registry in §2.1. The identifier lifecycle is explicit:

- `discovery_run_id` identifies one APD execution and must be supplied by the calling application/orchestrator or an approved ID allocator. The model must not invent an operationally persistent run ID.
- `candidate_id` identifies a candidate within that discovery run and must be allocated by the orchestrator/approved allocator. It must remain stable across revisions of the same run.
- `alternative_product_id` may be populated only when supplied by the system's canonical allocator. If unavailable, keep it null; do not derive it from a name, URL, or candidate_id.
- `product_id` may be assigned only after a concrete Shopee listing is resolved through the Product Manifest workflow. A discovery lead without a resolved listing has no product_id.
- `canonical_product_id` remains null unless §2.3 status is `VERIFIED`. APD must not infer canonical identity from similarity or a product-family match.
- Never reuse the main product's `product_id`, `canonical_product_id`, `research_key`, or research evidence IDs for an alternative candidate.

If the allocator is unavailable, APD may use temporary candidate labels only within its own report for readability. Such labels are not canonical identifiers and must not be exported as canonical IDs.

## 13.4 Three distinct identity dimensions

For every candidate, keep these fields separate and use the enums defined by this contract:

1. `identity_match_status` — §2.2; describes how the candidate or evidence matches the referenced product/listing.
2. `canonical_identity_status` — §2.3; describes whether the candidate's canonical product identity is verified.
3. `listing_identity_status` — §2.4; describes whether the concrete listing matches its Product Manifest.

Do not collapse these into a generic `identity_status`. A missing URL is represented as a URL availability/result value (for example `NOT_FOUND`) and must not be inserted into the `listing_identity_status` enum. If a source cannot establish a dimension, use its defined unknown/unverified value rather than infer a match.

## 13.5 APD source and evidence provenance

- Newly registered AI Mode discovery sources use `SRC-AI-###`; atomic evidence records use `EV-AI-###`, following §3.1 and §3.2.
- Manufacturer documentation uses `SRC-MAN-###` and `EV-MAN-###` when the relevant allocator/workflow registers those records.
- Preserve upstream canonical IDs exactly. Do not fabricate IDs or re-number IDs when revising the same discovery run.
- Legacy `APD-SRC-###` and `APD-EV-###` identifiers are APD-local legacy references only. They are not canonical Source IDs or Evidence IDs and must not be silently relabeled. Retain their original values and record an explicit mapping/exception if a downstream adapter later registers the underlying source/evidence canonically.
- Set `evidence_mapping_status` to `AVAILABLE`, `PARTIAL`, or `UNAVAILABLE` according to §2.6. Candidate evidence must resolve to the candidate it supports; do not share evidence across candidates merely because the products are similar.
- A source record and an evidence record have different roles: one source may support multiple atomic evidence records, and each evidence record must resolve to one source and a candidate scope.

## 13.6 APD v2.3 output and NotebookLM handoff

Register the supplied APD artifact in `research_metadata.input_inventory` using the existing artifact type `ALTERNATIVE_PRODUCT_DISCOVERY_V2`. Record the actual APD module version (`2.2`) in the artifact's version/metadata field or sidecar metadata supported by the adapter; do not create a new top-level JSON key or rename the stable artifact_type solely to encode a minor module version.

Keep the complete APD v2.3 output as a separate sidecar artifact. The NotebookLM adapter may map candidate-scoped source/evidence and comparison details only where the current schema can preserve their identity and scope. If it cannot, retain the details in the sidecar and reference that artifact in input_inventory. APD evidence must never be merged into the main-product evidence scope. APD does not change NotebookLM JSON Schema v1.2 or its required top-level keys.

## 13.7 Main and alternative buyer-fit comparison

Alternatives may be evaluated against the same buyer brief, but product quality evidence must be candidate-specific. Clearly distinguish:
- fit to the buyer's stated need;
- verified product/listing facts;
- manufacturer/seller claims;
- user-reported experience;
- independent test evidence;
- unknown requirements and trade-offs.

A comparative decision table is a presentation layer, not permission to collapse separate candidate identities or evidence records.

---

# 14. NotebookLM adapter and sidecar compatibility

## 14.1 Existing schema v1.2 remains unchanged

The current NotebookLM prompt declares `synthesis_prompt_version: 1.6` and `schema_version: 1.2`. Its existing required top-level keys remain:

`schema_version`, `synthesis_prompt_version`, `research_metadata`, `product_identity`, `listing_snapshot`, `dataset_audit`, `sources`, `evidence`, `findings`, `product_value_problem_solving_intelligence`, `solutions`, `recommendation`, `conflicts`, `open_questions`, `affiliate`.

Contract v1.4 does not authorize silently adding keys to this schema. A future addition of top-level keys, required fields, or changed enum semantics requires a separate NotebookLM schema version and corresponding prompt/validator update.

## 14.2 Input inventory artifact types

Use `research_metadata.input_inventory` to register the artifacts actually supplied. Extend the artifact_type vocabulary with the following values while preserving existing values:

- `CEKDULU_WA_BRIEF`
- `SIDEPANEL_PRODUCT_MANIFEST`
- `SIDEPANEL_REVIEW_EXPORT`
- `SIDEPANEL_AUDIT`
- `MASTER_PROMPT_4_1_DOSSIER`
- `BUYER_NEED_BASED_PRODUCT_DISCOVERY`
- `FIELD_REALITY_BUYER_NEEDS_DOSSIER`
- `FIELD_REALITY_SYNTHETIC_PERSONA_PAYLOADS`
- `FIELD_REALITY_MARKET_DEMAND_ASSESSMENT`
- `ALTERNATIVE_PRODUCT_DISCOVERY_V2`
- `OTHER`

Recommended inventory fields:
`artifact_type`, `artifact_status`, `stage_status`, `source_namespace`, `artifact_reference`, `request_id`, `product_scope`, `notes`.

Use:
- artifact status: `PROVIDED`, `NOT_PROVIDED`;
- stage status: `NOT_RUN`, `PENDING`, `PARTIAL`, `COMPLETED`, `NOT_APPLICABLE`;
- product scope: `MAIN_PRODUCT`, `ALTERNATIVE_PRODUCT`, `DISCOVERY_CANDIDATE`, `PIPELINE_LEVEL`, `UNKNOWN`.

These are values in an existing array, not new top-level JSON keys. If the current schema's artifact_type vocabulary is narrower, the NotebookLM adapter must be updated before strict validation; do not silently discard these artifacts.

## 14.3 Mapping to current JSON schema

| Input artifact | Current schema v1.2 mapping |
|---|---|
| WA Brief | input_inventory; buyer context in buyer_fit/recommendation only |
| Product Manifest | product_identity + listing_snapshot |
| SidePanel review CSV / raw text | sources + evidence + findings, with dataset_audit metadata |
| SidePanel audit/export metadata | dataset_audit + input_inventory |
| Buyer-Need-Based Product Discovery | input_inventory; candidate-specific source/evidence and candidate detail retained in its source artifact; selected candidate becomes a new main-product target only after identity resolution |
| Field Reality dossier | input_inventory; only traceable relevant findings may inform needs/context; retain the full dossier as a sidecar source artifact |
| Synthetic persona / MultiMode payloads | input_inventory; never treat synthetic persona as buyer testimony or real WA Brief |
| Market Demand assessment | input_inventory; do not place its scores into product recommendation or buyer-fit fields as if they were product-quality scores |
| Master Prompt 4.2 dossier | sources + evidence + findings + Product Value & Problem Solving Intelligence + recommendation |
| APD v2.3 | input_inventory + candidate-scoped sources/evidence; keep candidate identities separate; retain complete APD result as sidecar artifact |
| Manual / manufacturer / independent sources | sources + evidence according to actual provenance |

If a current schema field cannot faithfully represent an artifact without losing scope or identity, keep the artifact separate and record its reference/limitation. Do not force-fit it into an unrelated field.

## 14.4 Evidence and identity rules during synthesis

- Preserve upstream Source IDs and Evidence IDs exactly.
- Field Reality `FR-EV-###` remains local; it is not a canonical `EV-*` identifier.
- Do not manufacture IDs to make references appear complete.
- Keep main-product, discovery-candidate, and alternative-product scopes explicit.
- A request ID may connect multiple artifacts but does not make their product identities identical.
- WA Brief and synthetic personas are context artifacts, not product evidence.
- Dataset audit PASS is a data-integrity result, not a product-quality conclusion.
- Research decision, product recommendation, buyer fit, publication status, and affiliate status remain separate.

---

# 15. End-to-end workflow and stage boundaries

The pipeline has three entry routes. They converge on a verified main-product research dossier before NotebookLM synthesis and editorial publishing. Do not force every request through every module.

## 15.1 Real-buyer Product Research path

1. CekDulu intake with `PRODUCT_RESEARCH`, exact product URL, and original buyer WA Brief.
2. SidePanel Skill 01 creates/validates the listing-scoped Product Manifest. Product URL in the brief must reconcile with the Manifest.
3. Field Reality may run as category/need context enrichment; it is optional and does not replace buyer statements or product evidence.
4. SidePanel Skills 02–04 may collect, audit, and export review evidence when useful and accessible. These skills are optional.
5. Master Prompt 4.2 conducts independent main-product research using the WA Brief and Product Manifest.
6. APD v2.3 is conditional: run only after adequate main-product research, a relevant rationale, and explicit buyer permission `YES`. `NO` and `UNKNOWN` stop real-buyer APD.
7. NotebookLM synthesizes only supplied artifacts; human review precedes buyer reporting/publication.

## 15.2 Real-buyer Product Discovery path

1. CekDulu intake with `PRODUCT_DISCOVERY`; Product URL remains null and the product/category need is preserved.
2. Buyer-Need-Based Product Discovery v1.1 builds the Buyer Requirements Matrix and discovery shortlist from the original WA Brief.
3. Buyer/operator records one explicit candidate selection event. Selection does not prove product quality or listing identity.
4. Resolve the selected candidate to one concrete listing; SidePanel Skill 01 creates/validates the Product Manifest for that listing.
5. Field Reality may run as optional context enrichment after the selected listing exists.
6. SidePanel Skills 02–04 remain optional.
7. Master Prompt 4.2 researches the selected main product against the original buyer need and the verified Product Manifest.
8. APD may run only if the original buyer permission is explicitly `YES`, the selection event and Product Manifest identify the same main listing, the Master Prompt dossier matches that Manifest, and the APD rationale is evidence-backed. Do not rewrite the original Product Discovery WA Brief to fabricate a Product URL.
9. NotebookLM receives the original WA Brief, discovery dossier/selection record, Manifest, main research dossier, and APD sidecar only if actually produced. Human review precedes publication.

## 15.3 Field Reality synthetic-persona path

1. SidePanel Skill 01 creates/validates a Product Manifest for the product/category being used as the Field Reality research lens.
2. Field Reality & Buyer Needs Research produces Package A, Package B, and Package C as available. Package B personas retain their declared mode. Select exactly one persona per downstream execution.
3. Route the selected Package B persona by `wa_brief.mode`:
   - **Product Research:** require `product_url` to match the Product Manifest exactly and `product_or_category: null`; run Master Prompt 4.2 in Synthetic Scenario Research Mode.
   - **Product Discovery:** require `product_url: null` and a non-empty `product_or_category`; route to Buyer-Need-Based Product Discovery's synthetic adapter. The Manifest is only the Field Reality research lens, not the selected product for this discovery run.
4. For a Product Research persona, APD v2.3 is an optional simulation only. It requires a separate operator instruction `SIMULATION_DISCOVERY_AUTHORIZATION: YES`, adequate main-product research, a matching Manifest, and an evidence-backed rationale. Canonical buyer permission remains `PERMISSION_UNKNOWN`.
5. A Product Discovery persona must not be passed directly to APD. After discovery, a candidate must be selected and independently resolved to a listing before Master Prompt 4.2. APD is not automatic; a synthetic APD run requires a separately validated Product Research-mode scenario and separate operator authorization.
6. NotebookLM must preserve the synthetic notice, persona IDs/status, local evidence IDs, provenance, and scenario limitations. Synthetic personas are never customer WA Briefs or real buyer testimonials.

## 15.4 SidePanel review extraction is optional

SidePanel Skill 01 (Product Profiler / Product Manifest) is required for listing-specific product research in these routes. Skills 02–04 (review extraction, audit, and export) are optional supplementary evidence stages. Their absence must be recorded as `NOT_PROVIDED` / `NOT_RUN` or `NOT_APPLICABLE`, not treated as a completed stage.

## 15.5 Shared stage boundaries

- Buyer-Need-Based Product Discovery finds need-relative candidate leads; it does not perform main-product reality checks.
- Master Prompt 4.2 researches one selected main product/listing; it does not silently turn competitors into evaluated APD alternatives.
- APD v2.3 compares alternatives against an already researched main product and remains a conditional sidecar.
- NotebookLM synthesizes and reconciles; it does not create missing upstream evidence or change buyer authorization.
- Publishing converts approved synthesis into editorial drafts; human editorial approval remains mandatory.
- Field Reality Package A is category/need context. Package B is a synthetic scenario adapter. Package C is a source package. None is a replacement for the original real WA Brief.

# 16. Migration, compatibility and versioning

1. This document is Contract v1.4. The existing filename `Canonical_Data_Contract_v1.0.md` is retained as a legacy path; the internal Contract Version is authoritative.
2. NotebookLM Prompt v1.6 / JSON Schema v1.2 is the current adapter/output contract. Prompt version and schema version are independent.
3. The stable artifact type `MASTER_PROMPT_4_1_DOSSIER` remains a legacy-compatible identifier for Master Prompt 4.2 output. Record the actual module version (4.2) in inventory notes/metadata; do not rename the stable artifact type without a separately coordinated contract migration.
4. APD v2.3 remains registered as `ALTERNATIVE_PRODUCT_DISCOVERY_V2`; record the actual module version (2.3) in its metadata/sidecar.
5. Existing Product Manifest snapshots, review CSV records, Source IDs, Evidence IDs, and prior export mappings must not be rewritten or renumbered.
6. New request/candidate/Field Reality/APD artifacts are additive and sidecar-based; do not retrofit them into historic review records.
7. NotebookLM JSON Schema v1.2 top-level keys remain unchanged. New workflow distinctions and selection events must be recorded using existing `research_metadata.input_inventory`, notes, and source sidecars.
8. If an adapter rejects an existing artifact_type, preserve the artifact outside the JSON, record the limitation, and update the adapter before importing; never silently omit it.
9. A future NotebookLM schema change requires a schema version bump, prompt update, validator update, mapping table update, migration notes, and representative fixture tests.
10. Prompt wording/operational changes that do not change the JSON structure increment prompt/skill version, not schema version.
11. If a skill conflicts with this contract, retain the original source artifact unchanged, report the conflict, and update the skill adapter. Do not silently normalize conflicting fields or enum values.
12. Human review is required before publishing research conclusions, buyer reports, or WordPress reference-hub content.

---

# 17. Release checklist v1.4

## Cross-pipeline identity
- [ ] Request ID, candidate ID, Product ID, canonical Product ID, and research run ID are kept distinct.
- [ ] Product Discovery candidates are not treated as verified listings/products before identity resolution.
- [ ] Main product and alternative product identities remain separate.
- [ ] Product Manifest remains listing-scoped.

## Buyer brief and intake
- [ ] Product Discovery and Product Research modes map to distinct canonical request modes.
- [ ] Buyer-stated goals, budget, priority, concerns, and permission are preserved as context, not product evidence.
- [ ] Missing preferences and application defaults are not invented as buyer statements.

## SidePanel
- [ ] Skills 01–04 retain their listing identity and provenance boundaries.
- [ ] Canonical review CSV header remains unchanged.
- [ ] Evidence Mapping remains metadata, not a CSV column.
- [ ] Audit status, handoff status, export readiness, coverage, and product quality remain separate.

## Field Reality
- [ ] Field Reality dossier is separate from Product Manifest and review CSV.
- [ ] Local `FR-EV-###` IDs are not converted to canonical Evidence IDs.
- [ ] Problems, needs, unmet needs, product defects, and hypotheses are distinguished.
- [ ] Synthetic personas and form payloads are clearly labeled as synthetic.
- [ ] Meta Score scope, evidence, confidence, counter-signals, formula, and heuristic thresholds are preserved.
- [ ] Research decision is not treated as product recommendation or publication approval.

## Discovery and APD
- [ ] Buyer-Need-Based Product Discovery is distinct from Alternative Product Discovery.
- [ ] APD v2.3 permission and canonical decision gate are enforced; unknown permission is not authorization.
- [ ] APD discovery_run_id and candidate_id are allocator-supplied and stable; alternative_product_id is not model-invented.
- [ ] identity_match_status, canonical_identity_status, and listing_identity_status remain distinct and use the §2 enums.
- [ ] Candidate evidence uses canonical SRC-AI/EV-AI namespaces where registered; legacy APD-local IDs are not silently relabeled.
- [ ] APD v2.3 is registered as ALTERNATIVE_PRODUCT_DISCOVERY_V2 with module version metadata; full output remains a separate sidecar.
- [ ] Candidate-specific evidence and identity remain separate.
- [ ] Discovery leads are not mislabeled as evaluated alternatives.

## NotebookLM and publication
- [ ] NotebookLM Prompt v1.6 / Schema v1.2 top-level keys remain unchanged unless a schema migration is separately released.
- [ ] Every actually supplied artifact is represented in input_inventory or explicitly documented as a sidecar/limitation.
- [ ] No upstream Source ID/Evidence ID is invented or rewritten.
- [ ] Schema validation, referential integrity, identity checks, and human review pass before publication.
- [ ] Research decision, recommendation, buyer fit, publication status, and affiliate status remain distinct.

# 18. Three-route workflow router and handoff contract

This section is the operational routing summary for orchestrators and operators. It does not create new JSON Schema v1.2 top-level keys or new canonical artifact types.

| Entry route | Buyer context | First discovery/research stage | Main-product anchor | APD eligibility |
|---|---|---|---|---|
| Real Product Research | Original real WA Brief, `PRODUCT_RESEARCH` | Product Profiler → Master Prompt 4.2 | WA Brief URL must match Product Manifest | Conditional; real buyer permission must be YES |
| Real Product Discovery | Original real WA Brief, `PRODUCT_DISCOVERY` | Buyer-Need-Based Product Discovery → candidate selection | Selected candidate + selection event + verified Product Manifest | Conditional after main research; original permission must be YES |
| Field Reality synthetic Product Research | One Package B persona, Product Research mode | Product Profiler → Field Reality → Master Prompt 4.2 | Package B product_url must match Manifest | Optional simulation; separate operator authorization YES |
| Field Reality synthetic Product Discovery | One Package B persona, Product Discovery mode | Product Profiler → Field Reality → BNBPD synthetic adapter | Selected discovery candidate resolved to a new concrete Manifest | Not directly eligible from the Product Discovery payload; requires a separately validated Product Research-mode synthetic context and operator authorization |

### Hard routing checks

- Never convert a Product Discovery input into Product Research merely by inserting a URL or copying Manifest fields into the original WA Brief.
- Never change a Field Reality Package B persona's declared mode to satisfy a downstream skill.
- For real Product Discovery, the original WA Brief remains immutable. A separate selection event links the selected candidate to the verified Manifest.
- Product Research requires one resolved main listing. Discovery candidates remain `DISCOVERY_CANDIDATE` until selected and listing identity is verified.
- Product Discovery permission to consider alternatives is not automatically sufficient for APD until a main product is selected and researched; it must still be explicitly YES.
- Review extraction/audit/export (SidePanel Skills 02–04) are optional. Product Manifest generation/validation (Skill 01) is the listing-specific identity step.
- Missing optional artifacts are recorded accurately. Never mark a stage `COMPLETED` merely because a downstream prompt mentions it.
- Keep APD output as a separate sidecar with artifact type `ALTERNATIVE_PRODUCT_DISCOVERY_V2`.
