# Visual Anchor Dinamis, Bobot Hero Artwork, & Aturan Platform

Tidak ada gaya gambar referensi yang dikunci permanen di file ini. Saat pengguna melampirkan gambar referensi gaya baru, jalankan **Prosedur Ekstraksi Dinamis** dari nol. Tema cadangan di bagian bawah hanya dipakai ketika `meta.reference_audit` bernilai `null`.

## Prosedur Ekstraksi Dinamis (Saat Gambar Referensi Dilampirkan)
1. **Identitas Lampiran (`reference_id`):** Catat nama file gambar aktif; bila tanpa nama file, tulis label deskriptif singkat 2–3 kata sesuai ciri gambar aktif agar tidak tertukar dengan sesi sebelumnya.
2. **Token Visual (`meta.design_tokens`):**
   - `bg`: kode hex warna latar paling dominan pada gambar aktif.
   - `text`: kode hex warna teks utama dengan kontras terbaca terhadap `bg`.
   - `accent`: kode hex 1 warna sorotan utama dari gambar aktif.
   - `radius`: perkiraan sudut wadah/kartu pada gambar aktif (`"0px"`, `"4px"`, `"6px"`, `"10px"`, atau `"999px"`).
   - `stroke`: ketebalan garis pembatas pada gambar aktif (`"1px"`, `"1.5px"`, atau `"2px"`).
   - `font_heading` dan `font_body`: padanan huruf terdekat (serif, sans-serif, display, atau mono) sesuai karakter tipografi gambar aktif, kecuali pengguna menetapkan `brand_assets`.
3. **Teknik Ilustrasi 5 Unsur (`meta.design_tokens.artwork_style`):**
   - `medium`: media visual utama yang terlihat pada gambar aktif.
   - `linework`: sifat, bobot, dan variasi garis pada gambar aktif.
   - `shading`: teknik bayangan, gradasi permukaan, atau arsiran pada gambar aktif.
   - `texture`: tekstur kertas, cetak, atau latar pada gambar aktif.
   - `mood`: suhu warna dan suasana pencahayaan pada gambar aktif.
4. **Pemisahan Struktur vs Konten (`excluded_elements`):**
   - Tiru **peran bobot visual dan bentuk wadah** (`container_motif`, misalnya bingkai lingkaran, panel komik, kartu berlapis, atau potongan penuh) serta `layout_rhythm`.
   - Buang seluruh teks asli, logo merek lain, wajah, karakter, dan objek asli dari gambar referensi; cantumkan daftarnya di `meta.reference_audit.excluded_elements`.
5. **Pemilihan `meta.artwork_renderer`:**
   - `"svg_inline"` hanya jika `medium` dan `shading` murni bidang atau garis vektor datar tanpa tekstur lukis maupun arsiran kompleks.
   - `"raster_bg_plus_html_text"` untuk semua gaya ilustratif bertekstur (cat air, gouache, tinta berarsir, pensil warna, cetak butir, atau kolase berlapis) agar ilustrasi dirender penuh oleh generator gambar sementara huruf tetap tajam di lapisan HTML.
6. **Penyusunan `meta.reference_audit.anchor_string`:**
   - Gabungkan rasio `4:5 (1080x1350)`, kode hex (`bg`, `text`, `accent`), karakter tipografi, `container_motif` (`38%–50%` area isi), 5 unsur `artwork_style`, dan kedalaman bayangan kontak menjadi tepat 1 kalimat bahasa Inggris.
   - Salin `anchor_string` tersebut secara identik ke awal setiap `slides[i].visual_prompt`.

## Aturan Bobot Visual & Hero Artwork (Anti-Polos)
1. Setiap slide `"ai_penuh"` wajib memuat **1 objek visual utama (hero artwork)** yang menempati `38%–50%` area isi kanvas—bukan ikon kecil atau garis tipis sendirian.
2. Tulis `artwork_directive` (`20`–`35` kata) untuk setiap slide `"ai_penuh"` dengan 4 unsur wajib:
   - **Subjek & sudut pandang** (contoh: `close-up 3/4 view`, `cross-section`, atau `top-down flatlay`) yang diambil dari file konteks `.md`.
   - **Isi warna & material** yang selaras dengan palet `design_tokens` (bukan garis kosong tanpa isi).
   - **Wadah / bingkai** yang mengikuti `container_motif` dari referensi aktif (atau tema cadangan).
   - **Bayangan kontak** (`soft grounded contact shadow`) atau kedalaman lapisan sesuai karakter referensi agar ilustrasi menyatu dengan permukaan latar.
3. Pada tepat 1 slide `"mode_visual": "foto_asli"`, batasi `artwork_directive` (`8`–`18` kata) hanya sebagai aksen tipis di kolom kiri `50%`, dan sisakan sisi kanan `45%` bersih tanpa wadah maupun ilustrasi.

## Tema Cadangan (Hanya Dipakai Jika `meta.reference_audit` Bernilai `null`)
- **Tema 1 — Editorial Hangat (Default):**
  - `artwork_renderer`: `"raster_bg_plus_html_text"`
  - `design_tokens`: `bg: "#F7F4EE"`, `text: "#1E1E1E"`, `accent: "#C86D51"`, `radius: "6px"`, `stroke: "1.5px"`, `font_heading: "Plus Jakarta Sans"`, `font_body: "Inter"`, `artwork_style`: `{ "medium": "tactile editorial gouache and ink illustration", "linework": "crisp 1.5px charcoal outlines", "shading": "soft grounded daylight contact shadows", "texture": "fine matte uncoated paper grain", "mood": "warm neutral daylight editorial" }`.
- **Tema 2 — Teknis Bersih (Perkakas, Elektronik, & Komparasi):**
  - `artwork_renderer`: `"raster_bg_plus_html_text"`
  - `design_tokens`: `bg: "#F1F4F7"`, `text: "#182026"`, `accent: "#0E6B74"`, `radius: "4px"`, `stroke: "1.5px"`, `font_heading: "Space Grotesk"`, `font_body: "Inter"`, `artwork_style`: `{ "medium": "detailed cutaway technical illustration and clean ink shading", "linework": "uniform 1.5px dark graphite outlines with dimension ticks", "shading": "crisp two-tone studio shading with soft contact shadow", "texture": "clean matte technical sheet surface", "mood": "cool studio neutral catalog" }`.

## Daftar Resmi `layout_type` & `layers`
- `"hook_asymmetric"`: judul besar rata kiri dengan 1 wadah *hero artwork* besar di bawah.
- `"two_column_compare"`: dua wadah sejajar kiri-kanan untuk kontras penyebab, mitos vs fakta, atau produk A vs B.
- `"numbered_steps"`: daftar vertikal 2–3 langkah dengan lencana angka dan ilustrasi pendamping.
- `"split_photo_right"`: khusus slide `"foto_asli"` — teks di kolom kiri `50%`, kotak placeholder kosong tanpa teks/ornamen di sisi kanan `45%`.
- `"checklist_saveable"`: kartu daftar cek ringkas siap screenshot untuk `slide_saveable`.
- `"quote_proof"`: kartu kutipan atau rangkuman validasi spesifikasi/ulasan.
- `"closing_cta"`: kartu penutup rata kiri/tengah dengan arahan `cta_channel` dan ikon simpan tipis.

Susunan `layers` standar dari bawah ke atas:
- Slide `"ai_penuh"`: `["bg", "continuity_line", "header_progress", "artwork_layer", "headline", "body", "swipe_trigger"]` (hapus `"swipe_trigger"` pada slide terakhir).
- Slide `"foto_asli"`: `["bg", "continuity_line", "header_progress", "artwork_layer_left", "headline", "body", "photo_placeholder_right_45", "swipe_trigger"]` (hapus `"swipe_trigger"` bila jatuh di slide terakhir).

## Penyesuaian per Platform Tujuan

| Nilai `platform` | `safe_zone` | `cta_channel` | Gaya `Caption` |
| :--- | :--- | :--- | :--- |
| `facebook_pro` | `top 10%, bottom 12%, left/right 8%` | `kolom komentar atau tautan di profil` | Bercerita santai 2–3 kalimat, akhiri dengan pertanyaan ringan pemicu komentar |
| `instagram` | `top 12%, bottom 14%, left/right 8%` | `simpan unggahan dan cek tautan di bio` | Ringkas dan mudah dipindai (2–3 kalimat), sertakan 3–5 tagar relevan di akhir |
| `tiktok` | `top 12%, bottom 22%, left 8%, right 15%` | `simpan unggahan atau cek tautan di profil` | Singkat (1–2 kalimat) langsung ke inti masalah agar tidak menutupi area bawah slide |
| `lintas_platform` | `top 12%, bottom 22%, left 8%, right 15%` | `simpan unggahan dan cek tautan di profil` | Netral 2 kalimat tanpa menyebut fitur khusus satu aplikasi |

## Kalimat Wajib di Setiap `visual_prompt`
- Awali dengan salinan identik `meta.reference_audit.anchor_string` (atau kalimat Gaya Dasar dari tema cadangan bila `reference_audit` bernilai `null`).
- Tepat sesudahnya, sisipkan:
  `Respect safe zone (<isi sesuai kolom safe_zone platform>).`
- Di bagian paling akhir setiap `visual_prompt`, sisipkan:
  `Do not render any text other than headline_on_image, body_on_image, and swipe_trigger.`

## Jembatan Visual Antar Slide (`continuity_cue`)
- Slide 1: indikator `01/0N` di kiri atas; garis aksen tipis mulai dari tengah kanvas menuju tepi kanan tepat di atas posisi `swipe_trigger`.
- Slide tengah (`2` sampai `N-1`): indikator `0X/0N` di kiri atas; garis aksen tipis menyambung lurus dari tepi kiri ke tepi kanan pada ketinggian vertikal yang sama, dengan `swipe_trigger` di kanan bawah dalam batas `safe_zone`.
- Slide terakhir (`N`): indikator `0N/0N` di kiri atas; garis aksen tipis masuk dari tepi kiri dan berhenti pada satu titik bulat kecil di kanan.
