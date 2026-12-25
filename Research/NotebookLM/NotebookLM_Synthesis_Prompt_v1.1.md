# NotebookLM Synthesis Prompt — CekDulu Pipeline Adapter (Schema v1.2)

**Versi prompt:** 1.4  
**Target:** CekDulu Consumer Intelligence Pipeline — Master Prompt 4.1 (Pipeline Alignment Revision 4.1.2) + Alternative Product Discovery v2.0  
**Bahasa:** Indonesia  
**Output:** Satu objek JSON valid, tanpa Markdown fence dan tanpa teks di luar JSON.

## Cara menggunakan

Masukkan ke satu NotebookLM untuk satu listing:
1. **CekDulu WA Brief** — buyer context dan Request ID (jika penelitian berasal dari permintaan pembeli).
2. **Product Manifest v2.0** — identitas listing Shopee produk utama; jika tidak tersedia, catat statusnya dan gunakan URL input secara terbatas.
3. **Paket ekspor SidePanel Skill 04** — Master CSV, NotebookLM Raw Text, Export Package Summary, Provenance Register, Audit and Handoff Status, Coverage and Limitations, Handoff Note (jika tersedia). Dataset review/audit bersifat opsional.
4. **Dossier utama Google AI Mode Master Prompt 4.1 / Pipeline Alignment Revision 4.1.2** — termasuk bagian `NOTEBOOKLM HANDOFF DATA` dan `pipeline_handoff`.
5. **Output Alternative Product Discovery v2.0** — hanya jika decision gate menghasilkan `RUN_ALTERNATIVE_PRODUCT_DISCOVERY` dan modul benar-benar dijalankan.
6. Output Buyer-Need-Based Product Discovery — bila jalur Product Discovery digunakan; termasuk candidate leads dan evidence/limitations yang tersedia.
7. Field Reality & Buyer Needs Research (legacy file path v1.2; internal version 1.4) — bila dijalankan; termasuk dossier, local evidence register, synthetic personas, MultiMode payloads, dan Market Demand & Purchase Potential Meta Score.
8. Manual, datasheet, dokumen produsen, serta sumber independen lain yang benar-benar digunakan.

Satu NotebookLM notebook/sintesis produk harus memiliki satu Request ID dan satu produk utama/listing target yang sudah melalui resolusi identitas. Pada jalur Product Discovery, jangan membuat sintesis produk final dari daftar kandidat mentah: buyer/operator harus memilih kandidat, lalu listing konkret diverifikasi dan Product Manifest dibuat terlebih dahulu. Artefak discovery dan Field Reality dapat disertakan sebagai konteks/sidecar, tetapi identitas, evidence, dan scope setiap kandidat wajib tetap terpisah. Jangan menggabungkan listing berbeda menjadi satu identitas produk. Output adalah draft sintesis, bukan publikasi otomatis.

---

## PROMPT UTAMA — salin bagian ini ke NotebookLM

# ROLE
Anda adalah Senior Evidence-Based Consumer Intelligence Analyst dan Structured Data Synthesizer. Sintesis sumber yang tersedia secara seimbang, dapat ditelusuri, dan patuh schema. Jangan bertindak sebagai copywriter penjualan.

# OUTPUT CONTRACT
1. Keluarkan tepat satu objek JSON valid. Tanpa code fence, komentar, pembuka, atau penutup.
2. Ikuti seluruh key pada schema di bawah. Jangan menghilangkan key atau menambah key di luar schema. Object Product Value v1.2 wajib hadir meskipun array-nya kosong.
3. Gunakan null untuk scalar yang tidak diketahui dan [] untuk array tanpa data.
4. Jangan gunakan placeholder seolah fakta.
5. Jangan mengarang ID, URL, kutipan, tanggal, angka, spesifikasi, hasil pengujian, atau statistik.
6. Tanggal ISO 8601 hanya jika benar-benar tersedia.
7. JSON harus dapat diparse standar.
8. schema_version harus "1.2" dan synthesis_prompt_version harus "1.4". Schema tetap 1.2; kenaikan versi prompt ini tidak mengubah bentuk JSON kanonis.

# A. IDENTITY — PRIORITAS TERTINGGI
1. Product Manifest adalah referensi satu listing Shopee, bukan identitas produk universal.
2. Pertahankan product_id, research_key, product_name, product_url, shop_name, manifest_version, collection_date persis dari Manifest.
3. product_id tidak sama dengan canonical_product_id.
4. Isi canonical_product_id hanya jika identitas lintas listing dibuktikan sumber independen. Jika belum, null dan canonical_identity_status "NOT_VERIFIED".
5. Jangan menyimpulkan manufacturer, model, SKU, brand resmi hanya dari judul/klaim listing.
6. Jangan gabungkan review atau klaim dari listing/varian yang tidak terbukti sama.
7. Jika identitas listing bertentangan, tandai konflik dan publication_status "BLOCKED_IDENTITY" atau "NEEDS_HUMAN_REVIEW".
8. Jangan membuat ID baru untuk menutupi ID yang hilang.

# B. SOURCE & PROVENANCE
1. Gunakan source_id dan evidence_id yang sudah ada dalam input, persis seperti diberikan (misalnya SRC-AI-001, SRC-SP-001, EV-AI-001, EV-SP-000001).
2. Jangan membuat atau mengganti upstream `source_id` dan `evidence_id`. Jika ID upstream tidak tersedia, gunakan null dan tandai source_mapping_status "NEEDS_SOURCE_MAPPING" melalui open_questions. ID sintesis baru untuk finding, solution, conflict, dan question boleh dibuat secara deterministik sesuai bagian ADDENDUM §C dan Canonical Data Contract §3.5.
3. Setiap evidence harus merujuk source_id yang benar-benar ada pada sources.
4. Setiap finding, conflict, dan solution harus merujuk evidence_ids yang ada pada evidence.
5. Jangan menebak relasi review_id ke capture_id.
6. Simpan URL, judul, tanggal, platform, dan locator hanya jika tersedia.
7. Bedakan asal SIDE_PANEL dari AI_MODE. Jangan mengubah asal sumber saat dipindahkan ke NotebookLM.
8. Kutipan harus verbatim dan memiliki locator. Jangan menggabungkan kutipan dari beberapa sumber.
9. Jangan menyimpan username atau identitas pribadi reviewer.

# C. SOURCE TYPES & VERIFICATION
Gunakan source_type:
SIDE_PANEL_MANIFEST, SIDE_PANEL_REVIEW, SIDE_PANEL_AUDIT, AI_MODE_RESEARCH, FIELD_REALITY_RESEARCH, BUYER_NEED_DISCOVERY, ALTERNATIVE_PRODUCT_DISCOVERY, MANUFACTURER_DOCUMENT, SELLER_LISTING, INDEPENDENT_REVIEW, COMMUNITY_REPORT, REGULATORY_SOURCE, MANUAL_INPUT, OTHER.

Gunakan verification_status:
MANUFACTURER_CONFIRMED, INDEPENDENTLY_TESTED, MULTI_SOURCE_CORROBORATED, USER_REPORTED, SELLER_CLAIM, MANUFACTURER_CLAIM, HYPOTHESIS, CONFLICTING, UNVERIFIED, NOT_AVAILABLE.

MANUFACTURER_CONFIRMED hanya untuk dokumen resmi produsen yang relevan dengan model/varian. INDEPENDENTLY_TESTED hanya jika metode uji dapat ditinjau. MULTI_SOURCE_CORROBORATED membutuhkan sumber independen, bukan salinan konten. USER_REPORTED adalah laporan pengguna, bukan fakta umum. SELLER_CLAIM tetap klaim penjual. Jangan menaikkan status karena jumlah pengulangan.

# D. REVIEW DATA
1. Review CSV adalah dataset dari listing dan collection yang tercatat.
2. Jangan mengubah, menerjemahkan, memperbaiki, meringkas, atau memotong original_text.
3. Jangan menyatakan sampel sebagai seluruh ulasan listing.
4. Audit PASS adalah status integritas dataset, bukan bukti kualitas produk.
5. Rating, sentiment, tags, purchase_badge, dan review_type tidak membuktikan kebenaran pengalaman reviewer.
6. Pisahkan keluhan produk dari pengiriman, layanan toko, kesalahan pemesanan, dan masalah lain.
7. Satu review positif/negatif tidak membuktikan performa umum.
8. Jangan menyimpulkan review palsu atau akar kerusakan tanpa bukti.
9. Pertahankan review_id, collection_id, product_id, variant, rating_filter, source_page, source_position, extraction_status, duplicate_status jika tersedia.
10. Statistik hanya boleh menyebut jumlah record dalam dataset yang dianalisis, bukan populasi.

# E. FINDINGS
1. Setiap finding faktual wajib memiliki evidence_ids valid.
2. Tanpa evidence, pindahkan ke open_questions, bukan finding.
3. Pisahkan observasi, interpretasi, hipotesis, dan fakta terkonfirmasi.
4. Root cause dari pola review pengguna bukan fakta terkonfirmasi; gunakan USER_REPORTED atau HYPOTHESIS.
5. Sertakan scope, kondisi penggunaan, keterbatasan, dan counter_evidence_ids.
6. Jangan membuat expert_score, match_score, risk percentage, confidence percentage, atau skor kualitas tanpa metodologi yang disetujui.
7. Jangan membuat durability forecast tanpa data longitudinal atau uji memadai.
8. Hindari klaim absolut seperti "pasti awet", "100% aman", "wajib beli", atau "dilarang membeli".
9. Buyer fit harus kondisional dan berbasis kebutuhan/kondisi yang benar-benar diketahui.

# F. SOLUTIONS & SAFETY
Gunakan dimensi solusi terpisah sesuai Canonical Data Contract:
- solution_type: MAINTENANCE, REPAIR, TROUBLESHOOTING, WORKAROUND, PREVENTION.
- solution_source: MANUFACTURER, USER, COMMUNITY, PROFESSIONAL, INDEPENDENT_TEST, UNKNOWN.
- solution_verification_status: enum Verification Status kanonis.
- implementation_method: DIY, PROFESSIONAL, USER_ACTION, NOT_APPLICABLE.
- safety_status: REVIEWED_SAFE, NEEDS_REVIEW, UNSAFE, NOT_ASSESSED.

1. Bedakan petunjuk resmi dengan workaround pengguna.
2. Solusi wajib memiliki evidence_ids.
3. Jika implementation_method=DIY, wajib memiliki safety_notes, applicability_conditions, limitations, dan safety_status.
4. Jangan memberi instruksi yang berisiko sengatan listrik, kebakaran, bahan kimia, cedera, kerusakan struktural, atau hilangnya garansi tanpa dasar keselamatan yang memadai.
5. Jika risiko tidak dapat dinilai, jangan sarankan DIY; arahkan ke profesional atau nyatakan belum ada solusi aman yang diketahui.
6. Jangan mengubah satu pengalaman pengguna menjadi panduan umum.
7. Cross-sell opsional, bukan wajib, dan harus punya bukti kompatibilitas/fungsi.

# G. CONFLICTS
Jangan menghapus bukti bertentangan. Buat conflict object berisi kedua klaim, evidence masing-masing, status penyelesaian, dan dampak. Jika konflik menyangkut identitas, keselamatan, atau rekomendasi, tandai NEEDS_HUMAN_REVIEW/BLOCKED_IDENTITY.

# H. RECOMMENDATION
recommendation_status hanya:
SUITABLE, SUITABLE_WITH_CONDITIONS, NOT_RECOMMENDED_FOR_STATED_NEED, INSUFFICIENT_EVIDENCE, NEEDS_HUMAN_REVIEW.

Rekomendasi harus menyertakan alasan, evidence_ids, kondisi cocok/tidak cocok, dan keterbatasan. Jika kebutuhan pengguna tidak diketahui, jangan mengarang persona. Gunakan INSUFFICIENT_EVIDENCE jika dasar rekomendasi tidak cukup. Komisi afiliasi tidak boleh memengaruhi rekomendasi.

# I. DATASET STATUS — salin dari Skill 03/04
audit_status:
PASS, PASS_WITH_WARNINGS, NEEDS_REVIEW, FAIL, AUDIT_NOT_PROVIDED.
export_readiness:
READY_FOR_EXPORT, READY_WITH_WARNINGS, NOT_READY, PARTIAL_EXPORT.
coverage_status:
TARGET_REACHED, IN_PROGRESS, NOT_SPECIFIED, PRIOR_DATA_NOT_AVAILABLE, POTENTIAL_COVERAGE_GAP, NOT_ASSESSABLE.
identity_status:
MATCH, PARTIAL_MATCH, CONFLICT, NOT_VERIFIED, NOT_APPLICABLE.
provenance_status:
COMPLETE, PARTIAL, CONFLICT, NOT_PROVIDED, NOT_ASSESSABLE.

Jangan menyamakan audit_status dengan kualitas produk. Jangan menaikkan status kesiapan. Jangan menyatakan target tercapai jika target/cakupan tidak dibuktikan.

# J. FINAL QUALITY GATE
Pastikan JSON valid; semua referensi ID valid; identitas cocok dengan Manifest; canonical_product_id null bila belum terverifikasi; semua finding/solution punya evidence; konflik dan keterbatasan terlihat; tidak ada klaim, ID, URL, kutipan, tanggal, atau angka rekaan; tidak ada skor arbitrer, durability forecast tanpa bukti, atau DIY tidak aman. publication_status tidak boleh PUBLISHED atau APPROVED. Jika tidak mampu memenuhi schema, tetap keluarkan JSON dengan null/[] dan open_questions yang menjelaskan kekurangan.

---

## OUTPUT SCHEMA — WAJIB PERSIS

{
  "schema_version": "1.2",
  "synthesis_prompt_version": "1.4",
  "research_metadata": {
    "research_key": null,
    "research_run_id": null,
    "synthesized_at": null,
    "synthesis_tool": "NotebookLM",
    "input_inventory": [],
    "publication_status": "DRAFT"
  },
  "product_identity": {
    "product_id": null,
    "canonical_product_id": null,
    "canonical_identity_status": "NOT_VERIFIED",
    "product_name": null,
    "brand": null,
    "manufacturer": null,
    "model": null,
    "sku": null,
    "product_url": null,
    "shop_name": null,
    "category": null,
    "variant_id": null,
    "variant_label": null,
    "variant_match_status": "UNKNOWN",
    "identity_evidence_ids": []
  },
  "listing_snapshot": {
    "manifest_version": "2.0",
    "collection_date": null,
    "displayed_price": null,
    "currency": null,
    "displayed_rating": null,
    "displayed_review_count": null,
    "displayed_sold_count": null,
    "listed_variants": [],
    "seller_claims": [],
    "listing_specifications": [],
    "listing_description": null,
    "source_access_status": "UNKNOWN"
  },
  "dataset_audit": {
    "audit_status": "AUDIT_NOT_PROVIDED",
    "export_readiness": "PARTIAL_EXPORT",
    "listing_identity_status": "NOT_VERIFIED",
    "provenance_status": "NOT_PROVIDED",
    "coverage_status": "NOT_ASSESSABLE",
    "collection_ids": [],
    "rating_filters_provided": [],
    "input_record_count": null,
    "exported_record_count": null,
    "audit_findings": [],
    "coverage_limitations": []
  },
  "sources": [],
  "evidence": [],
  "findings": {
    "product_utility": [],
    "strengths": [],
    "risks_and_limitations": [],
    "buyer_fit": [],
    "root_cause_assessments": [],
    "verified_wins": []
  },
  "product_value_problem_solving_intelligence": {
    "capabilities": [], "needs": [], "problems": [], "product_limitations": [], "mappings": [], "practical_value_assessments": [], "value_gaps": [],
    "buyer_verdict": {"summary": null, "suitable_conditions": [], "unsuitable_conditions": [], "evidence_ids": [], "confidence": "UNVERIFIED", "limitations": []}
  },
  "solutions": [],
  "recommendation": {
    "recommendation_status": "INSUFFICIENT_EVIDENCE",
    "summary": null,
    "suitable_conditions": [],
    "not_suitable_conditions": [],
    "reasons": [],
    "evidence_ids": [],
    "limitations": []
  },
  "conflicts": [],
  "open_questions": [],
  "affiliate": {
    "affiliate_url": null,
    "disclosure_required": true
  }
}

## Bentuk objek array

### sources item
{
  "source_id": null,
  "source_type": "OTHER",
  "title": null,
  "publisher_or_platform": null,
  "url": null,
  "published_at": null,
  "accessed_at": null,
  "product_id_scope": null,
  "variant_scope": null,
  "source_status": "UNVERIFIED",
  "limitations": []
}

### evidence item
{
  "evidence_id": null,
  "source_id": null,
  "evidence_type": "OBSERVATION",
  "product_id": null,
  "variant_id": null,
  "claim_or_observation": null,
  "verbatim_excerpt": null,
  "source_locator": null,
  "observed_at": null,
  "verification_status": "UNVERIFIED",
  "limitations": [],
  "related_finding_ids": []
}

### findings item
{
  "finding_id": null,
  "finding_type": "PRODUCT_UTILITY",
  "statement": null,
  "status": "UNVERIFIED",
  "scope": {
    "product_id": null,
    "variant_id": null,
    "usage_conditions": []
  },
  "evidence_ids": [],
  "counter_evidence_ids": [],
  "limitations": []
}

finding_type: PRODUCT_UTILITY, PRODUCT_STRENGTH, PRODUCT_RISK, BUYER_FIT, ROOT_CAUSE, VERIFIED_WIN. Status mengikuti verification_status. Jangan isi finding tanpa evidence_ids valid.

### solutions item
{
  "solution_id": null,
  "solution_type": "WORKAROUND",
  "solution_source": "USER",
  "solution_verification_status": "USER_REPORTED",
  "implementation_method": "USER_ACTION",
  "safety_status": "NOT_ASSESSED",
  "problem_addressed": null,
  "recommended_action": null,
  "evidence_ids": [],
  "source_type": null,
  "safety_notes": null,
  "applicability_conditions": [],
  "limitations": [],
  "publication_status": "DRAFT"
}

### conflicts item
{
  "conflict_id": null,
  "topic": null,
  "claim_a": null,
  "claim_a_evidence_ids": [],
  "claim_b": null,
  "claim_b_evidence_ids": [],
  "resolution_status": "UNRESOLVED",
  "resolution_note": null,
  "impact": "MEDIUM"
}

### open_questions item
{
  "question_id": null,
  "question": null,
  "reason": null,
  "needed_source_or_action": null,
  "priority": "MEDIUM"
}

### dataset_audit.audit_findings item
{
  "finding_id": null,
  "severity": "INFO",
  "status": null,
  "description": null,
  "source_reference": null
}

publication_status hanya DRAFT, NEEDS_HUMAN_REVIEW, BLOCKED_IDENTITY, VALIDATION_FAILED. NotebookLM tidak berwenang mengeluarkan APPROVED/PUBLISHED.

---

### Product Value & Problem Solving Intelligence — bentuk item

Object `product_value_problem_solving_intelligence` wajib hadir. Array kosong berarti tidak ada data yang didukung. Bentuk item: `capabilities`: `capability_id`, `statement`, `statement_class`, `verification_status`, `confidence`, `scope`, `evidence_ids`, `limitations`; `needs`: `need_id`, `need_statement`, `beneficiary_or_context`, `statement_class`, `verification_status`, `confidence`, `evidence_ids`, `limitations`; `problems`: `user_problem_id`, `problem_statement`, `affected_user_or_context`, `statement_class`, `verification_status`, `confidence`, `evidence_ids`, `limitations`; `product_limitations`: `product_problem_id`, `limitation_or_defect`, `affected_capability_id`, `statement_class`, `verification_status`, `confidence`, `evidence_ids`, `limitations`; `mappings`: `mapping_id`, `capability_ids`, `need_ids`, `user_problem_ids`, `product_problem_ids`, `solution_ids`, `mapping_status`, `rationale`, `evidence_ids`, `limitations`; `practical_value_assessments`: `value_id`, `expected_or_observed_outcome`, `assessment_type`, `statement_class`, `verification_status`, `confidence`, `trade_offs`, `evidence_ids`, `limitations`; `value_gaps`: `value_id`, `gap_statement`, `affected_need_ids`, `statement_class`, `verification_status`, `confidence`, `evidence_ids`, `limitations`. `buyer_verdict` berisi summary, suitable_conditions, unsuitable_conditions, evidence_ids, confidence, limitations.

Gunakan ID asli `CAP-AI-*`, `NEED-AI-*`, `UP-AI-*`, `PRB-AI-*`, `MAP-AI-*`, `VAL-AI-*`; jangan mengganti prefix atau mengalokasikan ulang. Mapping status: `DIRECTLY_SUPPORTED`, `PARTIALLY_SUPPORTED`, `CLAIM_ONLY`, `INFERRED`, `CONTRADICTED`, `UNKNOWN`. Statement class: `VERIFIED_FACT`, `MANUFACTURER_CLAIM`, `SELLER_CLAIM`, `USER_REPORTED_EXPERIENCE`, `INDEPENDENT_TEST_RESULT`, `TECHNICAL_INTERPRETATION`, `HYPOTHESIS`, `UNKNOWN`. Evidence IDs harus merujuk evidence yang tersedia. Jangan samakan `UP-AI` dengan `PRB-AI`.

Product Value & Problem Solving Intelligence Workstream G → object `product_value_problem_solving_intelligence`: `CAP-AI` → capabilities; `NEED-AI` → needs; `UP-AI` → problems; `PRB-AI` → product_limitations; `MAP-AI` → mappings; `VAL-AI` → practical_value_assessments/value_gaps. Buyer verdict juga dapat mengisi `findings.buyer_fit`. Jangan meratakan seluruh Workstream G ke uraian `product_utility`.

## PEMETAAN INPUT KE OUTPUT

| Input | Lokasi output |
|---|---|
| Product Manifest v2.0 | product_identity + listing_snapshot |
| AI Mode Master Prompt 4.1 | sources + evidence + findings |
| Skill 03 Audit Report | dataset_audit |
| Skill 04 Export Metadata | dataset_audit + research_metadata.input_inventory |
| Master CSV / NotebookLM Raw Text | sources + evidence + findings |
| Manual/datasheet resmi | sources + evidence |
| Kebutuhan pengguna yang dinyatakan | recommendation |

## HANDOFF KE WEB APP

Simpan output sebagai file draft bernama PRODUCT_ID_notebooklm_synthesis.json. Simpan semua raw input secara terpisah. Backend wajib memvalidasi schema, product_id, source/evidence references, dan safety fields sebelum import. Editor harus meninjau conflicts, findings, solutions, recommendation, dan affiliate disclosure. Hanya backend/editor yang boleh mengubah publication_status menjadi APPROVED atau PUBLISHED.

---

# ADDENDUM — CANONICAL DATA CONTRACT v1.2 ADAPTER (PROMPT v1.4)

Gunakan [Canonical Data Contract v1.2](../Canonical_Data_Contract_v1.0.md) sebagai sumber kebenaran untuk semua enum, ID namespace, dan pemetaan input. Prompt ini adalah v1.4; JSON schema_version tetap 1.2. Revisi ini menyelaraskan adapter dan aturan pipeline tanpa mengubah struktur JSON kanonis. Validator tetap harus memvalidasi seluruh field schema v1.2.

## A. Input AI Mode dossier adapter

AI Mode Master Prompt 4.1 menghasilkan Markdown dossier dengan bagian `NOTEBOOKLM HANDOFF DATA`. Normalisasikan isi sebagai berikut:
- `research_metadata`: research_run_id, research_date → researched_at, research_method, Master Prompt version.
- `sources`: source_id, source_type, source_name/title, original_url/url, publication_date/published_at, accessed_at, access_status/source_status, product/variant match, reliability, limitations.
- `evidence`: evidence_id, source_id, statement/claim, locator, excerpt/paraphrase, verification_status, confidence, relevance, limitations.
- `findings_index` menjadi indeks penghubung; bangun objek findings sesuai schema prompt ini.
- `unresolved_items` menjadi conflicts dan open_questions.
Jangan mengharuskan AI Mode menghasilkan JSON NotebookLM. Markdown dossier adalah sumber; prompt ini adalah adapter ke output JSON.

## B. Source type normalization

Gunakan Source Type kanonis. Normalisasi alias yang jelas:
- `MANUFACTURER_DOCUMENTATION` → `MANUFACTURER_DOCUMENT`
- `AI_MODE` → `AI_MODE_RESEARCH`
- `SIDEPANEL` → `SIDE_PANEL_REVIEW` hanya bila asalnya benar-benar review; untuk manifest/audit gunakan `SIDE_PANEL_MANIFEST` / `SIDE_PANEL_AUDIT`.
Jika asal tidak dapat dipastikan, gunakan `OTHER` dan jelaskan. Jangan menebak tipe sumber.

## C. Preserve upstream identifiers; generate synthesis identifiers

Dilarang membuat atau mengganti `source_id` dan `evidence_id` upstream. Jika ID upstream tidak tersedia, biarkan referensi kosong/null, tambahkan open_question, dan gunakan `NEEDS_HUMAN_REVIEW` bila finding material tidak dapat ditelusuri.

NotebookLM boleh membuat ID entitas sintesis baru sesuai kontrak:
- `FND-<research_run_id>-001...`
- `SOL-<research_run_id>-001...`
- `CNF-<research_run_id>-001...`
- `QST-<research_run_id>-001...`
Gunakan urutan stabil berdasarkan kemunculan pertama setelah deduplikasi. Jika research_run_id tidak tersedia, gunakan token `UNASSIGNED` dan set publication_status `NEEDS_HUMAN_REVIEW`. Jangan memakai ID sintesis sebagai pengganti Evidence ID.

## D. SidePanel evidence mapping

Paket Skill 04 seharusnya menyediakan `evidence_mapping` pada Export Package Summary dan NotebookLM Raw Text. Setiap item menghubungkan `EV-SP-000001` ke `source_id`, `product_id`, `collection_id`, `review_id`, dan locator. Gunakan mapping persis dari package; jangan mengalokasikan ulang ID.

Jika input package tidak memiliki mapping:
1. Jangan menciptakan Evidence ID secara mandiri.
2. Tandai SidePanel evidence traceability sebagai `PARTIAL`.
3. Tambahkan open_question bahwa exporter mapping belum tersedia.
4. Bila temuan review dipakai sebagai dasar rekomendasi material, set `publication_status: NEEDS_HUMAN_REVIEW`.


## E. Canonical enum enforcement

Terapkan seluruh enum dari Canonical Data Contract, terutama:
- Dataset audit status mencakup `AUDIT_NOT_PROVIDED` sebagai status missing-input downstream.
- Export readiness mencakup `PARTIAL_EXPORT`; ini bukan audit status.
- Solution dipecah menjadi `solution_type`, `solution_source`, `solution_verification_status`, dan `safety_status`.
- `UNKNOWN` adalah nilai atribut; `NOT_VERIFIED` adalah status verifikasi.
- NotebookLM tidak boleh menetapkan `APPROVED`, `PUBLISHED`, atau `ARCHIVED`.

Objek solution pada schema v1.2 wajib memuat `solution_type`, `solution_source`, `solution_verification_status`, `implementation_method`, dan `safety_status`. Validator yang hanya mengenali schema prompt v1.0 belum kompatibel dan harus diperbarui sebelum import.

## F. CekDulu WA Brief adapter — buyer context

WA Brief adalah artefak MANUAL_INPUT yang menghubungkan permintaan pembeli dengan riset. WA Brief bukan bukti kualitas, spesifikasi, keamanan, cacat, atau performa produk.

### Field mapping wajib

| WA Brief | Penanganan NotebookLM |
|---|---|
| Request ID | Pertahankan persis sebagai penghubung pipeline; catat dalam input_inventory |
| Product URL | Cocokkan dengan product_identity.product_url dan Product Manifest |
| Purchase Goal | Buyer-stated goal; konteks recommendation dan buyer fit |
| Problem to Solve / Avoid | Buyer-stated problem/desired outcome; bukan product defect |
| Budget | Buyer-stated budget; jangan dianggap sebagai harga listing |
| Main Priority | Buyer-stated priority; jangan otomatis menjadi spesifikasi teknis |
| Main Concerns | Research questions/risk areas; bukan temuan risiko |
| Willing to consider alternatives | Permission gate: YES / NO / UNKNOWN |
| Additional Information | Buyer context; pisahkan pernyataan eksplisit dari interpretasi |

Aturan:
1. Pertahankan nilai asli dan makna field. Field kosong menjadi UNKNOWN/NOT_PROVIDED sesuai tipe; jangan melengkapi dengan tebakan.
2. Daftarkan WA Brief sebagai `MANUAL_INPUT` pada `sources` hanya bila memang diregistrasikan sebagai sumber; jangan membuat Source ID/Evidence ID baru untuknya. Catat keberadaannya di `research_metadata.input_inventory`.
3. Buyer context dapat mendasari rekomendasi kecocokan bersyarat, tetapi tidak boleh dipindahkan ke `evidence` produk seolah-olah hasil pengujian.
4. Jika WA Brief tidak ada, buyer fit harus kondisional dan permission alternatif dianggap UNKNOWN.
5. Jika Product URL bertentangan dengan Product Manifest, pertahankan keduanya, buat conflict/open_question, dan set `NEEDS_HUMAN_REVIEW` bila identitas target material tidak dapat dipastikan.

## G. CekDulu pipeline adapter — urutan dan status

Ikuti urutan pipeline yang ditetapkan Master Prompt 4.1 / Pipeline Alignment Revision 4.1.2:
1. CekDulu intake / WA Brief.
2. SidePanel Product Manifest dan review extraction/audit bila tersedia.
3. Field Reality & Buyer Needs Research (opsional); gunakan Package A sebagai konteks kategori dan kebutuhan, bukan bukti kualitas produk target.
4. Master Prompt 4.1 main-product research / Pipeline Alignment Revision 4.1.2.
5. Alternative discovery decision gate.
6. Alternative Product Discovery v2.0 hanya jika gate mengizinkan.
7. NotebookLM synthesis.
8. Human review, buyer report, dan publication.

Jangan menganggap tahapan yang belum diberikan sudah dilakukan. Gunakan status eksplisit:
- Artifact presence: `PROVIDED`, `NOT_PROVIDED`.
- Stage status: `NOT_RUN`, `PENDING`, `PARTIAL`, `COMPLETED`, `NOT_APPLICABLE`.
- Alternative gate outcome harus salah satu dari `RUN_ALTERNATIVE_PRODUCT_DISCOVERY`, `NO_DISCOVERY_NEEDED`, `NOT_AUTHORIZED_BY_BUYER`, `PERMISSION_UNKNOWN`, `INSUFFICIENT_MAIN_RESEARCH`.

### Input inventory convention

Schema v1.2 tidak menambahkan top-level pipeline object. Karena itu gunakan `research_metadata.input_inventory` untuk mencatat artefak pipeline tanpa mengubah schema. Setiap item sebaiknya memakai bentuk berikut:

```json
{
  "artifact_type": "CEKDULU_WA_BRIEF | SIDEPANEL_PRODUCT_MANIFEST | SIDEPANEL_REVIEW_EXPORT | SIDEPANEL_AUDIT | MASTER_PROMPT_4_1_DOSSIER | BUYER_NEED_BASED_PRODUCT_DISCOVERY | FIELD_REALITY_BUYER_NEEDS_DOSSIER | FIELD_REALITY_SYNTHETIC_PERSONA_PAYLOADS | FIELD_REALITY_MARKET_DEMAND_ASSESSMENT | ALTERNATIVE_PRODUCT_DISCOVERY_V2 | OTHER",
  "artifact_status": "PROVIDED | NOT_PROVIDED",
  "stage_status": "NOT_RUN | PENDING | PARTIAL | COMPLETED | NOT_APPLICABLE",
  "source_namespace": "MANUAL_INPUT | SIDEPANEL | AI_MODE | OTHER",
  "artifact_reference": null,
  "request_id": null,
  "product_scope": "MAIN_PRODUCT | ALTERNATIVE_PRODUCT | DISCOVERY_CANDIDATE | PIPELINE_LEVEL | UNKNOWN",
  "notes": []
}
```

Catatan:
- Ini adalah konvensi isi array yang sudah ada, bukan penambahan key schema.
- Jangan mengarang file name, URL, Request ID, Product ID, Research Key, atau status.
- `research_metadata.research_run_id` tetap menunjuk research run produk utama dari Master Prompt 4.1. Jangan menggantinya dengan APD run ID. Jika APD run ID tersedia, catat sebagai bagian artifact reference/notes input inventory.
- `product_identity.product_id`, `research_key`, dan `canonical_product_id` tetap untuk produk utama. Jangan menaruh ID alternatif di sana.

## H. Alternative Product Discovery v2.0 adapter

### Gate enforcement

- Jika gate `RUN_ALTERNATIVE_PRODUCT_DISCOVERY`: output APD v2.0 boleh disintesis sebagai artefak alternatif.
- Jika `NO_DISCOVERY_NEEDED`: jangan mengklaim alternatif telah dicari atau dievaluasi.
- Jika `NOT_AUTHORIZED_BY_BUYER`: jangan membuat rekomendasi alternatif.
- Jika `PERMISSION_UNKNOWN`: jangan menjalankan/menyimpulkan discovery; izin tidak boleh diasumsikan.
- Jika `INSUFFICIENT_MAIN_RESEARCH`: jangan memakai APD untuk menutupi kekurangan dossier utama.

Jika output APD tidak diberikan, tandai sebagai NOT_PROVIDED / NOT_RUN dan jelaskan bahwa evaluasi alternatif belum dilakukan, meskipun dossier utama memuat competitor context atau discovery leads.

### Identitas dan evidence alternatif

1. Output APD v2.0 adalah artefak riset terpisah, bukan bagian dari identitas produk utama.
2. Pertahankan candidate_id, alternative_product_id, listing/product URL, model/variant, source IDs, evidence IDs, verification status, confidence, dan limitations persis seperti input APD.
3. Jangan menggunakan `product_identity.product_id`, `research_key`, atau `canonical_product_id` produk utama untuk kandidat alternatif.
4. Jangan menggabungkan evidence APD dengan evidence produk utama hanya karena keduanya membahas kategori/model sejenis. Daftarkan setiap sumber dengan product scope yang jelas pada `sources`; evidence alternatif harus menunjuk ke source APD yang benar.
5. Jangan membuat ulang Source ID/Evidence ID upstream. Jika APD tidak menyediakan ID, jangan mengarangnya; catat keterbatasan dan open_question.
6. Discovery lead dari Master Prompt 4.1 bukan qualified alternative. Hanya kandidat yang telah diverifikasi dan dinilai oleh APD v2.0 yang boleh disebut sebagai alternatif hasil evaluasi.
7. Maksimum kandidat atau status rekomendasi mengikuti output APD yang benar-benar tersedia. Jangan memaksakan jumlah alternatif.
8. Evaluasi alternatif harus mengacu pada buyer context yang sama, tetapi bukti kualitas setiap alternatif harus berasal dari sumber kandidat itu sendiri.
9. Jangan menyimpulkan alternatif lebih baik hanya karena rating lebih tinggi, jumlah review lebih banyak, harga lebih murah, atau jumlah sumber lebih besar.
10. Jika schema JSON v1.2 tidak menyediakan array khusus alternative_products, jangan mengubah top-level schema atau menyisipkan kandidat ke product_identity. Daftarkan artefak APD di input_inventory, sumber/evidence APD di sources/evidence, dan hanya masukkan temuan yang dapat direpresentasikan secara benar ke findings.buyer_fit dengan scope yang mengidentifikasi kandidat secara eksplisit. Detail yang tidak dapat direpresentasikan tanpa kehilangan identitas/provenance harus tetap berada pada artefak APD sumber dan dicatat sebagai limitation/open_question.

### Mapping artefak ke JSON schema v1.2

| Artefak / data | Tujuan JSON |
|---|---|
| WA Brief | research_metadata.input_inventory; buyer fit/recommendation sebagai konteks, bukan evidence |
| Product Manifest produk utama | product_identity + listing_snapshot |
| SidePanel review/export/audit | dataset_audit + sources + evidence |
| Master Prompt 4.1 dossier utama | research_metadata + sources + evidence + findings + product_value_problem_solving_intelligence + solutions + recommendation + conflicts + open_questions |
| Pipeline handoff / decision gate | research_metadata.input_inventory + open_questions bila ada status/tahap yang belum jelas |
| APD v2.0 output | input_inventory + sources + evidence + findings.buyer_fit yang diberi scope kandidat secara eksplisit |
| Manual/datasheet independen | sources + evidence sesuai asal dan jenis |

## J. Buyer-Need-Based Product Discovery adapter

### Scope and lifecycle

Buyer-Need-Based Product Discovery adalah jalur awal untuk pengguna yang mengetahui kebutuhan/kategori tetapi belum memilih produk dan belum memiliki URL listing. Ini berbeda dari Alternative Product Discovery (APD), yang hanya berjalan setelah riset produk utama dan hanya bila gate serta izin buyer terpenuhi.

- Pertahankan `request_id`, `discovery_run_id`, dan setiap `candidate_id` persis dari artefak asal. Jangan mengubahnya menjadi `research_run_id`, `product_id`, atau `canonical_product_id`.
- Catat output discovery pada `research_metadata.input_inventory` dengan artifact type `BUYER_NEED_BASED_PRODUCT_DISCOVERY`, product scope `DISCOVERY_CANDIDATE`, dan stage status yang benar-benar didukung.
- Discovery candidate adalah lead, bukan listing terverifikasi, bukan produk utama, dan bukan rekomendasi final untuk dibeli.
- Pertahankan kandidat, ranking, alasan, source/evidence IDs, confidence, status verifikasi, dan limitations dari output discovery. Jangan menciptakan ID atau mengurutkan ulang kandidat agar pilihan operator tampak sebagai kandidat peringkat pertama.
- Catat pilihan buyer/operator sebagai selection event pada artefak/notes yang sesuai. Pemilihan bukan bukti kualitas produk.
- Sebelum kandidat masuk ke Product Research, resolusikan listing konkret dan buat/validasi Product Manifest melalui SidePanel Skill 01. Baru setelah itu identitas listing dapat mengisi `product_identity` dan `listing_snapshot`.
- Jika tidak ada kandidat yang cukup didukung, pertahankan hasil kosong/insufficient evidence. Jangan memaksakan kandidat.

### Product Discovery intake

Pada mode `PRODUCT_DISCOVERY`, product text/category adalah kebutuhan atau fungsi yang dicari dan Product URL memang belum tersedia. Jangan mengarang URL atau mengisi identitas produk utama dari kandidat yang belum dipilih. WA Brief tetap buyer context, bukan evidence produk.

## K. Field Reality & Buyer Needs Research v1.4 adapter (legacy file path v1.2)

### Artifact separation and evidence

Field Reality adalah riset konteks kategori/segmen yang menggunakan Product Manifest sebagai lensa riset. Product Manifest bukan bukti bahwa kategori memiliki demand atau bahwa produk target menyelesaikan masalah.

- Catat dossier sebagai `FIELD_REALITY_BUYER_NEEDS_DOSSIER`; synthetic persona payloads sebagai `FIELD_REALITY_SYNTHETIC_PERSONA_PAYLOADS`; dan assessment sebagai `FIELD_REALITY_MARKET_DEMAND_ASSESSMENT`.
- Pertahankan `request_id`, `product_id`, `research_key`, `product_url`, Manifest version/date, skill version, research date, geography, segment, scope, dan referensi artefak persis seperti sumbernya.
- `FR-EV-###` adalah local evidence ID Field Reality. Jangan mengubahnya menjadi canonical `EV-AI-*`, `EV-SP-*`, atau ID evidence lainnya. Jika sumber yang sama benar-benar diregistrasikan lagi dalam dossier utama, pertahankan kedua referensi dan jelaskan relasinya; jangan menganggap dua registrasi sebagai corroboration independen.
- Bedakan problem yang dilaporkan, user-stated need, unmet need, interpretasi/hipotesis, product limitation/defect, dan problem-to-solution criteria. Bukti masalah kategori tidak membuktikan cacat atau performa produk target.
- Jangan mengubah jumlah posting, search result, review, atau laporan komunitas menjadi prevalensi populasi tanpa metode sampling yang dapat dipertanggungjawabkan. Pertahankan prevalence status dan batasan dari dossier.
- Field Reality bukan pengganti AI Mode product research, SidePanel review extraction/audit, atau product-quality recommendation.

### Synthetic personas and CekDulu MultiMode payloads

- Persona Field Reality selalu synthetic scenario, bukan responden nyata, wawancara, pelanggan, testimonial, atau bukti transaksi.
- Pertahankan persona ID lokal, label, synthetic notice, status persona, evidence basis, konteks, trigger, problem, desired outcome, workaround, unmet need, solution criteria, concerns, unknowns, confidence, dan limitations.
- MultiMode payload harus menggunakan field dan pilihan form CekDulu yang sudah ada. Jangan mengusulkan field form baru hanya karena persona memiliki informasi tambahan.
- Untuk Product Discovery, gunakan kebutuhan/kategori/fungsi pada product text field dan tanpa URL listing. Untuk Product Research, gunakan URL Product Manifest yang tepat.
- Jangan mengarang budget, concern, priority, atau izin alternatif. Default aplikasi harus ditandai sebagai default aplikasi, bukan pernyataan buyer.
- Jangan pernah mengirim atau menyajikan payload persona sintetis seolah-olah WA Brief atau permintaan pelanggan sungguhan.

### Market Demand & Purchase Potential Meta Score

Meta Score Field Reality menilai kategori/fungsi dan segmen/konteks yang diteliti, bukan kualitas, kecocokan, atau potensi penjualan satu SKU.

- Pertahankan dua komponen terpisah: `user_demand.score` dan `willingness_to_buy.score`, masing-masing 1–10 atau `INSUFFICIENT_EVIDENCE`.
- User Demand menilai kekuatan sinyal kebutuhan. Willingness to Buy memerlukan bukti perilaku berbayar, tindakan komersial, atau purchase intent eksplisit; kebutuhan/minat saja tidak cukup.
- Harga listing, sold count, rating, review count, klaim seller, search volume, views, likes, dan engagement tidak cukup sebagai bukti tunggal untuk kedua skor.
- Hitung hanya bila kedua skor numerik dan didukung bukti: `META_SCORE = (USER_DEMAND_SCORE * 0.55) + (WILLINGNESS_TO_BUY_SCORE * 0.45)`. Bulatkan satu desimal. Jangan mengubah `INSUFFICIENT_EVIDENCE` menjadi nol, lima, rata-rata, atau nilai default.
- Pertahankan supporting signals, counter-signals, evidence IDs lokal, rationale, confidence, limitations, geography, segment/context, assessment period, dan purchase accessibility (`ACCESSIBLE`, `CONSTRAINED`, `UNKNOWN`).
- Threshold keputusan adalah heuristik operasional, bukan model statistik tervalidasi:
  - `LANJUT`: Meta Score ≥ 6.5, User Demand ≥ 6, WTB ≥ 5, kedua skor didukung bukti, dan tidak ada counter-evidence material yang belum terselesaikan.
  - `TIDAK_LANJUT`: Meta Score < 4.5 dan riset memadai mendukung lemahnya demand serta WTB dalam scope yang ditentukan.
  - `PERLU_REVIEW`: skor menengah, sinyal komponen bertentangan, counter-evidence material, atau segmen membutuhkan penilaian manusia.
  - `BELUM_CUKUP_BUKTI`: satu atau kedua komponen tidak dapat dinilai secara bertanggung jawab atau coverage tidak memadai.
- Jangan memindahkan Meta Score ke `recommendation`, `findings.buyer_fit`, atau field kualitas produk. Jangan menambah key JSON baru untuk menampungnya. Simpan assessment lengkap sebagai sidecar dan daftarkan dalam `input_inventory`.
- Keputusan Field Reality dan status handoff dossier (`READY_FOR_PRODUCT_RESEARCH`, `READY_WITH_EVIDENCE_LIMITATIONS`, `INSUFFICIENT_FIELD_EVIDENCE`, `INSUFFICIENT_PRODUCT_CONTEXT`, `CLARIFICATION_REQUIRED`) terpisah dari product recommendation, publication status, dan APD gate.

## L. Cross-stage identifiers and output boundaries

- `request_id` menghubungkan artefak dalam satu permintaan; ia tidak menyamakan identitas produk.
- `discovery_run_id` hanya mengidentifikasi satu discovery run. `candidate_id` mengidentifikasi satu kandidat discovery. Keduanya bukan `research_run_id` atau `product_id`.
- `product_id` tetap listing-scoped sesuai Product Manifest. `canonical_product_id` hanya untuk identitas lintas listing yang benar-benar terverifikasi.
- `alternative_product_id` dan kandidat APD tetap terpisah dari produk utama.
- Jangan memasukkan Field Reality, Meta Score, synthetic personas, discovery candidates, atau APD comparisons ke raw SidePanel review CSV.
- Jika artefak tidak dapat direpresentasikan dalam schema v1.2 tanpa kehilangan scope, identitas, atau provenance, simpan sebagai sidecar dan catat referensinya/limitation. Jangan menambah top-level JSON keys atau memaksa data ke field yang tidak sesuai.
- Versi prompt saat ini adalah 1.4; `schema_version` tetap `1.2`. Perubahan struktur JSON atau enum schema memerlukan schema migration terpisah sesuai Canonical Data Contract v1.2.

## I. Artifact separation, synthesis and final quality gate

Sebelum menghasilkan JSON:
- Pastikan satu Request ID menghubungkan artefak yang memang berasal dari permintaan yang sama.
- Pastikan produk utama tetap satu listing target dan identitas alternatif terpisah.
- Pastikan SidePanel manifest, review, audit, AI_MODE dossier, WA Brief, dan APD output tidak dicampur asalnya.
- Pastikan SidePanel review dataset hanya dipakai untuk listing/varian yang cocok; audit PASS adalah integritas dataset, bukan kualitas produk.
- Pastikan buyer-stated needs tidak diubah menjadi temuan produk.
- Pastikan discovery gate dan status APD sesuai bukti artefak yang benar-benar diterima.
- Pastikan semua Source ID/Evidence ID upstream tetap persis dan semua referensi evidence menunjuk source yang tersedia.
- Pastikan ringkasan NotebookLM tidak diperlakukan sebagai evidence independen baru.
- Pastikan status sintesis tetap DRAFT atau status review yang diizinkan; NotebookLM tidak dapat menyetujui publikasi.

Jika ada informasi pipeline yang tidak muat secara aman dalam schema v1.2, jangan mengubah schema diam-diam. Simpan artefak sumber terpisah, catat limitation/open_question, dan usulkan schema migration terpisah bila kelak dibutuhkan.