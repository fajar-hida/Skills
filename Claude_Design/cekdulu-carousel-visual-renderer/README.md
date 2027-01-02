# CekDulu Carousel Visual Renderer

Custom Skill untuk menerjemahkan output JSON Carousel Skill v1.5.0 (tetap membaca v1.4.0 dan v1.3.0) menjadi carousel visual editable di Claude Design.

## Isi Folder

- SKILL.md — instruksi utama untuk Claude.
- references/JSON-Storyboard-Contract.md — kontrak pembacaan dan validasi JSON Carousel.
- references/Visual-System.md — prinsip visual CekDulu dan penerapan design tokens.
- references/Raster-Artwork-Workflow.md — pembuatan artwork raster eksternal untuk gaya bertekstur.
- references/Production-QA-and-Export.md — checklist pemeriksaan dan persiapan ekspor.

## Posisi dalam Workflow CekDulu

Publishing Skill
→ Carousel Skill v1.5.0
→ JSON storyboard + Caption + Alt Text
→ Editorial readiness terpisah dari asset readiness
→ **External Raster Artwork Production** (wajib bila `artwork_renderer = raster_bg_plus_html_text`)
→ CekDulu Carousel Visual Renderer
→ Editable Design artboards
→ Visual QA terhadap gambar referensi
→ PNG/PDF export
→ Distribusi media sosial

Skill ini adalah renderer terpisah. Tidak mengubah Carousel Skill, Publishing Skill, Canonical Data Contract, NotebookLM, atau alur riset.

## Input Saat Menjalankan

Wajib:
- Output JSON lengkap dari Carousel Skill v1.5.0 atau versi kompatibel yang lebih lama.

Wajib bersyarat:
- Jika `artwork_renderer = raster_bg_plus_html_text`, satu file artwork raster eksternal untuk setiap slide `ai_penuh`.
- Gambar referensi gaya yang digunakan saat membuat artwork raster, agar hasil canvas dapat dibandingkan dengan sumber acuannya.

Opsional:
- Foto asli untuk slot foto_asli (boleh belum tersedia saat storyboard dibuat; renderer memakai placeholder dan melaporkan status produksi pending).
- Logo CekDulu dan aset merek.
- Gambar referensi gaya (wajib bila pengguna mengharapkan style match; selain itu opsional).
- Caption dan Alt Text.

## Cara Menggunakan

1. Buat ZIP dari folder **cekdulu-carousel-visual-renderer**. Pastikan ZIP berisi folder tersebut sebagai root, bukan hanya file-file di dalamnya.
2. Unggah ZIP melalui pengaturan Skills di Claude dan aktifkan skill setelah proses unggah.
3. Buka percakapan Claude dan aktifkan Design melalui Output > Design atau pilih template Design pada Artifacts.
4. Lampirkan file JSON output Carousel Skill.
5. Lampirkan foto asli untuk slide yang ditentukan oleh meta.slide_foto_asli bila tersedia. Jika belum tersedia, renderer akan membuat placeholder dan melaporkan status produksi belum final.
6. Jika `artwork_renderer = raster_bg_plus_html_text`, buat satu artwork raster per slide `ai_penuh` menggunakan image generator eksternal. Lampirkan gambar referensi gaya yang sama pada setiap generasi. Panduan dan prompt tersedia di `references/Raster-Artwork-Workflow.md`.
7. Lampirkan seluruh artwork raster tersebut, gambar referensi gaya, logo, dan aset tambahan ke Claude Design.
8. Minta Claude membangun semua artboard langsung pada canvas menggunakan skill ini. Claude Design menyusun aset yang diimpor; ia bukan image generator.
9. Bandingkan secara visual artwork di setiap artboard dengan gambar referensi. Pemeriksaan kode/posisi saja tidak cukup.
10. Periksa hasil visual dan status QA sebelum ekspor.

### Contoh instruksi chat

Gunakan CekDulu Carousel Visual Renderer untuk memproduksi carousel dari file JSON yang saya lampirkan. Bangun satu artboard 1080x1350 untuk setiap slide langsung pada Design canvas. Ikuti urutan, layout, design_tokens, layers, headline, body, artwork_directive, visual_prompt, dan safe_zone pada JSON. Gunakan foto asli yang saya lampirkan hanya pada slot foto_asli. Pertahankan seluruh copy dan fakta. Jangan membuat foto produk, testimoni, atau klaim baru. Setelah selesai, lakukan QA setiap artboard dan laporkan masalah yang masih ada.

## Batas Kemampuan Image Generation

Claude Design tidak memiliki model pembuat gambar dan tidak menghasilkan ilustrasi raster seperti image-generation tools. Jika storyboard meminta cat air, gouache, tekstur tinta, pensil warna, grain cetak, atau kolase, aset harus dibuat terlebih dahulu di image generator eksternal (misalnya alat image generation yang Anda gunakan), lalu diimpor ke Claude Design. Jangan menerima pengganti vektor datar bila referensi meminta medium bertekstur. Lihat `references/Raster-Artwork-Workflow.md`.

## Catatan Kompatibilitas

- JSON dibaca sebagai spesifikasi storyboard; jangan menganggap ada fitur impor JSON khusus.
- Claude Design menyusun layout dan layer, bukan menghasilkan artwork raster. File raster eksternal diperlukan untuk gaya ilustrasi bertekstur.
- Produksi visual dilakukan pada canvas Design, bukan hanya dengan mengembalikan prompt atau penjelasan di chat.
- Jika Design canvas belum aktif, pilih Output > Design atau template Design terlebih dahulu.
- Skill tidak mengunggah otomatis hasil ke WordPress atau media sosial.
- Ekspor akhir mengikuti pilihan yang benar-benar tersedia pada UI Claude saat digunakan.
