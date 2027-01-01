# Workflow Produksi Artwork Raster Eksternal

## Tujuan

Panduan ini menjembatani output Carousel Skill dengan Claude Design ketika storyboard meminta ilustrasi bertekstur seperti cat air, gouache, tinta, pensil warna, grain cetak, atau kolase.

## Batas Kemampuan Claude Design

Claude Design menyusun desain pada canvas, tetapi bukan image-generation engine. Claude tidak menghasilkan foto atau ilustrasi raster seperti alat pembuat gambar. Visual yang dibuat langsung oleh Claude dapat berupa HTML/SVG, sehingga instruksi bergaya cat air yang hanya diberikan kepada Claude Design berisiko diterjemahkan menjadi bentuk vektor datar.

Rujukan kemampuan:
- Anthropic Help Center — Can Claude produce images?: https://support.claude.com/en/articles/9002504-can-claude-produce-images
- Anthropic — How the product designer who built Claude Design uses it: https://claude.com/resources/articles/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them

**Konsekuensi produksi:** jika `meta.artwork_renderer` bernilai `raster_bg_plus_html_text`, artwork raster harus dibuat terlebih dahulu menggunakan image generator eksternal. Claude Design bertugas menata artwork tersebut sebagai image layer dan menyusun tipografi sebagai native text layer. Jangan mengklaim gaya raster telah diterapkan bila aset raster belum tersedia.

## Kapan Panduan Ini Wajib Dipakai

- Wajib ketika `meta.artwork_renderer = "raster_bg_plus_html_text"`.
- Wajib ketika `artwork_style.medium`, `shading`, atau `texture` meminta media/tekstur yang tidak dapat direpresentasikan secara memadai dengan bentuk vektor datar.
- Tidak wajib ketika storyboard secara eksplisit memilih `svg_inline` dan referensi memang berupa diagram atau ilustrasi vektor datar.
- Jangan mengubah raster menjadi vektor hanya karena pembuatan SVG lebih mudah.

## Paket Aset yang Harus Disiapkan

Buat satu artwork raster terpisah untuk setiap slide `ai_penuh`:
- `slide-01-artwork.png`
- `slide-02-artwork.png`
- dan seterusnya, sesuai nomor slide.

Satu file artwork bukan satu slide final. Jangan memasukkan headline, body, swipe trigger, nomor slide, label, logo, watermark, atau tulisan lain ke dalam artwork. Seluruh tulisan tetap dibuat sebagai native text layer di Claude Design.

### Spesifikasi artwork

1. Ikuti `meta.reference_audit.anchor_string`, `meta.design_tokens.artwork_style`, `slides[i].visual_prompt`, dan `slides[i].artwork_directive`.
2. Gunakan gambar referensi gaya yang sama pada setiap proses pembuatan artwork untuk menjaga konsistensi medium, tekstur, goresan, palet, dan mood. Referensi hanya untuk gaya/teknik, bukan untuk menyalin konten.
3. Buat objek visual utama yang sesuai dengan isi slide dan menempati sekitar 38%–50% area isi pada komposisi akhir.
4. Transparan PNG lebih disukai untuk artwork objek terisolasi jika generator mendukungnya dengan baik. Jika tidak, gunakan bidang latar yang cocok dengan `design_tokens.bg` dan tepi komposisi yang mudah ditempatkan.
5. Jangan membuat satu gambar berisi semua slide. Satu file untuk satu slide.
6. Jangan menghasilkan pseudo-text, label acak, angka dekoratif, diagram generik, atau elemen yang tidak ada di storyboard.
7. Jangan meniru logo, teks, karakter, wajah, objek, atau komposisi konten khas dari gambar referensi. Ambil bahasa visualnya saja.
8. Jangan membuat foto produk dokumenter. Slot `foto_asli` tetap hanya diisi foto asli dari pengguna.

## Prompt Template untuk Image Generator

Jalankan satu prompt untuk setiap slide. Lampirkan gambar referensi gaya yang sama pada setiap generasi.

```text
Create ONE standalone raster artwork asset for CekDulu carousel slide [SLIDE_NUMBER]. This is an artwork layer only, NOT a finished slide.

STYLE REFERENCE
Use the attached image strictly as a visual-style reference. Match its artistic medium, actual mark-making, line character, shading method, surface texture, palette, lighting, and mood. Do not copy its text, logo, people, characters, recognizable objects, or proprietary composition.

STYLE ANCHOR
[PASTE meta.reference_audit.anchor_string VERBATIM]

SLIDE ART DIRECTION
[PASTE this slide's artwork_directive]

VISUAL PROMPT
[PASTE this slide's visual_prompt]

REQUIREMENTS
- Render the requested medium as a genuine raster illustration, not a clean vector, flat icon, stock illustration, PowerPoint clip-art, or generic infographic.
- Preserve visible material qualities: brush edges, pigment variation, paper/canvas grain, layered washes, irregular hand-made marks, and nuanced shading when those are present in the reference.
- Match the reference's visual character; do not substitute a generic editorial illustration style.
- Use only the relevant subject and visual information supported by the slide brief.
- No text, letters, numbers, labels, captions, logo, watermark, pseudo-text, UI, or presentation frame.
- Do not draw a complete slide or add typography.
- Keep the subject composition clean and usable as a separate artwork layer.
- Use the storyboard palette and leave enough negative space for the planned text layout.
- Do not introduce product details or evidence that are not supplied in the brief.
```

For each next slide, change only the slide-specific direction and visual prompt. Keep the same style reference and style anchor. Inspect the first generated asset against the reference before generating the full set; correct the style prompt first if the first asset looks like flat vector art or generic clip-art.

## Integrasi ke Claude Design

1. Lampirkan JSON storyboard.
2. Lampirkan seluruh artwork raster sesuai nama slide.
3. Lampirkan kembali gambar referensi gaya sebagai acuan inspeksi visual.
4. Minta Claude menempatkan setiap artwork pada slide yang tepat sebagai image layer.
5. Jangan izinkan Claude menggambar ulang artwork raster dengan SVG/shape. Bentuk native boleh dipakai hanya untuk panel, garis kontinuitas, border, dan elemen layout yang memang ditentukan storyboard.
6. Pertahankan headline, body, swipe trigger, dan CTA sebagai native text layer.
7. Periksa crop, skala, posisi, dan integrasi tekstur dengan latar. Jangan mengubah medium artwork.

## Jika Aset Raster Belum Ada

Jika storyboard meminta `raster_bg_plus_html_text` tetapi file artwork belum tersedia:
- Claude boleh membangun kerangka artboard dan placeholder artwork untuk mempersiapkan layout.
- Tandai hasil sebagai `BLOCKED — RASTER ARTWORK ASSETS REQUIRED` atau `NOT FINAL`.
- Jangan mengganti artwork dengan garis vektor, ikon, bentuk geometris, atau ilustrasi flat sebagai seolah-olah hasil final.
- Jangan menyatakan style match, visual QA PASS, atau desain siap ekspor.
- Berikan daftar file artwork yang masih diperlukan per slide.

## Kriteria Kelulusan Style Fidelity

Untuk setiap slide `ai_penuh`, cocokkan hasil artwork dengan referensi pada:
- medium: jenis media terlihat benar-benar sama/serupa, bukan hanya disebut dalam prompt;
- linework: karakter goresan, ketebalan, ketidakteraturan, dan tepi;
- shading: cara pigmen, arsiran, dan bayangan terbentuk;
- texture: grain, serat, bercak, wash, atau permukaan;
- mood: temperatur warna dan pencahayaan;
- palette: relasi warna utama dan aksen;
- composition: bobot, bentuk wadah, skala, dan ritme layout.

Bila salah satu ciri dominan berubah menjadi gaya vektor datar atau template generik, revisi artwork eksternal; jangan menutupinya dengan dekorasi tambahan di Claude Design.
