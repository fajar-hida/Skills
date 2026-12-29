> [!IMPORTANT]
> **VERSI ARSIP — JANGAN DIGUNAKAN UNTUK OPERASIONAL SAAT INI.**
> Panduan ini masih memuat versi lama Master Prompt 4.1.1, APD v2.0, dan NotebookLM Prompt 1.3.
> Gunakan [Panduan Workflow Operasional v1.1](Panduan_Workflow_Operasional_v1.1.md), yang selaras dengan CDC v1.4 dan workflow tiga jalur.
>
> ---

# PANDUAN WORKFLOW OPERASIONAL
## CekDulu — Consumer Intelligence & Product Reality Check Pipeline

**Versi panduan:** 1.2  
**Bahasa:** Indonesia  
**Status:** Panduan operasional utama  
**Berlaku untuk:** CekDulu Intake, SidePanel Skills 01–04, Google Search AI Mode Master Prompt 4.1.1, Alternative Product Discovery v2.0, NotebookLM Synthesis Prompt 1.3 (JSON Schema 1.2), dan Canonical Data Contract 1.1  
**Repository:** https://github.com/fajar-hida/Skills/tree/main/Research

---

## 1. Tujuan dan prinsip workflow

Panduan ini menjelaskan proses manual/semi-manual dari permintaan pembeli sampai laporan Product Reality Check yang telah diperiksa manusia.

CekDulu bukan mesin riset otomatis. Form intake mengumpulkan konteks pembeli dan membuka WhatsApp dengan brief yang telah diisi. Operator melakukan riset secara manual menggunakan Google Search AI Mode, SidePanel, dan NotebookLM, lalu menyusun serta memeriksa laporan.

Tujuan workflow:
1. Memahami kebutuhan, batasan, dan kekhawatiran pembeli.
2. Memisahkan konteks pembeli dari bukti tentang produk.
3. Mengumpulkan snapshot listing dan review marketplace bila tersedia.
4. Memverifikasi identitas, klaim, spesifikasi, pengalaman, nilai praktis, risiko, dan buyer fit melalui riset independen.
5. Menjalankan pencarian alternatif hanya jika keputusan gate dan izin pembeli mengizinkan.
6. Menyintesis seluruh artefak tanpa menghilangkan provenance.
7. Melakukan pemeriksaan manusia sebelum hasil diberikan kepada pembeli atau dipublikasikan.

> Prinsip utama: satu Request ID mengikat satu permintaan pembeli. Satu riset produk utama berfokus pada satu listing target. Identitas produk utama, listing, varian, dan kandidat alternatif tidak boleh dicampur.

### 1.1 Prinsip bukti yang tidak boleh dilanggar

- WA Brief adalah **buyer context**, bukan bukti kualitas, spesifikasi, keamanan, cacat, atau performa produk.
- Product Manifest adalah snapshot listing, bukan verifikasi independen.
- Review SidePanel hanya berlaku untuk listing/varian yang cocok dan record yang benar-benar diekstrak.
- Audit PASS berarti integritas dataset lulus pemeriksaan yang dapat dilakukan, bukan produk berkualitas atau review autentik.
- AI_MODE dan SIDEPANEL harus tetap memiliki namespace, Source ID, Evidence ID, dan provenance masing-masing.
- Discovery lead bukan qualified alternative. Alternatif baru boleh disebut telah dievaluasi setelah proses APD v2.0 selesai.
- Tidak boleh ada rekomendasi alternatif yang dipaksakan.
- Tidak ditemukan bukti bukan berarti klaim terbukti salah atau produk pasti buruk.
- Affiliate link dan peluang komisi tidak boleh memengaruhi analisis, ranking, buyer fit, atau rekomendasi.

## 2. Dokumen acuan dan versi

| Komponen | Lokasi repository | Peran |
|---|---|---|
| Canonical Data Contract 1.1 | [Canonical Data Contract](Canonical_Data_Contract_v1.0.md) | Kontrak identitas, ID, evidence, enum, dan kompatibilitas |
| CekDulu app/intake | [Research/CekDulu](CekDulu/) | Form permintaan dan pembentukan WA Brief |
| SidePanel Skills 01–04 | [SidePanel](SidePanel/README.md) | Snapshot listing, ekstraksi review, audit, dan ekspor |
| Master Prompt 4.1.1 | [ModeAI Master Prompt](ModeAI/ModeAI_Master_Prompt_4.1_Product_Value_Intelligence.md) | Riset independen produk utama dan pipeline handoff |
| Alternative Product Discovery v2.0 | [APD Prompt](ModeAI/Alternative_Product_Discovery_Prompt_v1.0.md) | Riset kandidat alternatif setelah gate lolos |
| NotebookLM Prompt 1.3 / Schema 1.2 | [NotebookLM Synthesis Prompt](NotebookLM/NotebookLM_Synthesis_Prompt_v1.1.md) | Sintesis artefak pipeline ke JSON schema 1.2 |
| Panduan ini | [Panduan Workflow Operasional](Panduan_Workflow_Operasional_v1.0.md) | Urutan kerja operator end-to-end |

**Urutan otoritas:** Canonical Data Contract mengatur kontrak lintas tahap. Prompt/skill mengatur pelaksanaan tahap masing-masing. Panduan ini mengatur urutan operasional. Jika ditemukan konflik, jangan menebak atau mengubah data mentah; catat konflik dan lakukan pemeriksaan sebelum melanjutkan.

**Catatan kompatibilitas nama file:** beberapa path masih menggunakan akhiran v1.0/v1.1 untuk menjaga tautan dan referensi repository. Ikuti versi yang tertulis di dalam dokumen, bukan hanya nama file.

## 3. Peta pipeline

~~~text
CekDulu Intake / WA Brief
          |
          v
Validasi Request ID + Product URL + buyer context
          |
          v
SidePanel Product Manifest (listing target)
          |
          +-------------------------------+
          |                               |
          v                               v
SidePanel Review Workflow           Google Search AI Mode
Skill 02 -> 03 -> 04                 Master Prompt 4.1.1
(optional, if useful)                Main-product dossier
          |                               |
          +---------------+---------------+
                          |
                          v
              Main-product research gate
                          |
                          v
             Alternative discovery decision gate
                          |
             +------------+-------------+
             |                          |
      Gate allows + buyer          Gate does not allow /
      permission confirmed         no need / unknown /
             |                     insufficient research
             v                          |
       APD v2.0 (separate)               |
             |                          |
             +-------------+------------+
                           |
                           v
              NotebookLM Prompt 1.3
                 JSON Schema 1.2
                           |
                           v
             Human / data / safety review
                           |
                           v
             Buyer report / content draft
                           |
                           v
            Human release / affiliate disclosure
~~~

Tahap SidePanel dan AI Mode dapat berjalan paralel setelah Product URL dan konteks listing tersedia. SidePanel review extraction bersifat opsional sesuai kebutuhan, akses, dan nilai tambah sampel. Master Prompt 4.1.1 tetap harus melakukan riset independen untuk produk utama.

## 4. Persiapan dan intake

### 4.1 Terima permintaan CekDulu

Input utama berasal dari form CekDulu dan diteruskan melalui WhatsApp. Periksa bahwa WA Brief memuat field berikut:

| Field WA Brief | Cara penggunaan |
|---|---|
| Request ID | ID penghubung semua artefak permintaan |
| Product URL | Listing target yang akan diteliti |
| Purchase Goal | Tujuan pembelian menurut pembeli |
| Problem to Solve / Avoid | Masalah/hasil yang ingin diselesaikan atau dihindari |
| Budget | Batas anggaran yang dinyatakan pembeli |
| Main Priority | Prioritas pembeli |
| Main Concerns | Pertanyaan atau risiko yang ingin diperiksa |
| Willing to consider alternatives | Izin eksplisit untuk mempertimbangkan alternatif |
| Additional Information | Konteks tambahan yang dinyatakan pembeli |

Jika ada field kosong, pertahankan sebagai UNKNOWN/NOT_PROVIDED sesuai jenis field. Jangan melengkapi dengan tebakan.

### 4.2 Validasi intake

Sebelum riset:
- Pastikan Product URL dapat dibuka dan memang merupakan target pembeli.
- Pastikan Request ID dipertahankan persis.
- Catat tanggal penerimaan permintaan.
- Simpan WA Brief asli tanpa mengubah makna jawaban.
- Bila URL tidak dapat diakses atau tidak mengarah ke produk yang dimaksud, minta klarifikasi sebelum mengunci target.
- Jangan menganggap buyer concern sebagai fakta atau bukti bahwa produk memiliki masalah tersebut.

### 4.3 Struktur folder kerja

Gunakan satu folder per Request ID. Contoh:

~~~text
Research_Output/
└── PRC-XXXXXXXX/
    ├── 00_intake/
    │   └── wa_brief.md
    ├── 01_main_product/
    │   ├── product_manifest.yaml
    │   ├── sidepanel_extraction/
    │   ├── sidepanel_audit/
    │   ├── sidepanel_export/
    │   └── master_prompt_4_1_1_dossier.md
    ├── 02_alternatives/
    │   └── apd_v2_output.md
    ├── 03_notebooklm/
    │   ├── source_inventory.md
    │   └── notebooklm_synthesis.json
    └── 04_delivery/
        ├── buyer_report.md
        └── publication_assets/
~~~

Folder dan nama file boleh disesuaikan, tetapi jangan menghilangkan Request ID, product scope, versi artefak, atau hubungan antar-output.

## 5. Tahap A — SidePanel: Product Manifest dan review (opsional)

### Tahap 1 — Buat Product Manifest (Skill 01)

**Tujuan:** menangkap snapshot satu listing target.

1. Buka Product URL dari WA Brief.
2. Pastikan halaman yang aktif adalah listing yang dimaksud.
3. Jalankan Skill 01 — Shopee Product Profiler.
4. Minta Product Manifest v2.0 dan catat hanya informasi yang benar-benar terlihat.
5. Simpan output dan periksa product_id, research_key, product_url, shop, varian, tanggal koleksi, serta status akses.

Perintah:

~~~text
Buat Product Manifest v2.0 untuk listing pada tab ini.
Pertahankan seluruh field wajib. Catat hanya informasi yang benar-benar terlihat.
Tandai informasi yang tidak tersedia sebagai UNKNOWN.
Jangan melakukan analisis kualitas produk atau memverifikasi klaim penjual.
~~~

**Quality gate:**
- [ ] Manifest mewakili satu listing.
- [ ] Product URL cocok dengan WA Brief.
- [ ] product_id unik untuk listing tersebut.
- [ ] Varian dan seller claims dicatat tanpa asumsi.
- [ ] Data yang tidak terlihat tidak diisi dengan tebakan.

Jika Product URL dan Manifest konflik, hentikan proses dan selesaikan identitas target. Jangan melanjutkan dengan asumsi.

### Tahap 2 — Ekstrak review (Skill 02, bila diperlukan)

Jalankan tahap ini bila review marketplace relevan untuk pertanyaan pembeli dan dapat diakses.

1. Tetap berada pada listing yang sama dengan Manifest.
2. Pilih filter rating/urutan yang ingin diambil.
3. Pastikan kartu review terlihat dan selesai dimuat.
4. Jalankan Skill 02 untuk mengekstrak hanya kartu yang terlihat.
5. Simpan CSV dan seluruh metadata ekstraksi.
6. Lanjutkan halaman secara manual; pertahankan collection_id untuk filter yang sama.
7. Gunakan collection_id berbeda untuk filter rating berbeda.

Perintah awal:

~~~text
Mulai koleksi ulasan untuk listing ini menggunakan Product Manifest berikut.
Ekstrak hanya kartu ulasan yang terlihat dan dapat dibaca pada halaman aktif.
Jangan membuat analisis kualitas produk atau rekomendasi.
~~~

Perintah lanjutan:

~~~text
Lanjutkan collection yang sama untuk product_id ini.
Ekstrak hanya record baru yang terlihat pada halaman aktif.
Pertahankan collection_id untuk filter rating yang sama.
Jangan mengulang record yang sudah diekstrak.
~~~

Aturan:
- Pertahankan original_text verbatim.
- Jangan menghapus review kosong, parsial, logistik, media-only, atau kandidat duplikat secara diam-diam.
- Simpan Page Metadata, Extraction Audit, Collection Progress, dan Handoff Note.
- Jangan mengklaim sampel sebagai seluruh review listing.
- Jangan menyimpulkan review autentik atau palsu hanya dari hasil ekstraksi.

### Tahap 3 — Audit review (Skill 03)

Berikan Product Manifest, seluruh CSV, metadata ekstraksi, dan target pengumpulan bila ada. Jalankan Skill 03 untuk memeriksa identitas, struktur, provenance, duplikasi, dan coverage.

Perintah:

~~~text
Audit seluruh record ulasan yang tersedia untuk product_id ini.
Gunakan Product Manifest dan seluruh metadata ekstraksi yang saya berikan.
Periksa identitas, konsistensi record, provenance, duplikasi, dan coverage.
Jangan menghapus atau mengubah record maupun original_text.
Laporkan input yang tidak tersedia sebagai NOT_PROVIDED atau status yang sesuai.
~~~

Status audit: PASS, PASS_WITH_WARNINGS, NEEDS_REVIEW, FAIL. Handoff Auditor: READY_FOR_EXPORT, READY_WITH_WARNINGS, NOT_READY.

Jika FAIL atau ada konflik identitas kritis, jangan melakukan full export. Perbaiki atau pisahkan data konflik terlebih dahulu. Audit PASS bukan penilaian kualitas produk.

### Tahap 4 — Ekspor SidePanel (Skill 04)

Berikan Manifest, seluruh CSV, metadata, laporan audit, dan catatan keterbatasan.

Perintah:

~~~text
Konsolidasikan seluruh input yang saya berikan untuk product_id ini.
Pertahankan Product Manifest, header CSV kanonis, original_text,
provenance, hasil audit, coverage, dan seluruh keterbatasan.
Buat Master CSV, NotebookLM Raw Text, Export Package Summary,
Provenance Register, dan evidence_mapping sesuai Canonical Data Contract 1.1.
Jangan mengubah atau mengarang ID.
~~~

Pastikan paket mencakup Export Package Summary, Manifest, Export Inventory, Consolidation Audit, Provenance Register, Audit and Handoff Status, Master CSV, NotebookLM Raw Text, Coverage and Limitations, Handoff Note, dan Evidence Mapping.

**Quality gate:**
- [ ] Header CSV kanonis 23 kolom tidak berubah.
- [ ] Jumlah input/output dapat direkonsiliasi.
- [ ] original_text tetap verbatim.
- [ ] Evidence Mapping menggunakan ID dan locator yang benar.
- [ ] Audit Status, Handoff Status, dan Export Readiness tidak disamakan.
- [ ] PARTIAL_EXPORT hanya digunakan sebagai status Exporter.
- [ ] Coverage dan keterbatasan dinyatakan eksplisit.

Jika SidePanel tidak dijalankan, catat artefak sebagai NOT_PROVIDED/NOT_RUN pada inventory. Jangan mengarang review atau audit untuk melengkapi paket.

## 6. Tahap B — Riset produk utama dengan Google Search AI Mode

### Tahap 5 — Jalankan Master Prompt 4.1.1

Master Prompt 4.1.1 adalah riset produk utama. Ia bukan tahap Alternative Product Discovery penuh.

1. Buka **Google Search AI Mode** (bukan Gemini Chrome Side Panel).
2. Salin Master Prompt 4.1.1 secara lengkap.
3. Berikan WA Brief sebagai konteks pembeli.
4. Berikan Product Manifest bila tersedia.
5. Berikan hasil SidePanel sebagai referensi listing/review bila tersedia; jangan mengubahnya menjadi bukti independen.
6. Jalankan riset dengan pendekatan evidence-first, verifikasi identitas, pencarian sumber yang relevan, pemeriksaan kontradiksi, dan pencatatan keterbatasan.
7. Simpan seluruh dossier Markdown termasuk NOTEBOOKLM HANDOFF DATA dan pipeline_handoff.

Perintah eksekusi:

~~~text
Lakukan riset produk utama sesuai Master Prompt 4.1.1 untuk Request ID ini.
Gunakan WA Brief hanya sebagai konteks kebutuhan dan batasan pembeli,
bukan sebagai bukti tentang kualitas atau kondisi produk.
Gunakan Product Manifest sebagai referensi listing, bukan fakta terverifikasi.
Pisahkan bukti AI_MODE dari data SIDEPANEL.
Verifikasi identitas, klaim, spesifikasi, pengalaman, risiko, nilai praktis,
problem-solution mapping, dan buyer fit melalui sumber yang dapat ditelusuri.
Jangan menjalankan Alternative Product Discovery penuh pada tahap ini.
Pastikan output memiliki NOTEBOOKLM HANDOFF DATA dan pipeline_handoff.
Jangan mengarang sumber, URL, kutipan, pengujian, locator, atau ID.
~~~

### 6.1 Bagian dossier yang harus diperiksa

- Metadata riset dan research_run_id.
- Listing identity dan canonical product identity secara terpisah.
- Source Registry dan Evidence Ledger dengan ID stabil.
- Findings, klaim vs realitas, konflik, limitations, dan open questions.
- Spesifikasi dan klaim produsen/penjual yang diverifikasi terpisah.
- Pengalaman pengguna beserta batas representativitas.
- Failure modes dan root cause dengan tingkat pembuktian yang tepat.
- Problem-Solution Intelligence dan keselamatan solusi.
- Kompetitor/konteks pasar serta discovery leads, bukan rekomendasi alternatif final.
- Buyer fit, recommendation, dan trade-off.
- NOTEBOOKLM HANDOFF DATA.
- pipeline_handoff dan keputusan gate alternatif.

### 6.2 Quality gate riset utama

- [ ] Research run memiliki ID.
- [ ] Setiap sumber dan evidence dapat ditelusuri.
- [ ] Namespace AI_MODE dan SIDEPANEL tidak tercampur.
- [ ] Klaim seller/manufacturer tidak diperlakukan sebagai fakta terverifikasi.
- [ ] Keluhan tunggal tidak digeneralisasi menjadi failure umum.
- [ ] CAP-AI, NEED-AI, UP-AI, PRB-AI, MAP-AI, dan VAL-AI dipisahkan.
- [ ] User problem (UP-AI) tidak disamakan dengan product limitation/defect (PRB-AI).
- [ ] Buyer concerns tidak ditulis sebagai temuan risiko tanpa bukti.
- [ ] Status UNKNOWN/UNVERIFIED dipertahankan jika bukti tidak cukup.
- [ ] Handoff dan gate tersedia serta konsisten dengan isi dossier.

Jangan lanjut ke sintesis final bila identitas produk utama belum jelas atau dossier tidak memiliki handoff yang dapat diperiksa.

## 7. Tahap C — Keputusan dan riset alternatif

### Tahap 6 — Periksa Alternative Product Discovery decision gate

Master Prompt 4.1.1 harus menghasilkan salah satu keputusan berikut:

| Gate outcome | Tindakan operator |
|---|---|
| RUN_ALTERNATIVE_PRODUCT_DISCOVERY | Lanjut ke APD v2.0 hanya jika izin pembeli YES |
| NO_DISCOVERY_NEEDED | Tidak perlu menjalankan APD; jangan mengklaim alternatif telah diteliti |
| NOT_AUTHORIZED_BY_BUYER | Jangan menjalankan atau merekomendasikan alternatif |
| PERMISSION_UNKNOWN | Minta konfirmasi pembeli; jangan mengasumsikan izin |
| INSUFFICIENT_MAIN_RESEARCH | Lengkapi riset produk utama lebih dahulu |

**Aturan otorisasi:** gate RUN saja tidak cukup. Field “Willing to consider alternatives” pada WA Brief harus bernilai YES. Jika NO, jangan jalankan APD. Jika UNKNOWN/tidak tersedia, minta izin secara eksplisit sebelum menjalankan APD.

Jangan gunakan APD untuk menutupi riset produk utama yang belum memadai.

### Tahap 7 — Jalankan Alternative Product Discovery v2.0 (kondisional)

Jalankan hanya jika:
1. Gate = RUN_ALTERNATIVE_PRODUCT_DISCOVERY.
2. Izin pembeli = YES.
3. Riset produk utama telah melewati quality gate.
4. Input APD tersedia.

Input APD:
- WA Brief.
- Product Manifest produk utama.
- Dossier Master Prompt 4.1.1.
- SidePanel review dataset opsional dan hanya untuk produk utama; bukan bukti kualitas kandidat alternatif.

Gunakan Alternative Product Discovery v2.0 (file repository masih bernama Alternative_Product_Discovery_Prompt_v1.0.md). APD merupakan riset terpisah yang wajib memverifikasi identitas, listing/model/varian, bukti, harga/ketersediaan, strengths, limitations, buyer fit, dan perbandingan terhadap konteks pembeli.

Perintah eksekusi:

~~~text
Jalankan Alternative Product Discovery v2.0 hanya untuk Request ID ini.
Gunakan WA Brief sebagai konteks buyer fit dan Master Prompt 4.1.1 dossier
sebagai konteks produk utama serta alasan discovery.
Verifikasi setiap kandidat secara independen.
Jangan menggunakan review SidePanel produk utama sebagai bukti kandidat.
Pisahkan discovery lead dari qualified alternative.
Maksimum tiga alternatif yang benar-benar lolos kualifikasi; jangan memaksakan jumlah.
Jika tidak ada kandidat yang cukup terverifikasi dan cocok, nyatakan tidak ada alternatif
yang memenuhi syarat dan jelaskan keterbatasannya.
Pertahankan Source ID, Evidence ID, candidate_id, product_id, dan provenance.
Jangan mengarang harga, ketersediaan, URL, spesifikasi, atau kelayakan affiliate.
~~~

**Quality gate APD:**
- [ ] Gate dan izin pembeli terdokumentasi.
- [ ] Setiap kandidat memiliki identitas yang diverifikasi secara independen.
- [ ] Bukti kandidat berasal dari sumber kandidat itu sendiri.
- [ ] Product ID/identity kandidat tidak menggunakan ID produk utama.
- [ ] Buyer fit memakai kriteria WA Brief yang sama.
- [ ] Tidak ada ranking berdasarkan rating/harga/jumlah review semata.
- [ ] Maksimum tiga qualified alternatives; nol alternatif adalah hasil yang sah.
- [ ] Affiliate eligibility/link hanya dicatat jika benar-benar tersedia dan diverifikasi.
- [ ] Source/Evidence ID dan keterbatasan dipertahankan.

Jika APD tidak dijalankan, catat NOT_PROVIDED / NOT_RUN atau NOT_APPLICABLE sesuai alasan. Kehadiran competitor context atau discovery lead dalam dossier utama tidak berarti APD telah dilakukan.

## 8. Tahap D — Sintesis NotebookLM

### Tahap 8 — Siapkan notebook dan sumber

Gunakan satu notebook untuk satu Request ID / satu produk utama. Tambahkan artefak yang benar-benar tersedia:

**Artefak pipeline utama**
1. WA Brief.
2. Product Manifest produk utama.
3. SidePanel Export Package Summary.
4. Master CSV dan NotebookLM Raw Text.
5. Provenance Register, Evidence Mapping, Audit/Handoff Status, Coverage and Limitations.
6. Dossier Master Prompt 4.1.1 termasuk NOTEBOOKLM HANDOFF DATA dan pipeline_handoff.

**Artefak kondisional**
7. Output APD v2.0 hanya jika benar-benar dijalankan.
8. Manual, datasheet, garansi, pengujian independen, regulasi/recall, dan sumber lain yang memang digunakan.

Jangan menambahkan prompt sebagai sumber bukti produk. Prompt adalah instruksi pemrosesan. Jangan menandai artefak yang tidak ada sebagai telah disertakan.

### Tahap 9 — Jalankan NotebookLM Synthesis Prompt 1.3

Gunakan file NotebookLM Synthesis Prompt. Versi prompt saat ini **1.3**, sedangkan **JSON Schema tetap 1.2**.

1. Salin instruksi prompt dan addendum secara lengkap.
2. Pastikan seluruh sumber yang relevan telah ditambahkan.
3. Jalankan sintesis untuk produk utama dan artefak pipeline pada Request ID yang sama.
4. Simpan satu objek JSON valid sebagai draft.
5. Simpan raw input terpisah dari JSON sintesis.

Perintah:

~~~text
Lakukan sintesis untuk Request ID dan produk utama ini saja.
Ikuti NotebookLM Synthesis Prompt 1.3 dan JSON Schema 1.2
serta Canonical Data Contract 1.1.
Ikuti urutan pipeline CekDulu dan catat seluruh artefak dalam
research_metadata.input_inventory.
Pertahankan Source ID dan Evidence ID upstream persis seperti input.
Pisahkan buyer context, SIDEPANEL, AI_MODE, dan APD v2.0.
Jangan menganggap tahap yang tidak diberikan telah dilakukan.
Jangan mengarang bukti, ID, harga, URL, atau hasil riset.
Keluarkan tepat satu objek JSON valid sesuai schema_version 1.2,
tanpa Markdown fence atau teks di luar JSON.
~~~

### 9.1 Aturan sintesis yang wajib

- Prompt 1.3 tidak mengubah bentuk JSON Schema 1.2.
- research_metadata.input_inventory mencatat artefak pipeline, keberadaan, status tahap, namespace, product scope, dan referensinya.
- research_metadata.research_run_id tetap menunjuk riset produk utama; jangan menggantinya dengan APD run ID.
- WA Brief adalah buyer context; bukan product evidence.
- Produk utama tetap satu-satunya objek product_identity.
- Identitas dan bukti kandidat alternatif tetap terpisah dan diberi scope yang eksplisit.
- Jangan mengalokasikan ulang Source ID/Evidence ID dari SidePanel atau AI Mode.
- Jika schema tidak dapat merepresentasikan detail alternatif tanpa kehilangan identitas/provenance, pertahankan artefak APD terpisah dan catat limitation/open question. Jangan mengubah schema diam-diam.
- Jika APD tidak diberikan, nyatakan NOT_PROVIDED/NOT_RUN; jangan mengarang alternatif.
- NotebookLM menghasilkan draft; tidak berwenang menyetujui publikasi.

### 9.2 Quality gate JSON

- [ ] JSON dapat diparse.
- [ ] schema_version = 1.2.
- [ ] synthesis_prompt_version = 1.3.
- [ ] Request ID dan product_id produk utama konsisten.
- [ ] input_inventory mencatat artefak yang tersedia dan yang tidak tersedia.
- [ ] Semua Source ID/Evidence ID upstream tetap persis.
- [ ] Evidence menunjuk source yang benar.
- [ ] Product identity utama tidak memuat identitas kandidat alternatif.
- [ ] Buyer context tidak diubah menjadi bukti produk.
- [ ] Konflik, keterbatasan, counter-evidence, dan open questions tidak hilang.
- [ ] Solution taxonomy dan safety fields lengkap.
- [ ] Recommendation proporsional dengan kekuatan bukti.
- [ ] Publication status tetap draft/review status yang diizinkan; bukan APPROVED/PUBLISHED.

## 10. Tahap E — Human review, laporan pembeli, dan publikasi

NotebookLM bukan tahap final otomatis. Operator/editor harus meninjau:

1. Kecocokan Request ID, Product URL, Manifest, dan produk utama.
2. Listing identity, canonical identity, serta varian.
3. Kualitas sumber, Source/Evidence references, dan provenance.
4. Pemisahan buyer context dari temuan produk.
5. Temuan utama, kontradiksi, confidence, dan limitations.
6. Keamanan dan kelayakan solusi/workaround.
7. Buyer fit dan rekomendasi produk utama.
8. Gate, izin pembeli, serta hasil APD bila ada.
9. Ketepatan perbandingan alternatif dan scope bukti.
10. Disclosure affiliate dan potensi konflik kepentingan.

### 10.1 Isi minimal laporan pembeli

Laporan akhir sebaiknya menjawab:
- Produk apa yang sebenarnya diteliti (listing/model/varian).
- Apa yang dapat dan tidak dapat diverifikasi.
- Kebutuhan pembeli mana yang dapat dipenuhi dan dalam kondisi apa.
- Masalah/risiko yang didukung bukti dan mana yang masih belum pasti.
- Nilai praktis produk serta trade-off.
- Siapa yang cocok dan tidak cocok membeli produk tersebut.
- Apakah ada alternatif yang benar-benar telah diverifikasi (jika APD dijalankan).
- Rekomendasi bersyarat, confidence, dan keterbatasan.
- Sumber utama dan disclosure affiliate yang relevan.

### 10.2 Disclosure dan independensi

Jika laporan memuat tautan affiliate, jelaskan secara transparan bahwa operator dapat memperoleh komisi dari pembelian yang memenuhi syarat. Komisi tidak boleh menjadi dasar rekomendasi atau memengaruhi penilaian buyer fit. Jangan mengklaim tautan/produk memenuhi syarat affiliate jika belum diverifikasi.

Sebelum laporan dibagikan atau konten dipublikasikan, lakukan pemeriksaan manusia. Jangan mengubah draft menjadi APPROVED/PUBLISHED hanya karena JSON valid.

## 11. Status pipeline dan tindakan saat terjadi masalah

| Kondisi/status | Tindakan |
|---|---|
| WA Brief tidak lengkap | Tandai field kosong; minta klarifikasi hanya bila diperlukan untuk melanjutkan |
| Product URL tidak cocok dengan Manifest | Hentikan proses dan verifikasi target |
| SidePanel tidak tersedia | Catat NOT_PROVIDED/NOT_RUN; lanjutkan hanya jika riset independen masih memadai |
| Review dataset Audit FAIL | Jangan gunakan sebagai dataset gabungan; perbaiki atau pisahkan konflik |
| Audit tidak diberikan | Catat AUDIT_NOT_PROVIDED; jangan mengklaim telah diaudit |
| Evidence Mapping tidak ada | Tandai traceability PARTIAL; jangan membuat Evidence ID sendiri |
| AI Mode tidak menemukan bukti | Catat status pencarian/akses yang tepat; jangan mengarang sumber |
| Main research belum memadai | Gate INSUFFICIENT_MAIN_RESEARCH; lengkapi dossier utama sebelum APD |
| Izin alternatif NO | Gate NOT_AUTHORIZED_BY_BUYER; jangan menjalankan APD |
| Izin alternatif UNKNOWN | Gate PERMISSION_UNKNOWN; minta izin sebelum APD |
| APD tidak dijalankan | Catat NOT_RUN/NOT_PROVIDED atau NOT_APPLICABLE sesuai alasan |
| Tidak ada alternatif lolos | Nyatakan tidak ada qualified alternative; jangan memaksakan rekomendasi |
| Identitas kandidat konflik | Jangan sebut sebagai qualified alternative |
| Source/Evidence ID tidak cocok | Catat conflict dan lakukan human review |
| Root cause belum terbukti | Labeli HYPOTHESIS/USER_REPORTED sesuai bukti |
| Solusi belum dinilai aman | NOT_ASSESSED/NEEDS_REVIEW; jangan menyajikan sebagai instruksi aman |
| JSON tidak valid | Ulangi sintesis dengan koreksi spesifik; jangan mengubah evidence tanpa jejak |
| Schema tidak dapat mewakili data APD | Pertahankan APD sebagai artefak terpisah; catat limitation; jangan ubah schema |
| Identitas produk utama belum terselesaikan | BLOCKED_IDENTITY/NEEDS_HUMAN_REVIEW; jangan publikasi |

Status gate yang sah adalah RUN_ALTERNATIVE_PRODUCT_DISCOVERY, NO_DISCOVERY_NEEDED, NOT_AUTHORIZED_BY_BUYER, PERMISSION_UNKNOWN, dan INSUFFICIENT_MAIN_RESEARCH. Ejaan status harus mengikuti kontrak/prompt; jangan gunakan variasi typo.

## 12. Checklist akhir operator

### Intake dan identitas
- [ ] Request ID tersimpan dan konsisten.
- [ ] Product URL sesuai permintaan.
- [ ] Buyer context dipisahkan dari product evidence.
- [ ] Satu produk utama/listing menjadi fokus dossier.

### Evidence dan riset
- [ ] Product Manifest diperlakukan sebagai snapshot listing.
- [ ] SidePanel hanya digunakan sesuai scope listing/varian.
- [ ] AI_MODE dan SIDEPANEL tetap terpisah.
- [ ] Source ID/Evidence ID dapat ditelusuri.
- [ ] Workstream Product Value & Problem Solving lengkap atau kekosongannya dinyatakan.
- [ ] Conflicts, limitations, dan open questions dipertahankan.

### Alternative discovery
- [ ] Gate outcome tercatat.
- [ ] Izin pembeli YES sebelum APD dijalankan.
- [ ] APD hanya dijalankan setelah riset utama memadai.
- [ ] Kandidat alternatif memiliki identitas dan bukti independen.
- [ ] Tidak ada alternatif yang dipaksakan.

### NotebookLM dan delivery
- [ ] NotebookLM Prompt 1.3 dan Schema 1.2 digunakan.
- [ ] input_inventory mencatat artefak dan status yang sebenarnya.
- [ ] JSON valid dan seluruh referensi konsisten.
- [ ] Human review selesai.
- [ ] Rekomendasi sesuai bukti dan konteks pembeli.
- [ ] Affiliate disclosure disertakan bila relevan.
- [ ] Raw artifacts disimpan terpisah dari sintesis dan laporan pembeli.

## 13. Batas operasional

- Workflow ini manual/semi-manual; GitHub menyimpan instruksi, bukan menjalankan pipeline.
- Mengisi form CekDulu tidak otomatis menjalankan riset atau mengimpor hasil ke NotebookLM.
- Operator bertanggung jawab memindahkan artefak ke tahap berikutnya dan memeriksa hasil.
- Jangan mengklaim semua review atau semua sumber telah diperiksa jika hanya sebagian yang dapat diakses.
- Jangan mengarang ID, URL, kutipan, harga, ketersediaan, pengujian, atau hasil.
- Jangan mengubah raw data untuk menyelaraskan kesimpulan.
- Jangan menyamakan jumlah sumber dengan kekuatan bukti.
- Jangan menyajikan diagnosis teknis atau DIY fix yang belum dinilai keselamatannya sebagai instruksi aman.
- Jangan mempublikasikan draft sintesis tanpa human review.

## 14. Versioning dan perubahan kontrak

Jika perubahan menyentuh field/key JSON, enum, pola ID, mapping, header CSV, identity resolution, atau makna data, periksa Canonical Data Contract dan semua downstream skill/prompt terlebih dahulu.

Perubahan redaksi operasional yang tidak mengubah kontrak dapat menaikkan versi panduan tanpa menaikkan schema. Perubahan schema harus dikelola sebagai migrasi terpisah dan tidak boleh dilakukan diam-diam.

## 15. Referensi repository

- [Research folder](https://github.com/fajar-hida/Skills/tree/main/Research)
- [Canonical Data Contract 1.1](Canonical_Data_Contract_v1.0.md)
- [CekDulu](CekDulu/)
- [SidePanel Skills](SidePanel/README.md)
- [Master Prompt 4.1.1](ModeAI/ModeAI_Master_Prompt_4.1_Product_Value_Intelligence.md)
- [Alternative Product Discovery v2.0](ModeAI/Alternative_Product_Discovery_Prompt_v1.0.md)
- [NotebookLM Prompt 1.3 / Schema 1.2](NotebookLM/NotebookLM_Synthesis_Prompt_v1.1.md)
