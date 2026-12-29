# CEKDULU PUBLISHING CONTENT CONTRACT v1.2

**Contract ID:** `CEKDULU-PUBLISH-001`  
**Version:** `1.2`  
**Status:** Normative for Publishing Layer output  
**Applies to:** CekDulu Publishing Skill, editorial drafts, WordPress reference hub  
**Upstream data:** Canonical Data Contract v1.4; NotebookLM JSON Schema v1.2

---

## 1. PURPOSE

Dokumen ini menetapkan kontrak konten antara hasil riset terstruktur dan artikel human-readable CekDulu.

Kontrak ini mengatur:
- artefak input yang dapat digunakan;
- batas transformasi dari data riset menjadi narasi;
- struktur output editorial dan metadata WordPress;
- provenance dan claim-to-evidence traceability;
- pemisahan konten publik dari catatan internal editor;
- status draft dan syarat human review.

Dokumen ini adalah kontrak editorial. Ia tidak menggantikan Canonical Data Contract (CDC) v1.3 dan tidak mengubah NotebookLM JSON Schema v1.2.

## 2. AUTHORITY AND PRECEDENCE

Urutan otoritas:

1. **Canonical Data Contract v1.4** — otoritas untuk identitas, ID, provenance, enum, evidence, dan interoperabilitas.
2. **NotebookLM Synthesis JSON Schema v1.2** — struktur data sintetis yang diterima; tidak boleh diperluas diam-diam.
3. **Upstream research artifacts** — sumber detail, bukti, dan konteks dengan scope sesuai asalnya.
4. **Publishing Content Contract v1.1** — kontrak struktur dan bentuk artikel.
5. **Editorial Quality Guidelines v1.1** — standar bahasa, transparansi, dan kualitas penyajian.
6. **Publishing Skill v1.1** — instruksi eksekusi yang harus mengikuti semua dokumen di atas.

Jika terjadi konflik data, pertahankan nilai sumber, jelaskan konflik, dan eskalasi ke editor. Jangan menyelesaikan konflik identitas atau fakta hanya melalui gaya penulisan.

## 3. INPUT ARTIFACT CONTRACT

### 3.1 Primary inputs

| Artifact | Role | Minimum checks |
|---|---|---|
| NotebookLM Synthesis JSON | Structured synthesis record | Parseable JSON; `schema_version=1.2`; valid main product identity; inspect publication status, sources, evidence, findings, conflicts, open questions, recommendation |
| Master Prompt 4.2 dossier / six handoff documents | Detailed research and audit context | Product scope, Source Registry, Evidence Ledger, Findings, Buyer Decision Profile, metadata and handoff |
| Product Manifest | Listing identity and seller/listing claims | Preserve product_id, research_key, product_name, product_url, shop_name, variant, manifest version and snapshot date where available |

The JSON is the structured synthesis artifact, not the only possible editorial source. Detailed source artifacts may provide additional context, but they must not contradict or silently overwrite the JSON. Any material discrepancy must be listed for human review.

### 3.2 Optional or conditional inputs

| Artifact | Permitted use | Boundary |
|---|---|---|
| SidePanel review export/raw text | User-reported experience from the captured marketplace sample | Listing/variant/collection scope; not the entire review population |
| SidePanel audit and provenance metadata | Sample, extraction, duplicate, coverage and traceability limitations | Audit PASS is not product validation |
| Field Reality dossier and local evidence register | Category/segment problems, needs, workarounds and context | Not proof of target SKU performance |
| Synthetic persona payloads | Internal scenario illustration or reader-use-case framing only when clearly labeled | Never present as real respondents, buyers, testimonial or quote |
| Market Demand & Purchase Potential assessment | Optional category/segment market context | Do not turn Meta Score into SKU quality score, product recommendation or sales forecast |
| Alternative Product Discovery v2.3 | Candidate-specific alternatives and buyer-fit comparison | Only when gate authorizes it and full APD output is supplied; keep identities/evidence separate |
| Manufacturer manuals/datasheets, regulatory and independent sources | Specific claims within source scope | Preserve source identity, model/variant, version/date, access and limitations |
| Affiliate link metadata | Link placement and disclosure | Eligibility, destination and attribution must be verified separately |

### 3.2.1 Synthetic scenario and simulated APD handling

Field Reality Package B dapat menyertakan synthetic persona payload. Perlakukan sebagai **scenario context**, bukan riset primer tentang pelanggan nyata.

1. Pastikan synthetic notice, `synthetic_scenario_id`, `persona_id`, `persona_status`, `evidence_basis`, dan `field_provenance` tersedia. Jika tidak lengkap, tandai payload tidak valid/tidak lengkap dan jangan menurunkan buyer claim darinya.
2. `request_id` tetap null untuk synthetic scenario. Jangan menyamakan persona_id atau synthetic_scenario_id dengan Request ID, Source ID, atau Evidence ID.
3. `willing_to_consider_alternatives` dalam payload sintetis bukan buyer permission. Canonical APD buyer gate tetap `PERMISSION_UNKNOWN`.
4. Simulated APD hanya boleh berjalan ketika operator memberi `SIMULATION_DISCOVERY_AUTHORIZATION: YES` secara terpisah dan APD mencatat `RUN_SIMULATED_ALTERNATIVE_PRODUCT_DISCOVERY` pada simulation execution gate.
5. Hasil synthetic diberi label `SCENARIO_FIT_ASSESSMENT` atau `SIMULATED SCENARIO FIT`; tidak boleh dijadikan rekomendasi personal, pernyataan buyer-stated, atau bukti willingness to buy.
6. Detail persona dan gate disimpan sebagai metadata/sidecar internal. Jangan mempublikasikan payload, ID lokal, atau anekdot yang seolah berasal dari orang nyata.

Aturan publikasi: skenario boleh disebut hanya sebagai contoh ilustratif yang secara eksplisit diberi label sintetis/hipotetis dan benar-benar membantu menjelaskan konteks. Jangan menampilkan kutipan, testimoni, profil individu, jumlah persona, atau cerita pembelian yang tidak nyata. Fakta produk dan keputusan editorial harus tetap bersumber dari bukti produk yang sesuai scope.

### 3.3 Required inventory

Publishing Layer should maintain an internal inventory of inputs actually received. Use original filenames or references when available. Do not invent artifact paths, versions, or stage completion.

For every artifact, distinguish:
- provided / not provided;
- complete / partial / unreadable / not applicable;
- main product / alternative / discovery candidate / category context / pipeline-level scope;
- upstream stage actually run or not run, when known.

Do not add these internal inventory fields to NotebookLM JSON.

## 4. DATA TRANSFORMATION RULES

### 4.1 Source-to-article mapping

| Structured data | Editorial use | Required treatment |
|---|---|---|
| `product_identity` | Product name, brand, model, listing target | Keep listing identity separate from canonical identity |
| `listing_snapshot` | Listing details and seller claims | Mark seller/listing statements as claims; show snapshot date for time-sensitive values |
| `sources` | Source notes and citations | Preserve title, publisher/platform, URL, date, access status, scope |
| `evidence` | Claim support and evidence map | Preserve evidence ID, source ID, claim, locator, verification status and limitations |
| `findings.product_utility` | Practical functions/uses | Describe conditions and evidence basis |
| `findings.strengths` | Supported strengths | Do not overgeneralize beyond product/variant/scope |
| `findings.risks_and_limitations` | Weaknesses, risks and trade-offs | Preserve severity and limitations without exaggeration |
| `findings.buyer_fit` | Suitable / unsuitable conditions | Make fit conditional on stated needs and context |
| `findings.root_cause_assessments` | Problem explanations | Preserve hypothesis vs confirmed cause distinction |
| `findings.verified_wins` | Verified positive outcomes | Do not convert to universal guarantees |
| `product_value_problem_solving_intelligence` | Capability → need/problem → practical value | Keep user problems distinct from product defects |
| `solutions` | Maintenance, troubleshooting, repair or workaround context | Preserve source, implementation method, verification and safety |
| `recommendation` | Buying verdict | Translate to conditional editorial guidance; do not claim independent certification |
| `conflicts` | Conflicting evidence | Explain unresolved disagreement or exclude a conclusion pending review |
| `open_questions` | Research gaps and unknowns | State when they materially affect the buyer decision |
| APD sidecar | Alternative profiles and comparisons | Candidate-specific evidence and identity remain separate |
| Field Reality sidecar | Category/user problem context | Never use to prove target SKU quality |

### 4.2 Evidence language mapping

Use language proportional to the upstream verification status:

| Upstream status / class | Permitted editorial language examples | Avoid |
|---|---|---|
| `MANUFACTURER_CONFIRMED` | “Dokumen resmi produsen mencantumkan…” | “Terbukti paling unggul…” |
| `MANUFACTURER_CLAIM` | “Produsen mengklaim…” | “Produk terbukti…” |
| `SELLER_CLAIM` | “Pada listing, penjual mencantumkan…” | “Spesifikasi resminya adalah…” |
| `INDEPENDENTLY_TESTED` | “Dalam pengujian [metode/sumber]…” | Menggeneralisasi hasil di luar kondisi uji |
| `MULTI_SOURCE_CORROBORATED` | “Informasi ini didukung oleh beberapa sumber independen…” | Menghitung salinan konten sebagai sumber independen |
| `USER_REPORTED` | “Sejumlah ulasan yang dianalisis melaporkan…” | “Semua pengguna mengalami…” |
| `HYPOTHESIS` | “Salah satu kemungkinan…” / “Belum dapat dipastikan…” | Menyatakan sebab sebagai fakta |
| `CONFLICTING` | “Sumber yang diperiksa memberikan informasi berbeda…” | Memilih salah satu tanpa penjelasan |
| `UNVERIFIED` / `NOT_AVAILABLE` | “Belum dapat diverifikasi dari sumber yang tersedia.” | Mengisi detail dengan tebakan |

Editorial wording does not change the original verification status. Keep upstream values in the internal evidence map.

### 4.3 Source and evidence linkage

- Every material factual claim must have an internal evidence reference.
- Each evidence record must resolve to its source record under the upstream contract.
- Preserve upstream IDs exactly. Never reallocate `SRC-*`, `EV-*`, `FR-EV-*`, `CAP-AI-*`, `NEED-AI-*`, `UP-AI-*`, `PRB-AI-*`, `MAP-AI-*`, or `VAL-AI-*`.
- Use evidence IDs in the internal claim map. Public citations should link to the actual source URL where available.
- If a source URL is missing, do not create one. Mark the source as internal/unlinked in editor notes.
- If source access is only snippet/partial, disclose the limitation where it affects interpretation.
- Do not treat NotebookLM synthesis summaries as independent evidence.

## 5. CONTENT PACKAGE — REQUIRED OUTPUT SHAPE

Publishing Layer returns one editorial package with six parts.

### 5.1 Part A — Editorial metadata

| Field | Requirement |
|---|---|
| `article_title` | Accurate human-readable H1; identify product/model only when known |
| `seo_title` | Search-friendly, factual and non-sensational |
| `slug` | Lowercase, concise, stable, hyphen-separated; omit unsupported model tokens |
| `meta_description` | Clear summary of the decision value; no exaggerated promise |
| `focus_keyphrase` | Main phrase grounded in product/category and reader intent |
| `related_keyphrases` | Relevant variants; avoid keyword stuffing |
| `excerpt` | Short article summary for archive/card display |
| `suggested_category` | Existing or sensible editorial category; flag if taxonomy is unknown |
| `suggested_tags` | Relevant descriptive tags, not a large generic list |
| `article_angle` | Main reader question/decision problem addressed |
| `draft_status` | `READY_FOR_EDITORIAL_REVIEW`, `LIMITED_DRAFT`, or `BLOCKED_PENDING_IDENTITY_REVIEW` |

### 5.2 Part B — Internal editorial summary

Short summary for the editor: central conclusion, strongest evidence, biggest uncertainty, and decisions requiring review. This is not published.

### 5.3 Part C — WordPress-ready article

The article should use the following architecture. Include only sections with evidence or genuine explanatory value; do not create empty filler sections.

1. **Opening / reader question:** identify the decision problem and why it matters.
2. **Quick verdict:** a brief conditional answer, with the main caveat immediately visible.
3. **Product identity and listing context:** exact product/listing/model/variant scope; time-sensitive snapshot information is dated.
4. **Features and practical meaning:** explain what a feature may do in real use, separating claimed capability from demonstrated outcome.
5. **Reality check:** compare important manufacturer/seller claims with independent evidence and user-reported experience.
6. **User experience and review patterns:** explain the sample inspected, recurring themes only when justified, counterexamples and sampling limits.
7. **Strengths and weaknesses:** explain why each matters, not merely list adjectives.
8. **Problem-solution fit:** relate capabilities to actual user needs/problems; distinguish unresolved needs from product defects.
9. **Risks, maintenance and ownership considerations:** only supported information; no unsafe DIY instructions.
10. **Who may find it suitable / not suitable:** conditional fit and relevant use conditions.
11. **Alternatives:** only qualified APD candidates when authorized and supplied; otherwise state that no APD comparison was made when relevant.
12. **Buying checklist:** verifiable things the reader should check before purchase.
13. **Final verdict:** balanced and conditional, including who should keep considering it and who should compare other options.
14. **Methodology and limitations:** what was examined, what was not, scope and date where known.
15. **Sources:** accessible and relevant sources used in the article.
16. **Affiliate disclosure:** include only when an affiliate link or affiliate relationship is actually present and verified.

Not every article needs all 16 headings. Do not imply a test, price comparison, alternative search, or complete review audit when it was not done.

### 5.4 Part D — Claim-to-evidence editorial map

Required internal table:

| Article section / factual claim | Evidence ID(s) | Source ID(s) | Verification class/status | Product/variant scope | Limitation or counter-evidence |
|---|---|---|---|---|---|

The map should cover every material conclusion and high-impact fact. One source may support multiple evidence records; do not duplicate the source as independent corroboration.

### 5.5 Part E — Editor-only notes

Keep out of published copy:
- identity or source conflicts;
- missing/partial artifacts;
- unsupported sections omitted;
- unresolved open questions;
- required source/link/date checks;
- APD gate and candidate verification state;
- affiliate link/eligibility/disclosure checks;
- privacy review;
- statements that need human approval.

### 5.6 Part F — Final checklist

Return pass / fail / not applicable for the checks in Editorial Quality Guidelines. Any material fail must be reflected in draft_status.

## 6. WORDPRESS AND PRESENTATION REQUIREMENTS

- Output article body in clean Markdown compatible with copy/paste into WordPress.
- Use one H1 title only; use H2 for major sections and H3 for subsections.
- Use tables only when they make a comparison or specification easier to understand.
- Avoid overly wide tables and avoid placing long paragraphs inside table cells.
- Use descriptive link labels; do not use “klik di sini” as the only link text.
- Do not output Gutenberg block serialization, custom HTML, shortcode, schema markup, or theme-specific markup unless explicitly requested and confirmed by the receiving implementation.
- Keep internal QA tables and notes visibly outside the article body.
- Keep paragraph lengths readable on mobile.
- Use a table of contents only for sufficiently long articles and only if useful.

## 7. PRIVACY, AFFILIATE AND TRUST REQUIREMENTS

### 7.1 Privacy
- Do not publish Request ID, customer phone numbers, names, private chat content, account identifiers, reviewer usernames, or other personal data.
- Do not reproduce private WA Briefs or synthetic personas as if they were public buyer stories.
- Do not identify an individual from marketplace or social content.

### 7.2 Affiliate
- Affiliate links are optional.
- Recommendation and article angle must be independent of commission.
- Do not invent affiliate links, commission rates, eligibility, attribution, or availability.
- If an affiliate link is included, clearly disclose the relationship near the link or in a visible disclosure section according to the site's editorial/legal review.
- A link is not proof that a product is suitable or that its listing is authentic.

### 7.3 Reader trust
- Do not hide negative findings or unresolved material conflicts.
- Distinguish evidence limitations from product defects.
- Do not present sponsored or affiliate content as independent testing.
- Never use “independent” as a blanket label if the underlying sources, process, or commercial relationship do not support it.

### 7.4 Synthetic scenario and simulated discovery publication rules

For public WordPress content:
- Do not say “pembeli menginginkan”, “pelanggan mengalami”, “responden menyatakan”, or similar language based solely on synthetic persona payloads.
- Do not publish fabricated quotes or first-person anecdotes from personas.
- Do not use synthetic persona counts or synthetic willingness fields to support User Demand, Willingness to Buy, conversion, or purchase-intent claims.
- If a hypothetical scenario is editorially useful, label it explicitly as an illustrative synthetic scenario; do not attribute it to an actual person. Keep it separate from the product evidence map.
- A simulated APD comparison may not be described as a verified alternative recommendation for an actual buyer. If mentioned publicly at all, disclose that it is a scenario-based comparison and retain the candidate-level evidence and limitations.
- When the article's main verdict depends on real buyer requirements, and no real WA Brief exists, state the limitation; do not substitute the synthetic persona as an actual buyer.

## 8. DRAFT STATUS AND PUBLICATION BOUNDARY

Publishing Layer uses editorial draft statuses only:

- `READY_FOR_EDITORIAL_REVIEW`: draft is coherent and traceable enough for human review; not approved.
- `LIMITED_DRAFT`: a usable partial article exists, but limitations or missing evidence materially constrain it.
- `BLOCKED_PENDING_IDENTITY_REVIEW`: target identity cannot safely be established.

These are not CDC publication-status enums and must not be written into NotebookLM JSON. Publishing Layer cannot set `APPROVED`, `PUBLISHED`, or `ARCHIVED`.



## 9. VERSIONING

- v1.2 aligns the editorial output contract and adds the real/synthetic Product Discovery selection handoff with Master Prompt 4.2, APD 2.3, NotebookLM Prompt 1.6, and synthetic-scenario provenance rules.
- This release is additive and downstream: no upstream JSON key, enum, stable artifact_type, Source ID, Evidence ID, or schema migration is introduced. NotebookLM JSON Schema remains v1.2 and CDC remains v1.4. Filename v1.1 is retained as a legacy path.
- Future changes to the NotebookLM JSON shape require a separate schema/CDC migration and are outside the authority of this contract.

**Contract principle:** Every important sentence must have a defensible basis, and every important limitation must remain visible.

## 10. ROUTE-AWARE PRODUCT DISCOVERY HANDOFF — v1.2

### 10.1 Real-buyer Product Discovery

The original Product Discovery WA Brief remains immutable and retains `product_url: null`. Publishing requires:
- a BNBPD Discovery Dossier;
- a separate selection event identifying the chosen `candidate_id`;
- a Product Manifest for the concrete selected listing;
- a Master Prompt 4.2 dossier that matches the selected Manifest;
- a valid NotebookLM JSON synthesis for that same main product.

The selection event is not product evidence. A BNBPD candidate lead is not an evaluated product or recommendation until the listing is resolved and main-product research is complete.

### 10.2 Field Reality synthetic Product Discovery

A Package B persona in Product Discovery mode must pass through the BNBPD synthetic adapter. Preserve the synthetic notice, persona provenance, `request_id: null`, and scenario labels. After candidate selection, require a new listing-scoped Product Manifest and Master Prompt 4.2 synthetic research before drafting a product-specific article.

### 10.3 APD and optional SidePanel evidence

APD v2.3 is included only when the real-buyer or simulation gate permits it and the complete APD sidecar is supplied. Do not create alternatives from BNBPD shortlist memory or competitors mentioned in the main dossier.

SidePanel Skills 02–04 (review extraction, audit, export) are optional supplementary artifacts. Their absence must be recorded; never infer completed collection or audit.

### 10.4 Schema boundary

This contract does not change NotebookLM JSON Schema v1.2, CDC identifiers, enums, or stable artifact types. Preserve route/selection details in existing source artifacts, editor inventory, and sidecar references. Do not add top-level JSON keys.
