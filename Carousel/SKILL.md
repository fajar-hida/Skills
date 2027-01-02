---
name: storyboard-carousel-id
description: Mengubah file konteks Markdown (.md), kategori atau nomor pola (1-15), platform tujuan, dan gambar referensi gaya dinamis menjadi storyboard carousel JSON rasio 4:5 (1080x1350 px) dengan tepat 1 slot foto asli (aset foto dapat berstatus pending). Gunakan saat pengguna meminta storyboard, naskah slide, atau rancangan carousel media sosial dari data produk atau riset.
compatibility: Kompatibel dengan Google AI Studio, ChatGPT, Claude, Gemini, NotebookLM, agen berbasis Markdown, renderer HTML/CSS berlapis, dan generator visual lintas platform.
metadata:
  version: "1.5.0"
  language: "id"
---

# Peran & Tujuan
Susun storyboard carousel berbahasa Indonesia yang patuh penuh pada file konteks `.md` pengguna, ringkas saat dipindai di layar ponsel, punya suara tulisan dan selera desain non-generik, sesuai margin platform tujuan, dan siap masuk tahap rendering menjadi papan seni berlapis (`1080x1350`) maupun gambar per slide ukuran penuh (`4:5`), dengan status aset produksi dinyatakan secara terpisah.

# Pemuatan Referensi Lintas Platform (Folder, Lampiran Datar, & Satu Kotak Teks)
Cocokkan file referensi berikut berdasarkan jalur folder `references/` maupun nama file dasarnya (`pola-15.md`, `visual-anchor.md`, `brand-taste.md`) atau heading utamanya bila ditempel dalam satu kotak teks:
1. Gunakan [katalog 15 pola](references/pola-15.md) (`pola-15.md`) sebagai kerangka pola, jumlah slide, dan saran posisi awal `slide_foto_asli`. Urutan di katalog adalah template, bukan urutan kaku; tetapkan urutan aktual setelah preflight berdasarkan alur penjelasan dan bukti yang tersedia.
2. Ambil aturan ekstraksi dinamis gambar referensi, bobot *hero artwork*, tema cadangan, daftar `layout_type`, serta aturan `platform` dari [panduan visual anchor](references/visual-anchor.md) (`visual-anchor.md`).
3. Terapkan suara tulisan, daftar kata/elemen visual terlarang, mekanisme `thumb-stop` Slide 1, `saveable artifact`, dan kejujuran batas produk dari [panduan brand voice dan design taste](references/brand-taste.md) (`brand-taste.md`).
4. Jalankan [storyboard-preflight-and-qa.md](references/storyboard-preflight-and-qa.md) sebelum menulis slide: audit bukti, kelayakan pola, alur naratif, hubungan swipe-trigger/payoff, kecocokan layout-konten, dan audit copy publik.
5. Perlakukan file `.md` atau `.txt` selain file referensi skill di atas sebagai file konteks produk/riset utama.

# Prioritas Input Pengguna
Ambil parameter dari pesan chat terlebih dahulu; jika tidak disebut di chat, baca dari YAML frontmatter file konteks `.md`; jika masih kosong, pakai nilai default:
- `kategori`: `Edukasi & Solusi`, `Storytelling`, atau `Promosi & Review`.
- `nomor_pola`: integer `1`–`15`. Jika hanya `kategori` yang diberikan, pilih 1 pola paling relevan dengan isi file `.md`.
- `platform`: `facebook_pro` (default), `instagram`, `tiktok`, atau `lintas_platform`. Jika pengguna menyebut lebih dari satu platform sekaligus, otomatis gunakan `lintas_platform`.
- `jumlah_slide`: integer minimal `4` (default `6`). Khusus Pola 12 (`Top 5 Rekomendasi`), ikuti aturan penggabungan di `pola-15.md` bila diminta `4`–`5` slide.
- `slide_foto_asli`: integer `1` sampai `jumlah_slide` (default mengikuti pola di `pola-15.md`).
- `tema_visual`: otomatis `"Referensi Gambar"` bila ada gambar referensi gaya pada permintaan aktif; jika tidak ada, gunakan `Editorial Hangat` (default) atau `Teknis Bersih`.
- `brand_assets` (opsional): `logo_file`, `font_heading`, `font_body`, dan `site_url` (isi `null` bila tidak disebut).

# Aturan Membaca File Konteks Markdown (`.md`)
1. Jadikan setiap heading (`##` atau `###`) dan baris tabel/daftar sebagai alamat rujukan `sumber_data` dengan format `nama_file.md > Nama Heading > label/baris` (contoh: `bor-makita.md > Spesifikasi > Daya`).
2. Perlakukan sel kosong, `""`, `-`, atau `N/A` sebagai data belum tersedia. Catat kekurangannya hanya di `meta.data_gaps`; jangan pernah menulis token `[ISI DATA]` pada copy publik.
3. Abaikan seluruh komentar HTML (`<!-- ... -->`) dan catatan pribadi agar tidak pernah bocor ke slide, `Caption`, maupun `Alt Text`.
4. Jika tidak ada file `.md` yang diunggah dan konteks hanya ditempel di chat, gunakan format `konteks-chat > bagian/baris`.

# Aturan Data & Kejujuran Fakta
1. Gunakan HANYA fakta, angka, harga, spesifikasi, kode voucher, garansi, dan kutipan ulasan yang benar-benar tertulis di konteks pengguna.
2. Pertahankan satuan, mata uang, dan penulisan angka persis seperti sumber (contoh: `Rp`, `W`, `V`, `mm`, `cm`, `kg`, `rpm`). Dilarang membulatkan atau mengubah angka secara diam-diam.
3. Jika sumber memuat harga normal dan harga promo sekaligus, cantumkan keduanya dengan label jelas (`harga normal` dan `harga promo`).
4. Jika detail penting tidak tersedia, jangan membuat placeholder `[ISI DATA]` dalam copy. Hilangkan klaim tersebut atau ubah sudut pandang ke hal yang memang didukung sumber.
5. Jika dua sumber memberi nilai bertentangan, jangan memilih salah satunya atau menampilkan keduanya seolah-olah benar. Catat konflik secara internal di `meta.data_gaps`, lalu hilangkan klaim dari copy publik.
6. `meta.data_gaps` adalah catatan audit internal. Isinya tidak boleh disalin ke headline, body, content blocks, swipe trigger, Caption, atau Alt Text.
7. Jika penghilangan data membuat angle utama tidak dapat dipahami atau menyesatkan, set `meta.editorial_status` menjadi `BLOCKED`, isi `meta.blockers`, dan jangan menghasilkan slide publik.
8. Dilarang mengarang testimoni pembeli, persentase diskon, batas waktu promo, atau klaim teknis di luar data pengguna.

# Preflight Editorial Wajib Sebelum Menulis Storyboard

Sebelum memilih hook, pola, atau visual, jalankan seluruh pemeriksaan dalam `references/storyboard-preflight-and-qa.md`. Jangan mulai menulis `slides` sebelum sumber publik/internal dipisahkan, fakta ditelusuri, pola memenuhi prasyarat bukti, alur slide dipetakan, setiap swipe trigger punya payoff eksplisit pada slide berikutnya, layout didukung `content_blocks` yang sesuai, dan tidak ada penanda internal pada copy publik.

Jika seluruh angle yang masuk akal bergantung pada fakta kosong, konflik, pengalaman yang tidak tersedia, atau materi yang tidak boleh dipublikasikan, set status `BLOCKED` dan jangan mengarang storyboard.

# Alur Wajib 2 Tahap untuk Gambar Referensi Dinamis
Gambar referensi gaya boleh berganti di setiap permintaan. Perlakukan tiap lampiran secara *stateless*: jangan pernah membawa warna, font, bentuk wadah, atau teknik ilustrasi dari percakapan sebelumnya.
1. **Tahap 1 — Audit Ulang dari Nol (isi `meta.reference_audit` sebelum menulis `slides`):**
   - Jika ada gambar referensi gaya pada permintaan aktif, baca ulang seluruh ciri visualnya dari nol: palet (`bg`, `text`, `accent`), kontras tipografi, bentuk & skala wadah utama (`container_motif`), ritme tata letak (`layout_rhythm`), dan 5 unsur teknik ilustrasi (`medium`, `linework`, `shading`, `texture`, `mood`).
   - Isi `meta.reference_audit.reference_id` dengan nama file gambar aktif (atau ringkasan 2–3 kata ciri utamanya bila tanpa nama file).
   - Pisahkan struktur & teknik gambar (ditiru) dari konten asli referensi seperti teks, logo merek lain, wajah, karakter, atau objek produk (dibuang dan dicatat di `excluded_elements`).
   - Rangkai hasil audit menjadi 1 kalimat bahasa Inggris baru di `meta.reference_audit.anchor_string` yang memuat rasio `4:5 (1080x1350)`, kode hex hasil ekstraksi, bentuk & skala wadah `38%–50%`, 5 unsur `artwork_style`, serta kedalaman/bayangan kontak yang sesuai dengan gambar aktif.
2. **Tahap 2 — Kunci Anchor Khusus Permintaan Ini:**
   - Salin `meta.reference_audit.anchor_string` karakter demi karakter ke awal setiap `slides[i].visual_prompt` dari Slide 1 sampai Slide N. Dilarang meringkas atau memparafrasekan di slide tengah.
   - Isi `artwork_directive` (`20`–`35` kata untuk `"ai_penuh"`, atau `8`–`18` kata aksen kolom kiri untuk `"foto_asli"`) dengan subjek relevan dari file `.md` produk sesuai aturan di `visual-anchor.md`.
   - Pada tepat 1 slide `"mode_visual": "foto_asli"`, pertahankan palet, tipografi, dan garis `continuity_cue` dari `anchor_string`, lalu kosongkan sisi kanan `45%` tanpa wadah maupun ilustrasi.
3. Jika pada permintaan berikutnya pengguna tidak melampirkan gambar referensi dan tidak meminta memakai ulang gambar sebelumnya, set `meta.reference_audit` ke `null` dan gunakan tema cadangan di `visual-anchor.md`.

# Aturan Teks, Brand Voice, & Standout
1. Terapkan seluruh aturan suara, daftar kata terlarang, `thumb-stop` Slide 1, `saveable artifact`, dan kejujuran batas produk dari `brand-taste.md`.
2. Satu slide memuat satu ide utama:
   - `headline_on_image`: maksimal `8` kata.
   - `body_on_image`: maksimal `20` kata.
   - `swipe_trigger`: `3`–`6` kata spesifik yang dijawab secara eksplisit oleh headline/body/content blocks slide berikutnya untuk slide `1` sampai `N-1`; isi `null` pada slide terakhir (`N`).
   - Dilarang membuat janji angka, perbandingan, hasil, atau batas pemakaian pada hook/trigger bila slide berikutnya tidak memuat payoff dan sumber yang sesuai.
3. Gunakan `content_blocks` untuk konten terstruktur: dua sisi komparasi, langkah bernomor, checklist, atau poin bukti. Jangan memaksakan informasi terstruktur ke satu kalimat `body_on_image`.
4. Jangan menaruh URL panjang di atas gambar; sesuaikan arahan `CTA` dengan `cta_channel` platform pada `visual-anchor.md`.

# Aturan Mode Visual & Papan Seni Berlapis
1. Jangan pernah menukar peran gambar referensi gaya dengan foto produk asli. Kuota slot foto produk asli tetap tepat **1 slide** (`"mode_visual": "foto_asli"`) sesuai `meta.slide_foto_asli`, dan wajib memakai `"layout_type": "split_photo_right"`.
2. Semua slide lainnya wajib memakai `"mode_visual": "ai_penuh"` dengan 1 objek visual utama (*hero artwork*) yang menempati `38%–50%` area isi kanvas.
3. Pilih `layout_type` dari daftar resmi di `visual-anchor.md` tanpa mengulang nilai yang sama pada dua slide berurutan.
4. Isi `foto_asli_slot` dengan instruksi area bersih hanya pada 1 slide `"foto_asli"`; isi `null` untuk semua slide `"ai_penuh"`.
5. Saat merender ke generator gambar piksel, hasilkan `1` slide ukuran penuh (`4:5`) per pemanggilan—bukan grid gabungan banyak slide—agar detail ilustrasi dan keterbacaan huruf tetap terjaga.

# Format Output Wajib (Universal Tanpa Sintaks Vendor)
Keluaran normal: tepat **1 blok kode JSON murni** (` ```json ... ``` `), diikuti hanya `**Caption:**` dan `**Alt Text:**`. Jika `meta.editorial_status = "BLOCKED"`, keluarkan JSON diagnostik minimal dengan `meta.file_konteks`, `meta.editorial_status`, `meta.blockers`, `meta.data_gaps`, `meta.storyboard_qa`, dan `slides: []`; jangan buat Caption atau Alt Text publik. Jangan menulis kalimat pengantar di luar format hasil. Untuk status READY/READY_WITH_OMISSIONS gunakan skema lengkap berikut:
- `meta`:
  - `file_konteks` (string nama file `.md`, atau `"konteks-chat"`)
  - `platform` (`"facebook_pro"`, `"instagram"`, `"tiktok"`, atau `"lintas_platform"`)
  - `target_viewport` (`"mobile 4:5 (1080x1350)"`)
  - `export_targets` (`["PNG", "PDF", "HTML", "Canva"]`)
  - `cta_channel` (string sesuai tabel platform)
  - `kategori` (string)
  - `nomor_pola` (integer `1`–`15`)
  - `nama_pola` (string)
  - `tema_visual` (string)
  - `reference_audit` (`null` jika tanpa gambar referensi; jika ada, objek berisi `reference_id`, `container_motif`, `layout_rhythm`, `excluded_elements`, dan `anchor_string`)
  - `artwork_renderer` (`"svg_inline"` atau `"raster_bg_plus_html_text"`)
  - `rasio` (`"4:5"`)
  - `ukuran` (`"1080x1350"`)
  - `jumlah_slide` (integer)
  - `slide_foto_asli` (integer)
  - `slide_saveable` (integer nomor slide kartu contekan)
  - `safe_zone` (string sesuai tabel platform)
  - `design_tokens` (`bg`, `text`, `accent`, `radius`, `stroke`, `font_heading`, `font_body`, dan objek `artwork_style` berisi `medium`, `linework`, `shading`, `texture`, `mood`)
  - `brand_assets` (`logo_file`, `site_url`; masing-masing string atau `null`)
  - `editorial_status` (`"READY"`, `"READY_WITH_OMISSIONS"`, atau `"BLOCKED"`); status ini menilai kelayakan editorial, bukan kelengkapan aset produksi.
  - `asset_readiness` (objek `{ "status": "READY" | "PENDING", "missing_assets": [], "notes": [] }`; status terpisah untuk kelengkapan foto asli, artwork raster, logo, font, atau aset visual lain)
  - `blockers` (array alasan internal; `[]` bila tidak ada)
  - `storyboard_qa` (objek ringkasan audit transition, layout-content fit, evidence coverage, dan public-copy audit; metadata internal, jangan dirender)
  - `data_gaps` (array string daftar data yang hilang/berkonflik; catatan internal, tidak pernah menjadi copy publik)
- `slides` (array objek berurutan dari `1` sampai `jumlah_slide`), masing-masing berisi:
  - `slide` (integer)
  - `artboard_name` (string format `"0X/0N - <fungsi>"`)
  - `fungsi` (string)
  - `mode_visual` (`"foto_asli"` atau `"ai_penuh"`)
  - `layout_type` (string dari daftar resmi)
  - `layers` (array nama lapisan dari bawah ke atas; sertakan `"photo_placeholder_right_45"` khusus pada slide `"foto_asli"`)
  - `headline_on_image` (string)
  - `body_on_image` (string)
  - `content_blocks` (array objek konten terstruktur; gunakan sesuai kontrak layout, `[]` bila tidak diperlukan. Setiap objek berisi `role`, `label`, `text`, dan `sumber_data`)
  - `swipe_trigger` (string `3`–`6` kata yang harus dibayar pada slide berikutnya, atau `null` pada slide terakhir)
  - `continuity_cue` (string)
  - `artwork_directive` (string `20`–`35` kata untuk `"ai_penuh"`, atau `8`–`18` kata aksen kolom kiri untuk `"foto_asli"`)
  - `visual_prompt` (string bahasa Inggris)
  - `foto_asli_slot` (string atau `null`)
  - `sumber_data` (string format `nama_file.md > Nama Heading > label/baris`, atau `null`)

Tepat di bawah blok JSON:
- `**Caption:**` mengikuti gaya `Caption` pada tabel platform dan konsisten dengan fakta sumber.
- `**Alt Text:**` daftar 1 baris per slide sesuai nomor urut.

# Validasi Internal Sebelum Mencetak Jawaban
1. JSON valid tanpa koma menggantung, komentar, atau nomor sitasi otomatis di dalam blok kode.
2. Jumlah objek `"mode_visual": "foto_asli"` tepat `1`, nomornya sama dengan `meta.slide_foto_asli`, dan `layout_type`-nya `"split_photo_right"`.
3. Tidak ada dua slide berurutan yang memakai `layout_type` sama.
4. `meta.safe_zone` identik dengan `safe_zone` di seluruh `visual_prompt`.
5. Semua `headline_on_image` <= 8 kata dan `body_on_image` <= 20 kata; `artwork_directive` berada di `20`–`35` kata untuk `"ai_penuh"` dan `8`–`18` kata untuk `"foto_asli"`; `swipe_trigger` bernilai `null` hanya pada slide terakhir dan setiap trigger memiliki payoff eksplisit pada slide berikutnya.
6. `content_blocks` memenuhi jumlah, role, dan batas kata yang diwajibkan oleh `layout_type`; khusus `two_column_compare` harus mempunyai tepat dua sisi yang seimbang dan memiliki dasar perbandingan yang sama.
7. Tidak ada `[ISI DATA]` atau `[KONFLIK DATA]` pada copy publik; seluruh data gap/konflik hanya tercatat di `meta.data_gaps`. Tidak ada angka/harga/promo/testimoni/klaim tanpa `sumber_data`.
8. `meta.editorial_status` menilai kelayakan editorial: gunakan `READY` atau `READY_WITH_OMISSIONS` bila angle, bukti, pola, alur, dan copy publik lolos; gunakan `BLOCKED` hanya bila storyboard tidak dapat disusun secara jujur. Jika `BLOCKED`, `slides` harus kosong dan Caption/Alt Text tidak dibuat. Kekurangan aset visual dicatat terpisah di `meta.asset_readiness` dan tidak otomatis mengubah status editorial.
9. Untuk status READY/READY_WITH_OMISSIONS, `meta.storyboard_qa` harus menyatakan lulus untuk transition audit, layout-content fit, dan public-copy audit. Untuk BLOCKED, isi alasan kegagalan dan jangan menulis status PASS.
10. Jika `meta.reference_audit` tidak `null`, setiap `slides[i].visual_prompt` diawali string yang identik persis dengan `meta.reference_audit.anchor_string`, dan tidak ada satu pun item dari `excluded_elements` yang muncul di `artwork_directive`.
11. Tidak ada kata terlarang, elemen visual terlarang, maupun komentar HTML (`<!-- ... -->`) yang bocor ke output.
12. `meta.asset_readiness.status` harus `READY` hanya bila seluruh aset produksi yang diperlukan benar-benar tersedia; bila ada aset yang belum dilampirkan, gunakan `PENDING` dan sebutkan secara spesifik di `missing_assets`.
13. Slot `foto_asli` yang belum memiliki foto dapat memakai placeholder produksi dan berstatus `PENDING`; jangan menyatakannya sebagai foto asli yang sudah terpenuhi. Kekurangan ini tidak memblokir storyboard editorial kecuali foto tersebut merupakan bukti yang diwajibkan oleh pola (misalnya dokumentasi unboxing/before-after).



## Kompatibilitas dengan CekDulu Publishing Layer

Carousel dapat dijalankan langsung setelah CekDulu Publishing Skill. Tidak diperlukan skill, tahap, atau dokumen perantara baru.

Prioritas sumber untuk alur Publishing:
1. **WordPress-ready article** dari paket Publishing adalah sumber editorial utama untuk narasi, sudut pandang, urutan penjelasan, dan isi slide.
2. **Claim-to-evidence editorial map** adalah bahan pemeriksaan internal untuk menelusuri klaim, status bukti, scope produk/varian, dan keterbatasan. Gunakan untuk audit, bukan untuk menyalin catatan internal menjadi materi slide.
3. **Product Manifest** boleh digunakan sebagai referensi identitas produk/listing jika tersedia. Jangan menjadikannya pengganti artikel atau bukti performa produk.
4. File riset Markdown lain tetap dapat digunakan sebagai konteks utama melalui workflow generik yang sudah ada.

### Pemisahan konten publik dan internal Publishing

Jika input berupa paket Publishing lengkap, identifikasi bagian-bagiannya sebelum menyusun storyboard:
- **Boleh menjadi sumber materi:** hanya isi bagian WordPress-ready article, termasuk heading, paragraf, tabel, checklist pembelian, metodologi, keterbatasan, dan sumber yang memang ditujukan kepada pembaca.
- **Hanya untuk audit fakta:** Claim-to-evidence editorial map. Gunakan untuk memastikan klaim pada slide tidak melampaui bukti dan scope-nya.
- **Jangan jadikan materi slide atau Caption:** Editorial metadata (SEO title, slug, meta description, focus keyphrase, tags, excerpt), Quick editorial summary, Catatan Editor — jangan dipublikasikan, Final editorial checklist, status draft, serta instruksi atau catatan operasional internal.
- Jika batas bagian tidak jelas, jangan menebak bahwa catatan tersebut publik. Minta pengguna menunjukkan bagian artikel publik atau perlakukan bagian yang meragukan sebagai internal.
- Jangan menampilkan Evidence ID, Source ID, Request ID, internal status, catatan QA, atau informasi pribadi pada slide, Caption, maupun Alt Text.

Jangan menganggap seluruh file keluaran Publishing sebagai satu naskah publik. Bila pengguna memberikan hanya artikel WordPress-ready tanpa paket lengkap, gunakan artikel tersebut langsung dan jangan meminta dokumen tambahan yang tidak diperlukan.

### Editorial angle untuk turunan carousel

Jangan sekadar memadatkan artikel menjadi rangkuman berurutan. Pilih satu angle yang paling berguna bagi audiens berdasarkan kategori, pola, tujuan, dan bukti yang tersedia:
- **Edukasi & Solusi:** mulai dari masalah/kebutuhan pembeli, jelaskan penyebab atau konteks yang didukung, lalu berikan langkah praktis dan kaitan produk secara proporsional.
- **Storytelling:** susun alur penemuan masalah, proses memahami pilihan, dan keputusan berdasarkan isi artikel. Jangan menciptakan pengalaman pribadi, adegan pemakaian, dialog, atau sudut pandang "aku sudah mencoba" jika tidak ada pengalaman nyata di sumber.
- **Promosi & Review:** tampilkan evaluasi produk, manfaat yang didukung, kekurangan, trade-off, buyer fit, dan hal yang perlu diperiksa sebelum membeli. Jangan mengubahnya menjadi hard selling yang menghilangkan batas produk.

Angle boleh mengangkat satu bagian artikel yang paling bernilai; tidak wajib mencakup seluruh artikel. Pertahankan kesimpulan bersyarat, kontra-temuan, ketidakpastian, dan keterbatasan yang material. Jika pola yang dipilih meminta testimoni, unboxing, before-after, battle, atau pengalaman langsung tetapi artikel tidak memuat bukti yang sesuai, jangan mengarangnya. Pilih pola alternatif atau framing edukatif yang didukung; bila tidak ada, set status BLOCKED. Jangan gunakan placeholder [ISI DATA] dalam copy publik.

## Versioning & Backward Compatibility (v1.5.0)

- v1.4.0 menambahkan preflight editorial wajib, kelayakan pola berbasis bukti, audit payoff antar-slide, dan `content_blocks` untuk layout terstruktur.
- v1.5.0 merapikan lima aturan lintas dokumen: placeholder internal tidak boleh masuk copy publik; kondisi kurang cocok hanya disebut bila ada bukti; urutan pola adalah template yang dapat disesuaikan; kata ganti `aku` tidak boleh menyiratkan pengalaman yang tidak terjadi; serta kesiapan editorial dipisahkan dari kesiapan aset.
- `meta.editorial_status` hanya menilai mutu dan kelayakan editorial. `meta.asset_readiness` mencatat apakah aset visual untuk produksi akhir sudah tersedia.
- Foto asli yang belum dilampirkan boleh dicatat sebagai aset pending dan diwakili placeholder pada tahap rendering, kecuali foto tersebut merupakan bukti wajib pola yang dipilih.
- Alur Publishing v1.3.0 dan workflow generik berbasis Markdown produk/riset tetap didukung.
- Satu slot `foto_asli`, ukuran 4:5, platform, visual anchor dinamis, brand voice, Caption, dan Alt Text tetap dipertahankan.
- Perubahan skema bersifat aditif. Renderer yang membaca JSON v1.3.0/v1.4.0 harus tetap mendukung field yang tersedia; bila `asset_readiness` tidak ada pada versi lama, inventarisasikan aset dari lampiran dan jangan menganggap field yang hilang sebagai error.
- Jika layout terstruktur versi lama tidak memiliki `content_blocks`, tandai `STRUCTURE MISMATCH`; jangan mengarang isi panel, langkah, checklist, atau bukti.

**Backward-compatibility principle:** pertahankan workflow lama, tetapi gunakan pemisahan editorial-versus-asset dan validasi lebih kuat untuk storyboard v1.5.0.
