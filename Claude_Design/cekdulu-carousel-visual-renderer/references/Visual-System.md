# CekDulu Visual System — Renderer Reference

## Tujuan

Panduan ini mengadaptasi prinsip visual Carousel Skill untuk tahap produksi canvas. JSON tetap menjadi sumber nilai desain aktual. Dokumen ini menjaga cara penerapan agar hasil tidak tampak seperti template AI generik.

## Prinsip Brand

CekDulu hadir sebagai teman yang teliti sebelum membeli: jelas, praktis, hangat, dan jujur tentang batas produk.

Renderer tidak boleh menulis ulang naskah. Prinsip brand ini diterapkan melalui hierarki, komposisi, keterbacaan, dan konsistensi visual.

## Design Taste

- Gunakan komposisi asimetris berbasis grid yang rapi.
- Pertahankan ruang kosong yang lega; sasaran umum 25%–30% dari area isi jika tidak bertentangan dengan layout dan teks storyboard.
- Utamakan alignment yang konsisten, umumnya rata kiri untuk judul dan body.
- Gunakan maksimal dua tingkat ukuran huruf utama dan satu warna aksen utama per slide, kecuali design_tokens secara eksplisit menuntut variasi lain.
- Buat hero artwork cukup besar untuk menjelaskan topik; jangan menggantinya dengan kumpulan ikon kecil.
- Jaga visual tetap kaya dan berisi, tetapi tidak ramai.
- Gunakan bayangan kontak lembut dan kedalaman yang sesuai dengan artwork_style; hindari dekorasi berlebihan.

## Elemen Visual yang Dilarang

Jangan gunakan:

- neon glow
- 3D glossy render
- floating sparkles
- lens flare
- futuristic hologram
- generic smiling stock person
- rainbow gradient
- heavy drop shadow

Jangan menambahkan karakter, orang, atau adegan pemakaian produk tanpa dasar aset dan konteks.

## Token dan Tipografi

Gunakan meta.design_tokens sebagai nilai aktual untuk setiap proyek. Jangan mengunci warna atau font jika storyboard sudah menyediakan nilai lain.

Token yang perlu dipertahankan:

- bg, text, accent
- radius dan stroke
- font_heading dan font_body
- artwork_style.medium
- artwork_style.linework
- artwork_style.shading
- artwork_style.texture
- artwork_style.mood

### Penggantian font

Jika font yang diminta tidak tersedia:

1. Pilih padanan terdekat secara visual dan fungsional.
2. Pertahankan kontras dan keterbacaan.
3. Catat font pengganti di laporan akhir.
4. Jangan menyatakan font asli dipakai jika sebenarnya tidak.

## Referensi Tema Cadangan dari Carousel

Tema cadangan berikut hanya menjadi fallback bila JSON tidak memberi token yang dapat digunakan dan pengguna tidak memberi arahan lain. Jika JSON sudah menyediakan design_tokens, JSON harus diutamakan.

### Editorial Hangat

- Latar: #F7F4EE
- Teks: #1E1E1E
- Aksen: #C86D51
- Radius: 6px
- Stroke: 1.5px
- Heading: Plus Jakarta Sans
- Body: Inter
- Artwork: tactile editorial gouache and ink illustration
- Linework: crisp charcoal outlines
- Shading: soft grounded daylight contact shadows
- Texture: fine matte uncoated paper grain
- Mood: warm neutral daylight editorial

### Teknis Bersih

- Latar: #F1F4F7
- Teks: #182026
- Aksen: #0E6B74
- Radius: 4px
- Stroke: 1.5px
- Heading: Space Grotesk
- Body: Inter
- Artwork: detailed cutaway technical illustration and clean ink shading
- Linework: uniform dark graphite outlines with dimension ticks
- Shading: crisp two-tone studio shading with soft contact shadow
- Texture: clean matte technical sheet surface
- Mood: cool studio neutral catalog

Jangan beralih ke tema fallback jika storyboard secara eksplisit telah memberikan tema dan token lain.

## Continuity Antar Slide

- Pertahankan indikator urutan slide di posisi yang konsisten.
- Gunakan continuity_line sebagai benang visual yang menghubungkan rangkaian.
- Slide pertama membuka alur dan tidak perlu meniru slide berikutnya secara identik.
- Slide tengah meneruskan garis atau motif dengan ritme yang konsisten.
- Slide terakhir menutup garis/motif dan memberi rasa selesai.
- Hindari mengulang layout_type yang sama pada dua slide berurutan.
- Variasi komposisi boleh terjadi selama token, safe zone, dan identitas desain tetap konsisten.

## Foto Asli

- Foto asli adalah aset dokumenter yang disediakan pengguna, bukan output gambar generatif.
- Jangan mengganti label, tulisan kemasan, desain fisik, detail produk, atau bukti visual.
- Gunakan crop yang menjaga identitas produk dan detail penting.
- Untuk slot split_photo_right, area foto berada di kanan dan copy berada di kiri sesuai layout.
- Bila tidak ada file foto, buat placeholder yang jelas. Jangan mengekspor placeholder seolah-olah itu hasil final siap publikasi tanpa memberi peringatan.

## Logo dan Identitas

Gunakan aset logo yang tersedia tanpa mengubah bentuk, proporsi, atau warna resminya. Jika logo tidak disediakan dan tidak diwajibkan, jangan membuat logo tiruan.

## Keterbacaan

- Headline harus menjadi titik masuk pertama.
- Body cukup kontras terhadap latar.
- Hindari teks terlalu dekat dengan ilustrasi atau tepi artboard.
- Jangan mengecilkan huruf berlebihan hanya untuk memaksakan konten.
- Pastikan kontras dan line-height tetap terbaca pada layar ponsel.
- Jangan menambahkan teks ke dalam ilustrasi raster atau gambar generatif.


## Fidelity Gambar Referensi — Aturan Wajib

Referensi bukan sekadar inspirasi warna. Jika `meta.reference_audit` terisi, karakter medium dan teknik artwork adalah bagian dari spesifikasi visual.

### Jangan mereduksi gaya

- Jangan mengubah cat air/gouache menjadi SVG, ikon monoline, bentuk geometris, flat vector, stock illustration, atau clip-art PowerPoint.
- Jangan menganggap palet dan font yang cocok sudah berarti gaya cocok.
- Jangan menyederhanakan tekstur, sapuan kuas, variasi pigmen, edge, arsiran, atau layering menjadi garis 1 px dan bidang warna datar.
- Jangan mengganti artwork utama dengan diagram atau kumpulan ikon kecuali storyboard dan referensi memang meminta diagram.

### Pemeriksaan aktual

Bandingkan hasil render dengan gambar referensi secara berdampingan. Periksa medium, linework, shading, texture, mood, palette, container motif, skala artwork, dan layout rhythm. Lakukan inspeksi pada hasil canvas yang benar-benar terlihat, bukan hanya pada struktur kode atau estimasi bounding box.

### Batas Claude Design

Claude Design tidak mempunyai image model. Untuk `raster_bg_plus_html_text`, gunakan artwork raster eksternal sebagai image layer. Ikuti `Raster-Artwork-Workflow.md`. Bila aset belum tersedia, gunakan placeholder dan status blocked; jangan membuat substitusi vector seolah-olah memenuhi style reference.
