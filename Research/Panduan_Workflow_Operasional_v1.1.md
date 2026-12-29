# PANDUAN WORKFLOW OPERASIONAL CEKDULU v1.1

**Status:** Current operational guide  
**Applies to:** Real Product Research, real Product Discovery, and Field Reality synthetic-persona routes  
**Market:** Indonesia-first  
**Authority:** Canonical Data Contract v1.4  
**Last aligned modules:** Master Prompt 4.2; Field Reality internal v1.6; BNBPD internal v1.1; APD v2.3; NotebookLM Prompt 1.6 / JSON Schema 1.2; Publishing internal v1.2

---

## 1. Tujuan dan aturan dasar

Panduan ini menjelaskan urutan kerja praktis CekDulu. Pilih satu entry route terlebih dahulu. Jangan memaksa semua permintaan melalui urutan yang sama.

Aturan utama:

1. **Product Research** dimulai dari satu produk/listing yang sudah ditentukan.
2. **Product Discovery** dimulai dari kebutuhan/kategori; Product URL belum tersedia.
3. **Field Reality Package B** berisi persona sintetis. Persona tidak boleh diperlakukan sebagai pelanggan nyata.
4. Product Manifest dari SidePanel Skill 01 adalah identitas satu listing, bukan bukti kualitas produk.
5. SidePanel Skills 02–04 (review extraction, audit, export) bersifat opsional. Skill 01 tetap menjadi langkah identitas listing untuk riset produk spesifik.
6. APD adalah modul kondisional setelah riset produk utama, bukan tahap wajib.
7. NotebookLM menyintesis artefak yang benar-benar diberikan. Ia tidak boleh mengarang tahap, bukti, izin, atau ID yang hilang.
8. Publishing menghasilkan draft. Persetujuan editor manusia tetap diperlukan sebelum WordPress.

---

## 2. Dokumen dan skill yang digunakan

| Tahap | File repository | Versi operasional |
|---|---|---|
| Kontrak lintas sistem | `Research/Canonical_Data_Contract_v1.0.md` | CDC 1.4 |
| Product Profiler | `Research/SidePanel/01-shopee-product-profiler.md` | SidePanel Skill 01 |
| Review Extractor | `Research/SidePanel/02-shopee-review-extractor.md` | Opsional |
| Review Auditor | `Research/SidePanel/03-shopee-review-auditor.md` | Opsional |
| Review Exporter | `Research/SidePanel/04-shopee-review-exporter.md` | Opsional |
| Field Reality | `Research/ModeAI/Field_Reality_Buyer_Needs_Research_v1.2.md` | Internal 1.6 |
| Buyer-Need-Based Product Discovery | `Research/ModeAI/Buyer_Need_Based_Product_Discovery_v1.0.md` | Internal 1.1 |
| Main product research | `Research/ModeAI/ModeAI_Master_Prompt_4.2_Product_Value_Intelligence.md` | Master Prompt 4.2 |
| Alternative Product Discovery | `Research/ModeAI/Alternative_Product_Discovery_Prompt_v2.3.md` | APD 2.3 |
| NotebookLM synthesis | `Research/NotebookLM/NotebookLM_Synthesis_Prompt_v1.2.md` | Prompt 1.6 / Schema 1.2 |
| Publishing | `Research/Publishing/CekDulu_Publishing_Skill_v1.1.md` | Internal 1.2 |
| Publishing content contract | `Research/Publishing/CekDulu_Publishing_Content_Contract_v1.1.md` | Internal 1.2 |
| Editorial quality | `Research/Publishing/Editorial_Quality_Guidelines_v1.1.md` | Internal 1.2 |

Nama file yang masih memakai versi lama dipertahankan sebagai legacy path agar referensi repository tidak rusak. Gunakan versi internal yang tercantum di tabel, bukan menebak versi dari nama file.

---

## 3. Pilih entry route

<escape> </escape>

| Route | Input awal | Tahap pertama | Kapan menjadi riset produk utama? |
|---|---|---|---|
| A. Real Product Research | WA Brief asli, mode Product Research, Product URL tersedia | Product Profiler | Setelah Manifest cocok dengan WA Brief |
| B. Real Product Discovery | WA Brief asli, mode Product Discovery, Product URL null | BNBPD | Setelah satu kandidat dipilih dan listing-nya memiliki Manifest |
| C. Field Reality synthetic | Product Manifest + Field Reality | Field Reality → pilih satu Package B persona | Bergantung pada mode persona: Product Research atau Product Discovery |

Jangan gabungkan WA Brief pelanggan nyata dan persona sintetis dalam satu eksekusi.

---

## 4. Route A — WA Brief nyata: Product Research

### Langkah 1 — Validasi WA Brief

Pastikan mode adalah `PRODUCT_RESEARCH` dan Product URL tersedia. Pertahankan Request ID dan seluruh jawaban pembeli apa adanya.

### Langkah 2 — Jalankan Product Profiler

Gunakan `01-shopee-product-profiler.md` pada listing yang ditunjuk. Simpan Product Manifest lengkap.

Periksa bahwa:
- Product URL pada WA Brief dan Product Manifest cocok;
- listing dan varian target cukup jelas;
- Product ID dan Research Key dipertahankan dari Manifest;
- klaim penjual tidak diperlakukan sebagai fakta independen.

Jika identitas listing tidak cocok, hentikan atribusi spesifik produk sampai konflik diselesaikan.

### Langkah 3 — (Opsional) Ekstraksi review SidePanel

Jika data review berguna dan dapat diakses, jalankan:
1. Skill 02 untuk ekstraksi;
2. Skill 03 untuk audit;
3. Skill 04 untuk ekspor.

Simpan seluruh output. Jika tidak dijalankan, catat `NOT_RUN` atau `NOT_APPLICABLE`; jangan mengarang status audit, jumlah review, atau Evidence Mapping.

### Langkah 4 — (Opsional) Field Reality

Jalankan Field Reality bila perlu memahami masalah kategori, user needs, workaround, unmet needs, segmen, dan kriteria solusi.

Gunakan Package A sebagai konteks kategori. Package B adalah skenario persona sintetis. Package C adalah source package. Jangan mengganti WA Brief pelanggan dengan Package B.

### Langkah 5 — Jalankan Master Prompt 4.2

Input inti:
- WA Brief asli;
- Product Manifest.

Tambahkan Package A atau SidePanel review artifacts hanya jika tersedia. Master Prompt tetap wajib melakukan riset dan verifikasi independen.

### Langkah 6 — Putuskan APD

APD hanya dapat berjalan setelah main research memadai, ada rationale berbasis evidence, dan `willing_to_consider_alternatives: YES`.

- `YES`: periksa relevansi; jalankan hanya bila memang dibutuhkan.
- `NO`: `NOT_AUTHORIZED_BY_BUYER`; jangan mencari alternatif.
- `UNKNOWN`/kosong: `PERMISSION_UNKNOWN`; jangan mencari alternatif.

### Langkah 7 — NotebookLM dan Publishing

Lanjutkan ke Bagian 7 dan 8.

---

## 5. Route B — WA Brief nyata: Product Discovery

### Langkah 1 — Pertahankan intake asli

Pastikan mode adalah `PRODUCT_DISCOVERY`. Product URL harus tetap null. `product_or_category` berisi kebutuhan atau kategori yang dicari.

Jangan membuat Product Manifest sebelum ada listing konkret yang dipilih dan diperiksa.

### Langkah 2 — Jalankan BNBPD v1.1

Gunakan satu WA Brief asli. Jalankan Buyer-Need-Based Product Discovery untuk:
- menyusun Buyer Requirements Matrix;
- memisahkan hard constraints, preferences, deal-breakers, dan unknowns;
- menemukan kandidat;
- memverifikasi identitas kandidat dan URL yang tersedia;
- menampilkan evidence, confidence, trade-offs, dan limitations.

BNBPD menghasilkan discovery leads, bukan hasil uji produk utama.

### Langkah 3 — Pilih satu kandidat

Buyer/operator mencatat selection event terpisah yang minimal mengidentifikasi:
- `candidate_id` yang dipilih;
- status pemilihan `SELECTED`;
- listing URL yang dipilih;
- alasan/tanggal/pihak pemilih bila tersedia.

Jangan mengubah atau menulis ulang WA Brief asli untuk menambahkan Product URL.

### Langkah 4 — Buat Product Manifest untuk listing terpilih

Jalankan SidePanel Skill 01 pada listing yang dipilih. Pastikan candidate, selected listing, Product Manifest, dan varian target merujuk pada objek yang sama.

Jika berbeda, hentikan dengan identity conflict. Jangan menggunakan Manifest produk lain sebagai pengganti.

### Langkah 5 — (Opsional) Field Reality dan review evidence

Field Reality dapat dijalankan setelah listing terpilih tersedia. SidePanel Skills 02–04 tetap opsional.

### Langkah 6 — Jalankan Master Prompt 4.2 dengan adapter Product Discovery

Berikan:
- WA Brief Product Discovery asli dengan Product URL tetap null;
- BNBPD Discovery Dossier;
- selection event/reference;
- Product Manifest listing terpilih;
- Field Reality Package A atau review artifacts bila tersedia.

Gunakan adapter `2.5.2 Real Product Discovery — selected-main-product adapter` di Master Prompt 4.2. Jangan mengubah mode atau menyisipkan URL ke WA Brief.

### Langkah 7 — Putuskan APD

APD boleh dipertimbangkan hanya setelah riset produk utama memadai. Input APD harus berisi WA Brief asli dan selected-main-product reference terpisah. Izin tetap berasal dari WA Brief asli:
- YES: cek rationale;
- NO: jangan jalankan;
- UNKNOWN: jangan jalankan.

### Langkah 8 — NotebookLM dan Publishing

Daftarkan BNBPD dossier dan selection reference. Candidate leads yang tidak dipilih tetap discovery candidates dan tidak boleh dimasukkan sebagai identitas produk utama.

---

## 6. Route C — Field Reality synthetic personas

### Langkah 1 — Buat Product Manifest research lens

Jalankan Product Profiler untuk listing yang menjadi lensa awal riset Field Reality. Manifest ini tidak otomatis menjadi produk terpilih untuk setiap persona Product Discovery.

### Langkah 2 — Jalankan Field Reality internal 1.6

Berikan Product Manifest. Periksa Dossier dan Package A/B/C yang dihasilkan.

Dari Package B, pilih **tepat satu persona** per eksekusi downstream. Jangan menggabungkan beberapa persona dan jangan mengubah `mode`.

### Langkah 3 — Routing berdasarkan mode Package B

**A. Persona Product Research**

Validasi:
- `wa_brief.mode: Product Research`;
- `product_url` cocok persis dengan Product Manifest;
- `product_or_category: null`;
- Request ID tetap null dan synthetic notice/provenance lengkap.

Jalankan Master Prompt 4.2 menggunakan adapter Synthetic WA Brief / Package B di §2.5.1.

APD simulasi hanya bila:
- main research memadai;
- rationale berbasis evidence;
- operator memberi instruksi terpisah `SIMULATION_DISCOVERY_AUTHORIZATION: YES`.

Canonical buyer permission tetap `PERMISSION_UNKNOWN`. Field `willing_to_consider_alternatives` persona bukan izin buyer.

**B. Persona Product Discovery**

Validasi:
- `wa_brief.mode: Product Discovery`;
- `product_url: null`;
- `product_or_category` terisi;
- request_id null, synthetic notice dan provenance lengkap.

Jalankan BNBPD v1.1 menggunakan adapter synthetic Package B. Product Manifest dari Field Reality awal hanya research lens, bukan produk terpilih.

Setelah satu kandidat dipilih, buat/validasi Product Manifest baru untuk listing yang dipilih. Lanjutkan ke Master Prompt 4.2 melalui adapter §2.5.3 Synthetic Product Discovery — post-selection adapter.

Persona Product Discovery tidak boleh dikirim langsung ke APD. Simulasi APD berikutnya memerlukan konteks Product Research sintetis yang terpisah dan tervalidasi serta otorisasi operator YES.

### Langkah 4 — Pertahankan batas synthetic

- Jangan membuat Request ID produksi.
- Jangan menyebut persona sebagai pelanggan, responden, reviewer, atau pembeli nyata.
- Jangan mengubah scenario fit menjadi buyer fit aktual, testimonial, atau purchase intent.
- Pertahankan `synthetic_scenario_id`, `persona_id`, `persona_status`, `evidence_basis`, `field_provenance`, dan local IDs.
- Jangan mengubah FR-EV IDs menjadi canonical Source/Evidence IDs.

---

## 7. NotebookLM Synthesis Prompt 1.6

Gunakan satu notebook untuk satu main product/listing utama yang identitasnya sudah diresolusikan. Ikuti audit input di NotebookLM Prompt 1.6.

Sumber yang dapat disertakan sesuai route dan ketersediaan:
- WA Brief asli atau satu Package B persona sintetis (tidak dicampur);
- Product Manifest main product;
- BNBPD Discovery Dossier dan selection reference bila Route B/C digunakan;
- Master Prompt 4.2 dossier dan handoff documents;
- Field Reality dossier, Package A/B/C yang benar-benar digunakan;
- SidePanel review export/audit jika tersedia;
- APD v2.3 output jika gate benar-benar mengizinkan dan modul sudah dijalankan;
- dokumen produsen, regulatory, manual, atau independent research yang benar-benar diperiksa.

Aturan:
1. Schema tetap `1.2`; prompt version adalah `1.6`.
2. Jangan menambah top-level JSON keys.
3. Gunakan stable artifact types yang ditetapkan CDC v1.4. Catat versi modul aktual di notes/metadata.
4. Pertahankan source/evidence IDs upstream; jangan mengarang ID.
5. Simpan APD sebagai sidecar terpisah dan pertahankan scope alternatif.
6. Candidate BNBPD tidak mengisi `product_identity` sebelum dipilih, listing-nya diverifikasi, dan Master Prompt 4.2 selesai.
7. Untuk Route B, WA Brief Product Discovery tetap Product URL null; selection event menjadi referensi terpisah.
8. Untuk Route C, pertahankan synthetic notice dan skenario provenance; jangan mengeklaim buyer permission.
9. Catat optional stage yang tidak dijalankan sebagai `NOT_RUN` / `NOT_APPLICABLE`.
10. Jika identitas, provenance, izin, atau referensi tidak dapat direkonsiliasi, gunakan status review yang sesuai dan jangan memaksakan kesimpulan.

---

## 8. Publishing dan publikasi

Sebelum menjalankan Publishing Skill internal 1.2, pastikan:
- NotebookLM JSON valid terhadap Schema v1.2;
- main product identity dan listing scope jelas;
- Master Prompt dossier tersedia dan cocok dengan Manifest;
- BNBPD selection event tersedia bila berasal dari Product Discovery;
- APD hanya ditampilkan bila benar-benar dijalankan dan diizinkan;
- synthetic persona tidak ditampilkan sebagai kisah pelanggan;
- bukti, kontra-bukti, unknowns, dan limitations tetap terlihat.

BNBPD Discovery Dossier saja tidak cukup untuk artikel review produk spesifik. Artikel kategori/need guide boleh dibuat bila scope-nya jelas dan setiap klaim didukung sumber.

Publishing menghasilkan draft editorial. Editor manusia memeriksa klaim, tautan, harga, disclosure, privasi, SEO, dan seluruh keterbatasan sebelum publikasi WordPress.

---

## 9. Troubleshooting singkat

| Kondisi | Tindakan |
|---|---|
| Product Discovery payload dikirim ke APD | Stop. Route ke BNBPD; jangan mengubah mode payload |
| WA Brief Product Discovery tidak memiliki URL | Kondisi normal. Jalankan BNBPD; setelah seleksi gunakan selection reference terpisah |
| Manifest tidak cocok dengan WA Brief / selection reference | Stop riset produk-spesifik; selesaikan identity conflict |
| Budget di WA Brief, BNBPD, atau catatan operator bertentangan | Catat `INPUT_BUDGET_CONFLICT`; jangan melonggarkan hard ceiling diam-diam |
| Izin APD real buyer UNKNOWN | Jangan discovery; minta izin secara eksplisit |
| Otorisasi simulasi APD UNKNOWN | Jangan simulated discovery |
| Review export/audit tidak tersedia | Catat NOT_PROVIDED / NOT_RUN; lanjutkan bila tahap tersebut tidak wajib |
| BNBPD tidak menemukan kandidat yang cukup didukung | Laporkan tidak ada kandidat yang memenuhi kriteria; jangan memaksakan shortlist |
| NotebookLM tidak dapat merepresentasikan detail sidecar | Pertahankan file sidecar dan catat keterbatasan; jangan mengubah Schema v1.2 |

---

## 10. Checklist akhir operator

- [ ] Entry route benar dan satu context mode digunakan per run.
- [ ] WA Brief asli tidak diubah.
- [ ] Product Discovery URL tetap null sampai listing terpilih dihubungkan melalui selection reference dan Manifest.
- [ ] Product Manifest menunjuk listing konkret dan varian yang benar.
- [ ] Package B persona mempertahankan mode, synthetic notice, provenance, dan request_id null.
- [ ] Review extraction/audit/export ditandai opsional jika tidak dilakukan.
- [ ] Master Prompt 4.2 meneliti main product yang tepat.
- [ ] APD gate serta buyer/operator authorization sesuai konteks.
- [ ] NotebookLM inventory mencerminkan artefak yang benar-benar tersedia.
- [ ] Schema v1.2 tetap utuh dan sidecar tidak dicampur.
- [ ] Publishing tidak mengubah scenario fit menjadi klaim pelanggan.
- [ ] Human editorial approval dilakukan sebelum publikasi.

---

## 11. Versioning

Panduan v1.1 menyelaraskan alur tiga entry route dengan CDC v1.4, Master Prompt 4.2, Field Reality internal 1.6, BNBPD internal 1.1, APD v2.3, NotebookLM Prompt 1.6 / Schema 1.2, dan Publishing internal 1.2.

Perubahan yang mengubah field/enum/ID/schema harus mengikuti Canonical Data Contract dan migration process. Perubahan urutan operasional yang tidak mengubah schema dapat diperbarui pada panduan/skill terkait.

**Prinsip akhir:** Pertahankan identitas dan provenance. Jangan mengubah konteks pembeli untuk memenuhi format modul. Discovery bukan product research. APD bukan tahap wajib. Evidence sebelum rekomendasi, dan human review sebelum publikasi.
