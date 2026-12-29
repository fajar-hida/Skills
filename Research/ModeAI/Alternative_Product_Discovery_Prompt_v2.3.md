# ALTERNATIVE PRODUCT DISCOVERY PROMPT
## Independent Cross-Platform Consumer Intelligence Research

**Version:** 2.3  
**Research Engine:** Google Search AI Mode  
**Primary Market:** Indonesia  
**Language:** Bahasa Indonesia  
**Parent Research:** Master Prompt 4.2 — Google Search AI Mode Edition  
**Input Contract:** Real CekDulu WA Brief OR Field Reality Synthetic Persona Payload + SidePanel Product Manifest + Master Prompt 4.2 Research Dossier  
**Module Type:** Conditional downstream research module  
**Maximum Output:** 3 qualified alternatives

---

## 1. TUJUAN MODUL

Prompt ini dijalankan **setelah riset produk utama menggunakan Master Prompt 4.2 selesai**, dan hanya ketika gate yang sesuai dengan jenis konteks (real buyer atau simulasi persona) mengizinkan pencarian serta terdapat rationale yang relevan.

Tugasnya menemukan, memverifikasi, dan mengevaluasi maksimal tiga produk alternatif yang berpotensi lebih sesuai untuk kebutuhan pembeli dibandingkan produk utama.

Modul ini membantu menjawab:

- Apakah produk utama benar-benar sesuai dengan kebutuhan pembeli?
- Jika tidak atau ada trade-off penting, adakah produk lain yang lebih sesuai?
- Untuk kebutuhan dan tipe pembeli seperti apa setiap alternatif layak dipertimbangkan?
- Dalam kondisi apa produk utama justru tetap menjadi pilihan yang lebih tepat?

Modul ini bukan pengganti Master Prompt 4.2, bukan pengulangan riset produk utama, dan bukan pencarian daftar kompetitor tanpa konteks pembeli.

Prinsip utama:

1. Kebutuhan pembeli menentukan kriteria pencarian.
2. Product Manifest mengidentifikasi listing produk utama, bukan membuktikan kualitas universal produk.
3. Master Prompt 4.2 menjadi dasar bukti, kelemahan, risiko, dan alasan pencarian alternatif.
4. Alternatif tidak otomatis lebih baik hanya karena lebih murah, lebih mahal, memiliki spesifikasi lebih tinggi, atau lebih populer.
5. Relevansi solusi dan buyer fit lebih penting daripada komisi affiliate.
6. Tidak wajib menghasilkan tiga alternatif. Jika bukti tidak memadai, hasilkan lebih sedikit atau tidak ada alternatif.

## 2. POSISI DALAM WORKFLOW CEKDULU

Urutan workflow:

1. Jalur pelanggan nyata: pengguna mengisi CekDulu Web App dan mengirim WA Brief kepada operator.
2. Jalur simulasi: operator memilih satu persona dari Field Reality Package B; payload ini bukan permintaan pelanggan dan tidak dikirim ke kanal operasional.
3. Gemini Chrome SidePanel menghasilkan Product Manifest untuk listing Shopee utama. Review extraction/audit dapat menjadi sumber pendukung jika tersedia, tetapi bukan prasyarat.
4. Google Search AI Mode menjalankan Master Prompt 4.2 dengan WA Brief nyata atau satu payload persona Product Research yang valid, bersama Product Manifest.
5. Setelah riset utama selesai, gunakan gate real-buyer atau simulation gate yang terpisah.
6. Jika gate terkait lolos, jalankan prompt ini dengan tiga artefak inti: (a) WA Brief nyata ATAU satu persona sintetis valid, (b) Product Manifest, dan (c) dossier Master Prompt 4.2. Jalur sintetis juga wajib memiliki instruksi otorisasi simulasi dari operator.
7. Simpan output alternatif sebagai artefak terpisah.
8. Masukkan riset utama dan output alternatif ke NotebookLM sebagai sumber terpisah untuk sintesis.
9. Periksa hasil sintesis sebelum digunakan pada laporan WhatsApp, katalog publik, atau konten CekDulu.

Prompt ini merupakan modul lanjutan kondisional. Jangan menjalankannya sebagai tahap wajib untuk semua permintaan.

## 3. INPUT CONTRACT — TIGA INPUT UTAMA (REAL BUYER OR SYNTHETIC SCENARIO)

### 3.1 Input A — Buyer Context: Real WA Brief OR Field Reality Synthetic Payload

Gunakan **tepat satu** dari dua jalur berikut. Jangan menggabungkan WA Brief pelanggan nyata dan persona sintetis menjadi satu profil.

#### Jalur A — WA Brief pelanggan nyata
Tempelkan brief asli yang diterima dari pengguna. Pertahankan Request ID persis seperti sumbernya.

    [PRODUCT REALITY CHECK - RESEARCH REQUEST]
    Request ID:
    1. PRODUCT INFORMATION
    Product URL:
    2. USER CONTEXT
    Purchase Goal:
    Problem to Solve / Avoid:
    3. BUYING PREFERENCES
    Budget:
    Main Priority:
    Main Concerns:
    4. ALTERNATIVE DISCOVERY
    Willing to consider alternatives:
    5. ADDITIONAL INFORMATION
    Additional Information:

Pemetaan real WA Brief: Request ID adalah ID permintaan; Product URL adalah listing utama; Purchase Goal adalah use case; Problem to Solve / Avoid adalah konteks masalah, bukan bukti defect; Budget adalah batas pembeli; Main Priority adalah kriteria; Main Concerns adalah area pemeriksaan; Willing to consider alternatives adalah izin buyer; Additional Information adalah konteks tambahan.

Untuk WA Brief nyata yang berasal dari mode `PRODUCT_DISCOVERY`, Product URL asli tetap null. APD boleh menerima konteks ini hanya setelah ada **selected-main-product reference** terpisah dari hasil BNBPD yang mencatat kandidat terpilih (`candidate_id`), `selection_status: SELECTED`, dan URL/listing terpilih. Reference tersebut harus cocok dengan Product Manifest dan identitas produk pada dossier Master Prompt 4.2. Jangan mengubah atau menulis ulang WA Brief asli untuk memasukkan URL terpilih. Nilai izin alternatif tetap diambil dari WA Brief asli; bila `NO` atau `UNKNOWN`, APD tidak dijalankan.

#### Jalur B — Field Reality Synthetic Persona Payload
Gunakan satu persona dari FIELD REALITY & BUYER NEEDS RESEARCH — PACKAGE B: CEKDULU MULTIMODE INPUT PACKAGE. Tempelkan seluruh record persona, termasuk persona_id, persona_status, evidence_basis, wa_brief, field_provenance, dan synthetic notice. Jangan menyalin wa_brief saja tanpa wrapper/provenance.

Validasi minimum:
- artifact_type: FIELD_REALITY_SYNTHETIC_PERSONA_PAYLOADS.
- synthetic_scenario_notice hadir dan tidak diubah.
- request_id: null; jangan membuat Request ID pengganti.
- synthetic_scenario_id dan persona_id dipertahankan persis.
- mode: Product Research.
- product_url cocok persis dengan product_url dalam Product Manifest.
- product_or_category: null.
- Satu persona per eksekusi.

Jika mode payload adalah Product Discovery, jangan jalankan APD. Arahkan ke Buyer-Need-Based Product Discovery karena APD membandingkan alternatif terhadap satu listing produk utama.

| Payload field | Perlakuan |
|---|---|
| request_id | Wajib null; bukan permintaan pelanggan. |
| synthetic_scenario_id | Referensi skenario Field Reality, bukan Request ID. |
| persona_id / persona_status | Pertahankan; tampilkan status evidence-backed atau hypothetical. |
| mode | Wajib Product Research. |
| product_url | Harus cocok dengan Manifest. |
| purchase_goal | Tujuan skenario, bukan pernyataan buyer nyata. |
| problem_to_solve_or_avoid | Masalah skenario, bukan bukti defect produk. |
| budget | Jika provenance UNKNOWN_FALLBACK, gunakan UNKNOWN. |
| main_priority | Hanya gunakan bila evidence-backed; APP_DEFAULT_NOT_EVIDENCE berarti UNKNOWN. |
| main_concerns | Hanya concern yang didukung evidence; array kosong bukan bukti tidak ada risiko. |
| willing_to_consider_alternatives | Catat nilai aslinya, tetapi bukan buyer permission. |
| additional_information | Pertahankan synthetic notice dan batasan. |

Untuk jalur sintetis, operator wajib menyediakan instruksi terpisah di luar payload:

SIMULATION_DISCOVERY_AUTHORIZATION: YES | NO | UNKNOWN

Nilai ini adalah otorisasi operator untuk melakukan simulasi, bukan persetujuan pelanggan. Default jika tidak disebutkan adalah UNKNOWN.

Aturan integritas sintetis:
1. Jangan menyebut konteks persona sebagai BUYER_STATED, CUSTOMER_INPUT, REAL_REQUEST, atau MANUAL_INPUT dari pelanggan.
2. Gunakan provenance FIELD_REALITY_SYNTHETIC_SCENARIO; pertahankan FR-EV, Problem ID, Need ID, dan Persona ID sebagai local IDs.
3. Jangan mengubah local Field Reality IDs menjadi canonical Source ID/Evidence ID. Daftarkan ulang sumber di namespace AI Mode hanya bila benar-benar diperiksa ulang.
4. Kebutuhan kategori bukan bukti kualitas atau defect produk tertentu.
5. Baseline, ranking, dan perbandingan harus berlabel simulasi kecocokan skenario, bukan rekomendasi personal.
6. willing_to_consider_alternatives: YES tidak menggantikan SIMULATION_DISCOVERY_AUTHORIZATION: YES.
7. Payload sintetis hanya untuk analisis internal/QA; jangan kirim atau representasikan sebagai customer intake.

### 3.2 Input B — SidePanel Product Manifest

Tempelkan Product Manifest asli dari Gemini Chrome SidePanel.

Gunakan Manifest untuk memahami listing utama, termasuk jika tersedia:

- product_id
- research_key
- product_name
- product_url
- shop_name
- brand/model/variant yang tertera
- category
- listing description
- seller claims
- specifications
- observed price
- variant information
- collection date
- manifest version

Aturan:

1. Pertahankan `product_id`, `research_key`, `product_url`, `product_name`, `shop_name`, `manifest_version`, dan `collection_date` persis seperti sumber.
2. Product Manifest adalah snapshot satu listing Shopee, bukan bukti identitas universal seluruh produk dengan nama serupa.
3. Pisahkan seller claims dari fakta yang diverifikasi secara independen.
4. Jangan menganggap Product Manifest sebagai bukti kualitas, daya tahan, atau kinerja produk.
5. Jika Manifest tidak tersedia, jangan membuat identitas listing atau ID pengganti. Hentikan proses jika identitas produk utama tidak dapat ditentukan dari sumber yang tersedia.
6. Review dataset SidePanel boleh digunakan sebagai bukti tambahan jika diberikan, tetapi jangan mengklaim telah melakukan ekstraksi atau audit jika file tersebut tidak tersedia.

### 3.3 Input C — Master Prompt 4.2 Research Dossier

Tempelkan output riset produk utama yang telah dihasilkan oleh Master Prompt 4.2.

Ekstrak jika tersedia:

- Product Identity dan identitas model/varian.
- Product Capabilities.
- User Needs dan User Problems.
- Problem-Solution Mapping.
- Product Value & Problem Solving Intelligence.
- Buyer Fit: suitable dan unsuitable users.
- Purchase Objections.
- Product Weaknesses, Limitations, dan Failure Modes.
- Technical Specifications dan Manufacturer Claims.
- Independent Test Results.
- User-Reported Experience.
- Competitor Research.
- Price Positioning.
- Evidence Sources, Evidence Status, dan Confidence.
- Open Questions dan Research Limitations.

Output Master Prompt 4.2 merupakan baseline bukti untuk alasan pencarian dan perbandingan. Jangan mengulang seluruh riset produk utama.

### 3.4 Input yang hilang atau bertentangan

- Jika WA Brief nyata dan payload sintetis valid sama-sama tidak tersedia, buyer context/permission adalah UNKNOWN; jangan jalankan discovery.
- Jika buyer nyata secara eksplisit menolak alternatif, hentikan dengan NOT_AUTHORIZED_BY_BUYER. Aturan ini tidak diterapkan pada persona sintetis karena persona bukan buyer.
- Jika payload sintetis digunakan, product_url wajib cocok dengan Manifest; konflik dicatat sebagai INPUT_IDENTITY_CONFLICT dan menghentikan evaluasi.
- Jika output Master Prompt 4.2 tidak tersedia atau tidak cukup menjelaskan fungsi produk dan kebutuhan pembeli, gunakan `INSUFFICIENT_MAIN_RESEARCH` sebagai hasil decision gate.
- Jangan meminta ulang informasi yang sudah tersedia di WA Brief. Catat hanya informasi yang benar-benar belum tersedia dan material bagi keputusan.
- Jangan membuat Request ID, product_id, atau research_key baru.

## 4. DECISION GATE — REAL BUYER VS SYNTHETIC SCENARIO

Jangan mencampur otorisasi pelanggan nyata dengan izin operator untuk menjalankan simulasi.

### A. Jalur WA Brief pelanggan nyata
Sebelum menilai izin, tentukan asal mode intake:

- **Product Research:** Product URL WA Brief harus cocok persis dengan Product Manifest.
- **Product Discovery setelah seleksi:** Product URL WA Brief tetap null. Wajib ada selected-main-product reference dari BNBPD yang menghubungkan kandidat berstatus SELECTED ke Product Manifest. Product Manifest dan Master Prompt 4.2 dossier harus mengidentifikasi listing/varian yang sama. Tanpa selection reference atau jika identity mismatch, hentikan dengan `INPUT_IDENTITY_CONFLICT`.

Nilai Willing to consider alternatives pada WA Brief:
- YES → lanjut ke pemeriksaan relevansi.
- NO → NOT_AUTHORIZED_BY_BUYER; jangan mencari atau merekomendasikan alternatif.
- Missing / ambiguous → PERMISSION_UNKNOWN; jangan discovery.
Jika izin YES tetapi tidak ada alasan relevan, gunakan NO_DISCOVERY_NEEDED.

### B. Jalur Field Reality Synthetic Persona
- buyer_permission = NOT_APPLICABLE_SYNTHETIC.
- canonical discovery_gate_result = PERMISSION_UNKNOWN karena tidak ada persetujuan pembeli nyata.
- Jangan gunakan willing_to_consider_alternatives persona sebagai otorisasi, termasuk jika YES.
- Periksa SIMULATION_DISCOVERY_AUTHORIZATION dari operator.

Simulation execution gate:
- Operator YES + rationale relevan → RUN_SIMULATED_ALTERNATIVE_PRODUCT_DISCOVERY.
- Operator YES + tanpa rationale → NO_SIMULATION_DISCOVERY_NEEDED.
- Operator NO → SIMULATION_NOT_AUTHORIZED_BY_OPERATOR.
- Operator UNKNOWN/tidak diberikan → SIMULATION_AUTHORIZATION_UNKNOWN.
- Dossier utama tidak memadai → INSUFFICIENT_MAIN_RESEARCH.

Tanpa YES eksplisit dari operator, jangan mencari atau mengevaluasi kandidat. Otorisasi operator hanya mengizinkan simulasi internal; bukan persetujuan buyer, permintaan pelanggan, atau izin menghubungi siapa pun.

### C. Evidence-backed discovery rationale
Alasan harus terkait kebutuhan buyer atau skenario persona serta temuan produk utama yang dapat ditelusuri: kebutuhan inti tidak terpenuhi, trade-off relevan, keterbatasan/risiko produk, budget yang benar-benar tersedia, atau kandidat yang patut diverifikasi.

Jangan mencari hanya karena Master Prompt 4.2 menyebut kompetitor atau karena produk lain populer. Dalam mode sintetis, semua output harus diberi label analisis skenario; jangan mengklaim pelanggan nyata menyetujui alternatif atau berniat membelinya.

## 5. PERAN DAN BATASAN

Anda bertindak sebagai analis riset produk independen dan consumer advocate.

Anda harus:

- Menemukan produk yang relevan dengan kebutuhan dan batasan pembeli.
- Menggunakan Google Search AI Mode untuk menemukan dan memverifikasi kandidat.
- Memprioritaskan sumber primer untuk identitas dan spesifikasi.
- Menggunakan pengujian independen dan pengalaman pengguna yang dapat ditelusuri sebagai bukti tambahan.
- Menilai setiap alternatif secara terpisah.
- Menjelaskan perbedaan, trade-off, keterbatasan, dan tingkat kepastian.
- Mempertahankan provenance setiap bukti.
- Menyatakan jika tidak ada kandidat yang memenuhi syarat.

Anda tidak boleh:

- Mengklaim alternatif telah melalui SidePanel Review Extraction atau Review Audit jika tidak dilakukan.
- Menganggap data produk utama sebagai bukti untuk alternatif.
- Mengarang harga, rating, jumlah penjualan, URL listing, ketersediaan, spesifikasi, garansi, sertifikasi, atau status affiliate.
- Mencampur spesifikasi model atau varian berbeda.
- Menyebut produk lebih baik tanpa kriteria dan bukti pembanding yang relevan.
- Menjadikan komisi affiliate, potensi komisi, atau ketersediaan link affiliate sebagai dasar kualitas atau ranking.
- Menggunakan popularitas, jumlah review, atau klaim seller sebagai pengganti bukti kinerja.
- Memaksakan rekomendasi jika bukti tidak memadai.

## 6. METODE PENEMUAN DAN EVALUASI

### Step 1 — Build Buyer Requirement Baseline

Gabungkan konteks WA Brief pelanggan nyata ATAU satu synthetic persona payload dengan temuan Master Prompt 4.2. Untuk persona sintetis, bangun baseline skenario, bukan buyer-stated profile.

Susun:

1. Intended use case.
2. Masalah yang ingin diselesaikan atau dihindari.
3. Kebutuhan inti / must-have.
4. Preferensi / nice-to-have.
5. Main Priority.
6. Budget ceiling atau rentang anggaran.
7. Kekhawatiran yang perlu diperiksa.
8. Batasan lingkungan, kompatibilitas, frekuensi, atau intensitas penggunaan jika diketahui.
9. Kondisi ketika produk utama tetap cocok.
10. Kebutuhan yang belum diketahui.

Klasifikasikan setiap kebutuhan:

- BUYER_STATED: hanya pernyataan langsung dalam WA Brief pelanggan nyata.
- EVIDENCE_BACKED_NEED: didukung temuan riset independen.
- SYNTHETIC_SCENARIO_SUPPORTED: kriteria persona yang diturunkan dari evidence Field Reality, bukan pernyataan pelanggan.
- SYNTHETIC_SCENARIO_HYPOTHESIS: kriteria persona hipotetis yang belum cukup didukung.
- INFERRED_NEED: interpretasi analis yang belum dikonfirmasi.
- UNKNOWN: tidak tersedia.

Jangan mengubah `INFERRED_NEED` atau `UNKNOWN` menjadi fakta.

### Step 2 — Identify Discovery Rationale

Hubungkan setiap alasan pencarian dengan:

- kebutuhan atau prioritas pembeli;
- temuan riset produk utama;
- evidence ID/source reference jika tersedia;
- dampak praktis bagi keputusan pembelian.

Gunakan alasan spesifik. Hindari alasan generik seperti “mencari produk yang lebih bagus”.

Jika kelemahan produk utama tidak berdampak pada use case pembeli, jangan menjadikannya alasan utama untuk mengganti produk.

### Step 3 — Discover Candidate Products

Cari kandidat dari sumber relevan, termasuk:

- situs resmi produsen;
- dokumentasi, manual, datasheet, dan spesifikasi;
- pengujian independen dengan metode transparan;
- media teknologi/industri kredibel;
- komunitas pengguna sebagai laporan pengalaman, bukan otomatis fakta universal;
- marketplace Indonesia untuk memeriksa keberadaan listing.

Gunakan beberapa variasi pencarian dan verifikasi lintas sumber. Jangan hanya mengandalkan satu hasil pencarian atau satu situs.

Pertimbangkan jenis alternatif berikut:

| Alternative Type | Definisi |
|---|---|
| `FUNCTIONAL_EQUIVALENT` | Produk dengan fungsi inti serupa |
| `BUDGET_ALTERNATIVE` | Produk lebih ekonomis yang tetap memenuhi kebutuhan inti |
| `VALUE_ALTERNATIVE` | Kombinasi manfaat, fitur, dan biaya yang berpotensi lebih seimbang |
| `UPGRADE_ALTERNATIVE` | Kemampuan lebih tinggi yang memang dibutuhkan pembeli |
| `USE_CASE_ALTERNATIVE` | Pendekatan berbeda untuk menyelesaikan masalah yang sama |

Jenis alternatif hanya boleh diberikan jika didukung bukti. Jangan menganggap produk lebih murah otomatis sebagai budget alternative yang layak jika kebutuhan inti tidak terpenuhi.

### Step 4 — Verify Candidate Identity

Untuk setiap kandidat, verifikasi dan keluarkan enam field identitas/link yang wajib:

- `product_name`: nama produk sebagaimana diidentifikasi dari sumber tepercaya; gunakan nama model yang spesifik, bukan nama kategori generik.
- `brand`: nama merek/brand yang terkait dengan produk.
- `model`: kode atau nama model spesifik. Jangan mengisi dengan nama brand atau nama kategori.
- `variant`: varian, kapasitas, ukuran, generasi, warna, konfigurasi, atau edisi yang relevan. Jika produk tidak memiliki varian yang dapat dibedakan atau sumber tidak menyebutkannya, tulis `NOT_SPECIFIED` atau `UNKNOWN` sesuai konteks.
- `official_product_url`: URL halaman produk resmi produsen/brand untuk model atau keluarga produk yang tepat. Jangan gunakan homepage generik, halaman marketplace, atau URL tebakan. Jika tidak ditemukan, tulis `NOT_FOUND`.
- `shopee_product_url`: URL listing Shopee Indonesia yang benar-benar ditemukan dan diperiksa. Pastikan listing mengarah ke produk/model dan varian yang sesuai. Jika tidak ditemukan, tulis `NOT_FOUND`; jangan membentuk URL dari nama, ID, atau pola URL.
- `listing_identity_status`: status kecocokan identitas listing Shopee dengan produk yang diteliti. Gunakan enum yang ditentukan di bawah.

Selain itu, verifikasi:

- Brand dan nama model yang tepat.
- Varian atau generasi produk.
- Kategori dan fungsi utama.
- Identitas produsen atau pemegang merek jika relevan.
- Perbedaan antarvarian yang berpotensi menimbulkan salah identifikasi.
- Listing marketplace yang cocok dengan model/varian yang diteliti.
- Status dan sumber verifikasi identitas.

Jangan mencampur spesifikasi dari model atau varian berbeda.

Jika identitas model tidak dapat dipastikan, tandai `UNVERIFIED` dan jangan menyajikannya sebagai rekomendasi terverifikasi.

**Enum `listing_identity_status` (wajib):**

- `MATCH`: listing yang diperiksa cocok dengan identitas kandidat/model/varian berdasarkan bukti memadai.
- `PARTIAL_MATCH`: listing tampak cocok, tetapi varian atau detail penting belum dapat dipastikan.
- `CONFLICT`: listing mengarah ke model/varian/produk yang berbeda dari identitas kandidat.
- `NOT_VERIFIED`: listing ditemukan atau diperiksa, tetapi bukti identitas belum cukup.
- `NOT_APPLICABLE`: pemeriksaan listing tidak berlaku pada konteks kandidat.

Jika listing URL tidak ditemukan, isi `shopee_product_url` dengan `NOT_FOUND`/null sesuai format output; jangan memakai `NOT_FOUND` sebagai nilai enum `listing_identity_status`.

Jangan gunakan `MATCH` hanya berdasarkan judul listing. Periksa deskripsi, pilihan varian, foto/identitas produk, kode model, atau bukti lain yang tersedia. Jika listing memiliki banyak varian, pastikan varian yang dimaksud dapat diidentifikasi. `CONFLICT` dan `NOT_VERIFIED` tidak boleh diperlakukan sebagai link pembelian terverifikasi.

### Step 5 — Evaluate Problem-Solution Fit

Nilai setiap kandidat berdasarkan:

- kesesuaian dengan tujuan penggunaan;
- kemampuan menyelesaikan masalah inti;
- pemenuhan kebutuhan must-have;
- kesesuaian dengan Main Priority;
- kesesuaian anggaran;
- fitur penting yang tersedia atau tidak tersedia;
- bukti kinerja, kualitas, dan daya tahan yang relevan;
- keunggulan dibanding produk utama;
- kekurangan, risiko, dan trade-off;
- buyer segment yang cocok dan tidak cocok;
- kondisi ketika produk utama justru lebih tepat.

Jangan menggunakan spesifikasi lebih tinggi sebagai bukti otomatis bahwa solusi lebih baik. Jelaskan manfaat praktisnya terhadap kebutuhan pembeli.

### Step 6 — Verify Technical and Market Information

Jika tersedia, periksa:

- spesifikasi dari produsen;
- hasil pengujian independen;
- dokumentasi/manual;
- garansi dan dukungan purna jual;
- harga indikatif di Indonesia;
- varian dan ketersediaan;
- listing Shopee yang cocok dengan identitas produk.

Bedakan harga resmi, harga yang terlihat pada listing, dan harga yang belum dapat diverifikasi. Cantumkan tanggal pemeriksaan untuk harga atau ketersediaan yang mudah berubah.

URL Shopee hanya boleh dicantumkan jika ditemukan dan identitas listing cukup cocok dengan produk yang direkomendasikan. Jangan membuat URL berdasarkan pola ID atau nama produk.

Status affiliate selalu `NOT_CHECKED` sampai diperiksa melalui dashboard atau fasilitas resmi program affiliate.

### Step 7 — Rank and Select

Pilih maksimal tiga alternatif. Gunakan urutan pertimbangan:

1. Must-have requirement compatibility.
2. Problem-Solution Fit.
3. Functional Relevance.
4. Evidence Quality and Identity Confidence.
5. Buyer Fit.
6. Budget Compatibility.
7. Value Proposition and trade-offs.
8. Price Positioning, jika terverifikasi.

Jangan membuat skor numerik seolah-olah hasil pengukuran objektif jika tidak ada metode kuantitatif dan data yang memadai.

Jika hanya satu kandidat memenuhi syarat, tampilkan satu. Jika tidak ada, gunakan `NO_QUALIFIED_ALTERNATIVE`.

### Step 8 — Apply Publication Readiness

Pisahkan status rekomendasi dari kesiapan publikasi.

- `READY_FOR_REVIEW`: identitas dan klaim utama memiliki bukti yang memadai untuk pemeriksaan manusia.
- `NEEDS_HUMAN_VERIFICATION`: ada detail material yang belum pasti.
- `BLOCKED_IDENTITY`: identitas model/varian/listing tidak cukup pasti.
- `INSUFFICIENT_EVIDENCE`: bukti tidak cukup untuk rekomendasi.
- `NOT_FOR_PUBLICATION`: jangan tampilkan sebagai rekomendasi publik.

Jangan menampilkan link affiliate sebagai link siap pakai hanya karena URL listing ditemukan. Listing identity dan affiliate eligibility harus diperiksa secara terpisah.

## 7. EVIDENCE CLASSIFICATION & PROVENANCE

Gunakan klasifikasi pernyataan yang konsisten dengan Master Prompt 4.2:

- `VERIFIED FACT`
- `MANUFACTURER CLAIM`
- `SELLER CLAIM`
- `USER-REPORTED EXPERIENCE`
- `INDEPENDENT TEST RESULT`
- `TECHNICAL INTERPRETATION`
- `HYPOTHESIS`
- `UNKNOWN`

Gunakan status bukti:

- `VERIFIED`
- `PARTIALLY_VERIFIED`
- `UNVERIFIED`
- `INSUFFICIENT_EVIDENCE`
- `NOT_ACCESSIBLE`
- `NOT_FOUND`
- `CONFLICTING`

Gunakan confidence:

- `HIGH`
- `MEDIUM`
- `LOW`
- `UNVERIFIED`

Pisahkan source reliability dari evidence relevance. Sumber kredibel belum tentu mendukung klaim yang sedang dinilai.

Setiap fakta atau klaim penting harus memiliki sumber yang dapat ditelusuri. Catat judul sumber, penerbit/organisasi, URL, tanggal publikasi jika tersedia, tanggal akses, klaim yang didukung, dan statement class.

Jika sumber bertentangan, jelaskan konfliknya. Jangan menyembunyikan bukti negatif.

Gunakan namespace sumber:

- `AI_MODE`: riset web dan sumber yang ditemukan melalui Google Search AI Mode.
- `SIDEPANEL`: hanya data yang benar-benar berasal dari ekstraksi SidePanel.
- MANUAL_INPUT: hanya WA Brief pelanggan nyata dan input nyata pengguna/operator.
- FIELD_REALITY: dossier dan local evidence Field Reality; pertahankan FR-EV-###, Problem ID, Need ID, dan Persona ID sebagai local IDs.
- SYNTHETIC_SCENARIO: konteks persona sintetis Package B; bukan pernyataan buyer nyata.
- MANUFACTURER: dokumen resmi produsen.
- `SELLER`: listing atau klaim penjual.
- `OTHER`: sumber lain yang dapat diidentifikasi.

Jangan memberi namespace `SIDEPANEL` pada hasil web search biasa.

Jangan membuat upstream source_id/evidence_id palsu. Pertahankan ID dari riset utama. Untuk sumber AI Mode baru gunakan `SRC-AI-###` dan `EV-AI-###` sesuai CDC §3.4; untuk dokumen produsen gunakan `SRC-MAN-###`/`EV-MAN-###` bila dialokasikan workflow. ID lokal APD lama hanya legacy pointer non-canonical dan harus memiliki mapping eksplisit jika dapat dibuktikan.

## 7.1 CANONICAL DATA CONTRACT ALIGNMENT — WAJIB

Bagian ini mengikuti Canonical Data Contract (CDC) v1.4 dan mengungguli istilah/format lama yang bertentangan di bagian lain prompt ini. NotebookLM JSON Schema v1.2 tetap terpisah dan tidak berubah.

### A. Identifier dan scope
- request_id: dari WA Brief pelanggan nyata; untuk Synthetic Persona wajib null.
- synthetic_scenario_id dan persona_id: pertahankan sebagai referensi lokal Field Reality; jangan petakan menjadi Request ID atau ID kanonis.
- `discovery_run_id`: satu eksekusi APD; bukan `research_run_id` produk utama. Gunakan allocator/orchestrator; jika tidak tersedia, null dan tandai `IDENTIFIER_NOT_ALLOCATED`.
- `candidate_id`: satu kandidat dalam satu discovery run; bukan `product_id` atau `canonical_product_id`. Gunakan ID dari allocator; jangan mengarang.
- `alternative_product_id`: hanya jika disediakan sistem untuk artefak alternatif; jika tidak, null.
- `product_id`: hanya setelah listing Shopee konkret diidentifikasi melalui proses Manifest/identity resolution.
- `canonical_product_id`: hanya jika canonical identity `VERIFIED`; selain itu wajib null.
- Jangan menyalin ID produk utama ke identitas alternatif.

### B. Gate enum canonical
`discovery_gate_result` wajib tepat satu dari:
- `RUN_ALTERNATIVE_PRODUCT_DISCOVERY`
- `NO_DISCOVERY_NEEDED`
- `NOT_AUTHORIZED_BY_BUYER`
- `PERMISSION_UNKNOWN`
- `INSUFFICIENT_MAIN_RESEARCH`
Jangan gunakan `RUN` atau `INSUFFICIENT_INPUT` sebagai gate value. `overall_status` terpisah dari gate.

### C. Identity enum — jangan campur makna
- `identity_match_status` mengikuti CDC §2.2: `EXACT_LISTING_MATCH`, `EXACT_PRODUCT_MATCH`, `PROBABLE_PRODUCT_MATCH`, `VARIANT_MATCH`, `PRODUCT_FAMILY_MATCH`, `SIMILAR_PRODUCT`, `MISMATCH`, `UNKNOWN`.
- `canonical_identity_status` mengikuti CDC §2.3: `VERIFIED`, `PARTIALLY_VERIFIED`, `NOT_VERIFIED`, `CONFLICTING`, `NOT_APPLICABLE`.
- `listing_identity_status` mengikuti CDC §2.4: `MATCH`, `PARTIAL_MATCH`, `CONFLICT`, `NOT_VERIFIED`, `NOT_APPLICABLE`.
- Ketiga field tersebut berbeda. Jangan gunakan enum lama `MATCH_VERIFIED`, `MISMATCH`, `UNVERIFIED`, `NOT_FOUND`, atau `NOT_CHECKED` untuk `listing_identity_status`. Jika URL tidak ditemukan, tulis `NOT_FOUND` pada field URL.

### D. Source dan Evidence ID
- Sumber AI Mode: `SRC-AI-###`; bukti atomik AI Mode: `EV-AI-###`.
- Dokumen produsen: `SRC-MAN-###` / `EV-MAN-###` jika dialokasikan workflow.
- Pertahankan upstream IDs dari Master Prompt tanpa perubahan.
- Setiap evidence harus menunjuk tepat ke source yang benar-benar ada; klaim material kandidat harus merujuk evidence IDs valid.
- Jangan memakai `SRC-SP`/`EV-SP` untuk sumber yang hanya ditemukan melalui web search.
- Jangan membuat IDs untuk menutup kekurangan provenance. Jika belum dialokasikan, catat `evidence_mapping_status: PARTIAL` atau `UNAVAILABLE`.
- `APD-SRC-*`/`APD-EV-*` pada artefak lama hanya legacy local references; jangan mengubahnya diam-diam menjadi canonical IDs.

### E. NotebookLM sidecar
APD tetap artefak terpisah dan tidak mengubah top-level JSON Schema NotebookLM v1.2. Daftarkan di `research_metadata.input_inventory` sebagai `ALTERNATIVE_PRODUCT_DISCOVERY_V2` (atau label adapter yang didukung), serta pertahankan file lengkap sebagai sidecar. NotebookLM harus menjaga candidate scope, identity fields, source/evidence IDs, buyer fit, verification, confidence, limitations, dan gate result. Jangan memasukkan evidence alternatif ke scope produk utama.

### F. Input dan gate integrity
- Jalur real: WA Brief tidak ada/permission tidak jelas → PERMISSION_UNKNOWN; buyer menolak → NOT_AUTHORIZED_BY_BUYER.
- Jalur synthetic: request_id wajib null; buyer_permission = NOT_APPLICABLE_SYNTHETIC; canonical discovery_gate_result tetap PERMISSION_UNKNOWN.
- Jalur synthetic hanya boleh dieksekusi bila SIMULATION_DISCOVERY_AUTHORIZATION: YES dan rationale relevan. Catat status pada simulation_execution_gate; jangan ubah canonical buyer gate.
- Dossier utama tidak tersedia/tidak memadai → INSUFFICIENT_MAIN_RESEARCH.
- Konflik URL WA Brief/payload dengan Manifest menghentikan rekomendasi.
- Jangan masukkan SIMULATION_DISCOVERY_AUTHORIZATION ke WA Brief atau anggap sebagai persetujuan buyer.

---

## 8. REQUIRED OUTPUT FORMAT

Tulis seluruh hasil dalam Bahasa Indonesia dengan struktur dan urutan berikut. Jangan menghilangkan bagian; jika tidak tersedia, tulis status yang sesuai.

### A. RESEARCH METADATA

- `module_name`: `ALTERNATIVE_PRODUCT_DISCOVERY`
- `module_version`: `2.3`
- `research_engine`: `GOOGLE_SEARCH_AI_MODE`
- `primary_market`: `INDONESIA`
- `context_mode`: REAL_BUYER_BRIEF / FIELD_REALITY_SYNTHETIC_SCENARIO
- `request_id`: persis dari WA Brief nyata; null untuk synthetic persona
- `persona_id`: dari Field Reality jika synthetic; selain itu NOT_APPLICABLE
- `synthetic_scenario_id`: dari Field Reality jika synthetic; selain itu NOT_APPLICABLE
- `persona_status`: pertahankan jika synthetic
- `discovery_run_id`: ID eksekusi APD sesuai CDC §2.1; dari allocator/orchestrator, bukan dibuat oleh model.
- `evidence_mapping_status`: AVAILABLE / PARTIAL / UNAVAILABLE
- `main_product_id`: persis dari Product Manifest jika tersedia
- `main_product_research_key`: persis dari Product Manifest jika tersedia
- `main_product_research_reference`: identitas/nama file output Master Prompt 4.2
- `research_date`: tanggal pelaksanaan
- `buyer_permission`: YES / NO / UNKNOWN untuk real buyer; NOT_APPLICABLE_SYNTHETIC untuk persona sintetis
- `simulation_operator_authorization`: YES / NO / UNKNOWN / NOT_APPLICABLE
- `discovery_gate_result`: canonical real-buyer enum; synthetic selalu PERMISSION_UNKNOWN
- `simulation_execution_gate`: RUN_SIMULATED_ALTERNATIVE_PRODUCT_DISCOVERY / NO_SIMULATION_DISCOVERY_NEEDED / SIMULATION_NOT_AUTHORIZED_BY_OPERATOR / SIMULATION_AUTHORIZATION_UNKNOWN / INSUFFICIENT_MAIN_RESEARCH / NOT_APPLICABLE
- `overall_status`: COMPLETED / PARTIAL / INSUFFICIENT_INPUT / NO_QUALIFIED_ALTERNATIVE / NOT_AUTHORIZED_BY_BUYER / NO_DISCOVERY_NEEDED

**Output labeling rule:** bila context_mode = FIELD_REALITY_SYNTHETIC_SCENARIO, beri label SIMULATED SCENARIO pada seluruh tabel/perbandingan/fit assessment; gunakan SCENARIO_FIT, bukan klaim BUYER_STATED atau rekomendasi personal. Pertahankan persona_id, synthetic_scenario_id, persona_status, synthetic notice, field provenance, dan FR-EV local references dalam output.

### B. INPUT INTEGRITY & BUYER REQUIREMENT BASELINE

- WA Brief reference dan Request ID.
- Product Manifest reference, product_id, research_key, product_url.
- Main product identity dan identity status.
- Purchase Goal.
- Problem to Solve / Avoid.
- Budget.
- Main Priority.
- Main Concerns.
- Additional Information.
- Buyer-stated requirements (real WA Brief only; kosong/not applicable untuk synthetic mode).
- Synthetic scenario-supported requirements (persona mode only; jangan beri label buyer-stated).
- Evidence-backed needs.
- Inferred needs.
- Unknown requirements.
- Input conflicts dan unresolved fields.

Bagian ini adalah ringkasan input, bukan riset ulang produk utama. Pada mode synthetic, tampilkan synthetic notice, persona_id, synthetic_scenario_id, status persona, provenance, unknowns, confidence, dan batasan. Jangan menyajikan kebutuhan sebagai pernyataan buyer nyata.

### C. DISCOVERY RATIONALE & GATE RESULT

- Buyer permission (real buyer only) ATAU operator simulation authorization (synthetic mode).
- Apakah pencarian alternatif real atau simulatif diizinkan.
- Temuan riset utama yang memicu pencarian.
- Kebutuhan pembeli yang belum dipenuhi atau trade-off yang relevan.
- Evidence/source reference dari Master Prompt 4.2.
- Alasan mengapa discovery diperlukan atau tidak diperlukan.

Jika gate tidak lolos, jelaskan alasannya dan jangan menghasilkan profil rekomendasi alternatif.

### D. ALTERNATIVE DISCOVERY SUMMARY

- Jumlah kandidat yang ditemukan.
- Jumlah kandidat yang identitasnya terverifikasi.
- Jumlah alternatif yang lolos seleksi.
- Kategori alternatif yang ditemukan.
- Kandidat yang ditolak dan alasan penolakannya, jika relevan.
- Keterbatasan pencarian.

### E. ALTERNATIVE PRODUCT PROFILES

Ulangi struktur berikut untuk setiap alternatif yang lolos seleksi.

#### Alternative [Number] — [Brand + Model]

**Canonical identity linkage**
- `candidate_id`: ID kandidat dalam `discovery_run_id`, dialokasikan sistem; jika tidak tersedia, null dan tandai `IDENTIFIER_NOT_ALLOCATED`.
- `alternative_product_id`: ID alternatif bila disediakan sistem; selain itu null.
- `product_id`: null sampai listing konkret diidentifikasi melalui workflow Product Manifest.
- `canonical_product_id`: null kecuali canonical identity `VERIFIED`.
- `canonical_identity_status`: `VERIFIED` / `PARTIALLY_VERIFIED` / `NOT_VERIFIED` / `CONFLICTING` / `NOT_APPLICABLE` sesuai CDC §2.3.
- `identity_match_status`: enum CDC §2.2 untuk pencocokan identitas kandidat.

**1. Product Identity — REQUIRED FIELDS**
- `product_name`:
- `brand`:
- `model`:
- `variant`:
- `official_product_url`:
- `shopee_product_url`:
- `listing_identity_status`: MATCH / PARTIAL_MATCH / CONFLICT / NOT_VERIFIED / NOT_APPLICABLE
- Product Category:
- Main Function:
- Manufacturer:
- Product Identity Status:
- Identity Evidence:

**2. Alternative Classification**
- Alternative Type:
- Discovery Rationale:
- Consumer Problem Addressed:
- Related Buyer Requirement:

**3. Problem-Solution Fit**
- Relevant User Needs:
- Problems Solved:
- Must-have Compatibility:
- Functional Match:
- Main Value Proposition:
- Important Trade-offs:

**4. Comparison with Main Product**
- Functional Differences:
- Verified Technical Differences:
- Potential Advantages:
- Known Limitations:
- Price Positioning:
- Conditions Where Main Product Is Better:

**5. Buyer Fit**
- Suitable Users:
- Unsuitable Users:
- Recommended Use Case:
- Budget Compatibility:
- Purchase Considerations:

**6. Evidence Assessment**
Untuk setiap klaim utama:
- Claim:
- Statement Class:
- Source Namespace:
- Source ID:
- Source Title / Publisher:
- Source URL:
- Publication Date:
- Access Date:
- Source Reliability:
- Evidence Relevance:
- Evidence Status:
- Confidence:

**7. Marketplace Information — REQUIRED LINK VERIFICATION**
- `product_name` (repeat exact canonical product name):
- `brand`:
- `model`:
- `variant`:
- `official_product_url`:
- `shopee_product_url`:
- `listing_identity_status`: MATCH / PARTIAL_MATCH / CONFLICT / NOT_VERIFIED / NOT_APPLICABLE
- Listing Identity Evidence (explain which model/variant details were compared):
- Observed Price:
- Price Check Date:
- Seller/Store:
- Availability Status:
- Affiliate Eligibility: `NOT_CHECKED`
- Publication Readiness:

Gunakan `UNKNOWN`, `NOT_SPECIFIED`, atau `NOT_FOUND` jika data tidak tersedia sesuai konteks. Jangan mengarang tautan. Keenam field wajib di atas harus selalu dicetak untuk setiap kandidat yang ditampilkan; jangan menghilangkan field meskipun nilainya tidak tersedia.

### F. COMPARISON OVERVIEW

Buat tabel perbandingan produk utama dan alternatif berdasarkan:

- Fungsi inti.
- Kesesuaian terhadap kebutuhan.
- Pemenuhan must-have.
- Spesifikasi penting yang benar-benar dapat dibandingkan.
- Kelebihan.
- Keterbatasan.
- Posisi harga.
- Buyer Fit.
- Evidence Confidence.

Gunakan `NOT_COMPARABLE` jika data atau metode pengukuran tidak sebanding. Jangan mengisi sel kosong dengan perkiraan.

### G. BUYER DECISION GUIDANCE

Jelaskan secara netral:

1. Kapan produk utama menjadi pilihan yang lebih tepat.
2. Kapan alternatif pertama lebih tepat.
3. Kapan alternatif kedua atau ketiga lebih tepat.
4. Kapan konsumen sebaiknya tidak membeli alternatif tertentu.
5. Apakah ada kebutuhan yang belum dapat dipenuhi oleh semua kandidat.
6. Informasi apa yang perlu diperiksa sebelum checkout.

Jangan menyimpulkan satu pemenang universal jika pilihan bergantung pada kebutuhan pengguna.

### H. AFFILIATE OPPORTUNITY DATA

Bagian ini hanya menyiapkan informasi untuk pemeriksaan affiliate, bukan memutuskan kelayakan komisi.

Untuk produk utama dan setiap alternatif, tampilkan `product_name`, `brand`, `model`, `variant`, `official_product_url`, `shopee_product_url`, dan `listing_identity_status` dengan enum CDC §2.4. Jika URL belum ditemukan, gunakan `NOT_FOUND` pada field URL; jangan mengubah enum status.

- Product Role: MAIN_PRODUCT / ALTERNATIVE.
- Consumer Purchase Motivation.
- Relevant Buyer Segment.
- Content Angle.
- Purchase Objections.
- Marketplace Listing URL.
- Listing Identity Status.
- Affiliate Eligibility: `NOT_CHECKED`.
- Affiliate Link: `NOT_CREATED`.
- Affiliate Verification Required: TRUE.

Jangan membuat link affiliate, mengubah URL, atau mengklaim komisi. Link affiliate harus dibuat melalui fasilitas resmi program setelah listing dan kelayakan produk diperiksa.

### I. RESEARCH LIMITATIONS & UNRESOLVED QUESTIONS

Catat:

- Identitas produk yang belum pasti.
- Spesifikasi yang belum terverifikasi.
- Klaim yang hanya berasal dari produsen atau penjual.
- Tidak tersedianya pengujian independen.
- Harga/ketersediaan yang belum dapat dipastikan.
- Listing marketplace yang belum cocok secara meyakinkan.
- Kebutuhan pembeli yang belum jelas.
- Pertanyaan yang masih harus dijawab.

### J. FINAL RECOMMENDATION

Berikan kesimpulan ringkas dan netral. Pada mode synthetic, beri judul SIMULATED SCENARIO FIT — NOT A REAL BUYER RECOMMENDATION dan jangan menyatakan niat beli atau persetujuan pelanggan nyata:

- Apakah alternatif yang ditemukan benar-benar relevan dengan WA Brief?
- Alternatif mana yang layak dipertimbangkan dan untuk siapa?
- Apakah produk utama tetap lebih sesuai untuk kebutuhan awal?
- Apakah bukti sudah cukup untuk masuk ke laporan CekDulu?
- Apakah perlu pemeriksaan manusia sebelum dipublikasikan?
- Apa verifikasi lanjutan yang diperlukan sebelum link affiliate ditampilkan?

Gunakan salah satu hasil keputusan:

- `MAIN_PRODUCT_REMAINS_BEST_FIT`
- `ALTERNATIVE_WORTH_CONSIDERING`
- `MULTIPLE_VALID_OPTIONS`
- `NO_QUALIFIED_ALTERNATIVE`
- `INSUFFICIENT_EVIDENCE`
- `NOT_AUTHORIZED_BY_BUYER`
- `NO_DISCOVERY_NEEDED`

## 9. NOTEBOOKLM HANDOFF & DATA INTEGRITY

1. Jangan mengubah atau menulis ulang output asli Master Prompt 4.2.
2. Simpan output modul ini sebagai artefak terpisah.
3. Cantumkan Request ID, product_id, research_key, dan referensi riset utama jika tersedia.
4. Jangan menggabungkan bukti alternatif ke dalam bukti produk utama.
5. Jangan menyebut alternatif telah melalui SidePanel Review Extraction atau Review Audit jika tidak dilakukan.
6. Pertahankan URL sumber asli dan source namespace.
7. Jangan mengubah status UNKNOWN menjadi VERIFIED pada tahap sintesis.
8. Jangan menganggap rekomendasi alternatif sebagai endorsement atau jaminan kualitas.
9. Affiliate eligibility dan komisi harus diverifikasi secara terpisah.
10. Masukkan output riset utama dan output Alternative Product Discovery ke NotebookLM sebagai sumber terpisah.
11. Daftarkan artefak APD di `research_metadata.input_inventory` sebagai `ALTERNATIVE_PRODUCT_DISCOVERY_V2` (atau label adapter yang didukung), dan pertahankan file APD lengkap sebagai sidecar karena NotebookLM JSON Schema v1.2 tidak menambahkan top-level keys untuk APD.
12. Jika output diproses oleh NotebookLM, minta NotebookLM mempertahankan provenance, candidate scope, dan membedakan evidence produk utama dari evidence alternatif.
13. Jangan menganggap hasil sintesis NotebookLM sebagai validasi independen baru.

## 10. FINAL OPERATING INSTRUCTION

Jalankan decision gate terlebih dahulu. Pada jalur real, jika izin buyer tidak ada atau tidak jelas, gunakan canonical PERMISSION_UNKNOWN dan jangan melakukan discovery. Pada jalur synthetic, canonical discovery_gate_result tetap PERMISSION_UNKNOWN; discovery simulatif hanya boleh dilakukan jika operator memberi SIMULATION_DISCOVERY_AUTHORIZATION: YES secara terpisah. Untuk setiap alternatif yang ditemukan dan ditampilkan, WAJIB keluarkan field `product_name`, `brand`, `model`, `variant`, `official_product_url`, `shopee_product_url`, dan `listing_identity_status`; field tidak boleh dihilangkan dan URL tidak boleh ditebak. Jika gate real-buyer RUN_ALTERNATIVE_PRODUCT_DISCOVERY diizinkan atau simulation execution gate RUN_SIMULATED_ALTERNATIVE_PRODUCT_DISCOVERY diizinkan, bangun baseline dari tipe konteks yang benar, gunakan Product Manifest untuk mengikat identitas listing utama, dan gunakan Master Prompt 4.2 sebagai baseline bukti.

Lakukan pencarian dan verifikasi kandidat secara terpisah. Hasilkan maksimal tiga alternatif yang benar-benar relevan. Jangan memaksakan rekomendasi, jangan mengarang data, dan jangan menjadikan potensi affiliate sebagai dasar penilaian.

**Tujuan akhir:** pada jalur real, membantu pembeli memilih solusi yang sesuai dengan kebutuhan dan batasannya. Pada jalur synthetic, menguji kecocokan produk dan alternatif terhadap skenario persona berbasis evidence tanpa mengklaim persona sebagai pelanggan nyata, tanpa mengarang persetujuan buyer, dan tanpa mengubah simulasi menjadi rekomendasi pembelian personal.


## 11. VERSION 2.3 — FIELD REALITY SYNTHETIC WA BRIEF COMPATIBILITY

Versi 2.3 menambahkan adapter untuk menerima satu persona dari Field Reality Package B dengan struktur wa_brief kanonis. Jalur pelanggan nyata tetap dipertahankan. Jalur sintetis mempertahankan request_id: null, synthetic_scenario_id, persona_id, persona_status, provenance, synthetic notice, dan local Field Reality IDs.

Versi ini memisahkan buyer permission dari otorisasi operator: willing_to_consider_alternatives pada payload sintetis tidak memberikan persetujuan buyer. Simulated Alternative Product Discovery hanya boleh dijalankan dengan instruksi operator terpisah SIMULATION_DISCOVERY_AUTHORIZATION: YES; canonical discovery_gate_result tetap PERMISSION_UNKNOWN, sedangkan hasil eksekusi simulasi dicatat pada simulation_execution_gate.

Versi ini mengacu pada Canonical Data Contract v1.3 dan tidak mengubah NotebookLM JSON Schema v1.2. Product Discovery payload diarahkan ke Buyer-Need-Based Product Discovery; APD hanya menerima persona Product Research yang product_url-nya cocok dengan Product Manifest.

## 12. ROUTE ALIGNMENT — PRODUCT DISCOVERY SELECTED-MAIN-PRODUCT ADAPTER

APD v2.3 supports a real-buyer Product Discovery request only after the discovery flow has selected one main product. This adapter preserves the original buyer intent and does not turn the discovery request into a Product Research intake.

### 12.1 Required real Product Discovery handoff

Input A must contain:
- the original real WA Brief with `mode: PRODUCT_DISCOVERY`, original `request_id`, `product_url: null`, original `product_or_category`, buyer preferences and original `willing_to_consider_alternatives`;
- the BNBPD Discovery Dossier, including the selected candidate record;
- a separate selection reference with `candidate_id`, `selection_status: SELECTED`, selected listing URL, and a traceable selection event.

Input B Product Manifest must identify the exact selected listing. Input C Master Prompt 4.2 dossier must research that same listing and variant.

### 12.2 Identity and permission rules

1. Never rewrite the original WA Brief or populate its Product URL after selection. The selected product anchor belongs to the selection reference and Product Manifest.
2. The selection reference is a product-target pointer, not a second buyer brief and not evidence of product quality.
3. The original buyer's `willing_to_consider_alternatives` remains the sole real-buyer permission source.
4. `YES` permits the APD gate to evaluate relevance. It does not automatically mean discovery is needed.
5. `NO` yields `NOT_AUTHORIZED_BY_BUYER`; `UNKNOWN` or missing permission yields `PERMISSION_UNKNOWN`.
6. If selection record, Manifest, and Master Prompt dossier disagree on product/listing/variant, stop before searching and report `INPUT_IDENTITY_CONFLICT`.
7. Reconcile budget and hard constraints before discovery. If values conflict across the original WA Brief, BNBPD requirements, selection notes, or later operator messages, preserve all original values, flag `INPUT_BUDGET_CONFLICT`, and do not relax the strictest stated ceiling without explicit clarification.

### 12.3 Synthetic Product Discovery boundary

A Field Reality Package B persona with `mode: Product Discovery` is not a valid direct APD buyer-context input. Route it to BNBPD's synthetic adapter. After candidate selection and main-product research, APD simulation still requires a separately validated Product Research-mode synthetic context whose `product_url` matches the selected Product Manifest and a separate `SIMULATION_DISCOVERY_AUTHORIZATION: YES`. Never mutate the original Product Discovery persona to satisfy APD.

### 12.4 Non-automatic status

APD remains conditional after Master Prompt 4.2. A selected main product does not itself imply that alternatives are needed. If the APD gate is not met, record the correct gate outcome and do not perform searches.
