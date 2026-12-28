# CekDulu Carousel Visual Renderer

Custom Skill untuk menerjemahkan output JSON Carousel Skill v1.3.0 menjadi carousel visual editable di Claude Design.

## Isi Folder

- SKILL.md — instruksi utama untuk Claude.
- references/JSON-Storyboard-Contract.md — kontrak pembacaan dan validasi JSON Carousel.
- references/Visual-System.md — prinsip visual CekDulu dan penerapan design tokens.
- references/Production-QA-and-Export.md — checklist pemeriksaan dan persiapan ekspor.

## Posisi dalam Workflow CekDulu

Publishing Skill
→ Carousel Skill v1.3.0
→ JSON storyboard + Caption + Alt Text
→ CekDulu Carousel Visual Renderer
→ Editable Design artboards
→ PNG/PDF export
→ Distribusi media sosial

Skill ini adalah renderer terpisah. Tidak mengubah Carousel Skill, Publishing Skill, Canonical Data Contract, NotebookLM, atau alur riset.

## Input Saat Menjalankan

Wajib:
- Output JSON lengkap dari Carousel Skill.

Opsional:
- Foto asli untuk slot foto_asli.
- Logo CekDulu dan aset merek.
- Gambar referensi gaya.
- Caption dan Alt Text.

## Cara Menggunakan

1. Buat ZIP dari folder **cekdulu-carousel-visual-renderer**. Pastikan ZIP berisi folder tersebut sebagai root, bukan hanya file-file di dalamnya.
2. Unggah ZIP melalui pengaturan Skills di Claude dan aktifkan skill setelah proses unggah.
3. Buka percakapan Claude dan aktifkan Design melalui Output > Design atau pilih template Design pada Artifacts.
4. Lampirkan file JSON output Carousel Skill.
5. Lampirkan foto asli yang akan ditempatkan pada slide yang ditentukan oleh meta.slide_foto_asli.
6. Lampirkan logo atau aset tambahan jika tersedia.
7. Minta Claude membangun semua artboard langsung pada canvas menggunakan skill ini.
8. Periksa hasil visual dan status QA sebelum ekspor.

### Contoh instruksi chat

Gunakan CekDulu Carousel Visual Renderer untuk memproduksi carousel dari file JSON yang saya lampirkan. Bangun satu artboard 1080x1350 untuk setiap slide langsung pada Design canvas. Ikuti urutan, layout, design_tokens, layers, headline, body, artwork_directive, visual_prompt, dan safe_zone pada JSON. Gunakan foto asli yang saya lampirkan hanya pada slot foto_asli. Pertahankan seluruh copy dan fakta. Jangan membuat foto produk, testimoni, atau klaim baru. Setelah selesai, lakukan QA setiap artboard dan laporkan masalah yang masih ada.

## Catatan Kompatibilitas

- JSON dibaca sebagai spesifikasi storyboard; jangan menganggap ada fitur impor JSON khusus.
- Produksi visual dilakukan pada canvas Design, bukan hanya dengan mengembalikan prompt atau penjelasan di chat.
- Jika Design canvas belum aktif, pilih Output > Design atau template Design terlebih dahulu.
- Skill tidak mengunggah otomatis hasil ke WordPress atau media sosial.
- Ekspor akhir mengikuti pilihan yang benar-benar tersedia pada UI Claude saat digunakan.
