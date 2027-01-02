# Production QA and Export — CekDulu Carousel Renderer

## Tujuan

Checklist ini dipakai setelah artboard disusun pada canvas. Tujuannya memastikan carousel dapat dibaca, konsisten, lengkap, dan tidak menyamarkan kekurangan aset atau data.

## QA Konten

- Jumlah artboard sama dengan jumlah slide di JSON.
- Urutan artboard benar.
- Headline, body, dan swipe trigger sama dengan storyboard, kecuali text layer/klausa yang wajib dihilangkan menurut aturan Data Gap agar penanda internal tidak tampil.
- Tidak ada angka, harga, klaim, diskon, rating, testimoni, atau kutipan baru.
- Literal `[ISI DATA]` dan `[KONFLIK DATA]` tidak boleh muncul pada artwork publik. Jangan mengarang penggantinya; hilangkan klausa/text layer yang terdampak bila aman, atau blokir slide bila maknanya bergantung pada data tersebut.
- CTA mengikuti storyboard dan platform.
- Caption dan Alt Text tetap menjadi materi publikasi pendamping, bukan teks otomatis di slide.

## QA Visual

### QA Style Fidelity — Wajib bila Ada Gambar Referensi

- Buka hasil render/canvas dan bandingkan dengan gambar referensi secara visual.
- Periksa medium, karakter linework, teknik shading, texture, mood, palette, container motif, skala artwork, dan layout rhythm pada setiap slide.
- Pastikan medium tidak berubah menjadi ilustrasi vektor datar, ikon, garis monoline, stock clip-art, atau template PowerPoint saat referensi meminta cat air/gouache/tekstur.
- Pastikan setiap slide memiliki artwork utama yang sesuai, bukan hanya token warna yang cocok.
- Pemeriksaan kode, ukuran artboard, posisi layer, atau perkiraan bounding box tidak menggantikan inspeksi visual terhadap hasil render.
- Bila tampilan hasil render tidak dapat diperiksa, tulis `VISUAL QA NOT VERIFIED`; jangan memberi PASS atau PASS WITH NOTES.


- Semua artboard menggunakan ukuran dan rasio yang sama.
- Safe zone benar untuk platform.
- Tidak ada teks terpotong, bertumpuk, atau terlalu kecil.
- Warna teks dan latar memiliki kontras yang cukup.
- Font heading dan body konsisten.
- Padding, radius, stroke, dan grid konsisten.
- Tidak ada layout_type sama pada dua slide berurutan.
- Hero artwork slide ai_penuh berada pada kisaran 38%–50% area isi.
- Ruang kosong dan komposisi tidak terlalu padat.
- Tidak ada elemen visual terlarang.
- Ilustrasi tidak mengandung teks yang salah atau pseudo-text.
- Jika `artwork_renderer = raster_bg_plus_html_text`, setiap slide ai_penuh memakai file artwork raster eksternal yang benar; tidak diganti SVG/shape datar.
- Foto asli tidak terdistorsi dan tidak tertukar dengan gambar generatif.

## QA Slide Foto Asli

- Hanya ada satu slide dengan mode_visual foto_asli.
- Slide tersebut sama dengan meta.slide_foto_asli.
- Layout-nya split_photo_right.
- Foto yang digunakan benar-benar file asli yang diberikan pengguna.
- Bila foto tidak ada, slot diberi placeholder yang jelas dan status “belum final”.
- Jangan membuat seolah-olah slot foto asli sudah terpenuhi dengan image generatif.

## QA Privasi dan Materi Internal

Pastikan elemen berikut tidak muncul pada artwork publik:

- Evidence ID
- Source ID
- Request ID
- internal status
- catatan QA
- catatan editor yang tidak ditujukan untuk publik
- data pribadi
- sumber internal atau metadata yang bukan bagian copy publik

Field sumber_data hanya membantu traceability saat QA dan tidak boleh muncul dalam artwork.

## Status QA Produksi dan Hubungannya dengan Editorial Status

Jangan mencampur `meta.editorial_status` dengan hasil QA visual. `editorial_status` menilai storyboard dan bukti; status di bawah menilai artboard, aset, inspeksi visual, dan ekspor. Storyboard editorial READY dapat memiliki produksi visual PENDING/BLOCKED karena aset belum tersedia.

Gunakan salah satu status berikut dalam laporan akhir:

- PASS: seluruh pemeriksaan penting terpenuhi.
- PASS WITH NOTES: desain dapat digunakan tetapi ada substitusi font, aset opsional yang tidak tersedia, atau catatan kecil.
- BLOCKED: terdapat konflik struktural atau masalah besar yang menghalangi produksi final.
- NOT FINAL — ORIGINAL PHOTO MISSING: artboard dapat dilihat, tetapi slot foto asli masih placeholder. Storyboard tetap dapat berstatus editorial READY; `asset_readiness` harus PENDING sampai foto asli tersedia.
- BLOCKED — RASTER ARTWORK ASSETS REQUIRED: produksi visual meminta artwork raster tetapi satu atau lebih aset raster belum tersedia. Ini status produksi, bukan `meta.editorial_status`.
- VISUAL QA NOT VERIFIED: hasil render tidak dapat diperiksa dan dibandingkan secara visual dengan referensi.

Jangan menyebut PASS bila slide foto asli masih placeholder, artwork raster wajib belum tersedia, pemeriksaan style fidelity belum dilakukan, atau terdapat masalah yang memengaruhi kebenaran/keterbacaan. Kekurangan tersebut menurunkan status QA produksi, bukan otomatis mengubah status editorial storyboard.

## Siapkan Ekspor

1. Pastikan semua artboard selesai dan diberi nama sesuai artboard_name.
2. Periksa kembali urutan dan status QA.
3. Gunakan Share lalu Export pada antarmuka Design.
4. Pilih PNG untuk materi gambar dan PDF untuk pemeriksaan/paket dokumen.
5. Periksa apakah ekspor menghasilkan semua artboard. Jika hanya satu artboard yang terpilih, ekspor artboard yang tersisa sesuai kontrol yang tersedia.
6. Periksa hasil ekspor pada ukuran aktual, terutama teks kecil, margin, crop, dan foto asli.
7. Jika ada gambar referensi, cocokkan sekali lagi artwork raster hasil ekspor dengan referensi. Pastikan tidak ada pergeseran medium/tekstur akibat proses ekspor.
8. Simpan Caption dan Alt Text sebagai metadata/copy pendamping, jangan menempelkannya ke gambar kecuali diminta.

Pilihan HTML atau ZIP dapat digunakan bila tersedia dan sesuai kebutuhan, tetapi jangan mengasumsikan bahwa semua target pada meta.export_targets tersedia pada setiap permukaan Claude Design.

## Laporan Akhir

Laporkan secara ringkas:

- jumlah artboard;
- ukuran dan rasio;
- nama font yang benar-benar digunakan;
- aset logo yang digunakan;
- status slot foto asli;
- status QA;
- masalah yang belum selesai;
- langkah ekspor yang masih harus dilakukan pengguna, bila ada.

Jangan mengklaim PNG/PDF sudah diekspor atau tersedia untuk diunduh sebelum file hasil ekspor benar-benar muncul.


## QA Editorial Metadata dan Structured Content (Carousel v1.5.0)

- Periksa meta.editorial_status. Status BLOCKED berarti jangan membangun artboard final karena masalah editorial.
- Periksa meta.asset_readiness secara terpisah. Status PENDING berarti satu atau lebih aset visual belum tersedia; kerangka/placeholder dapat dibuat, tetapi jangan nyatakan produksi final atau PASS.
- Periksa bahwa setiap swipe_trigger dijawab oleh headline/body/content_blocks pada slide berikutnya.
- Periksa bahwa two_column_compare menampilkan tepat dua content_blocks sesuai role dan seimbang.
- Periksa bahwa numbered_steps, checklist_saveable, dan quote_proof menampilkan jumlah content_blocks yang benar.
- Periksa semua blok ditampilkan lengkap dengan teks persis seperti JSON.
- Pastikan storyboard_qa, blockers, data_gaps, dan sumber_data tidak tampil sebagai copy publik.
- Jika struktur JSON tidak mendukung layout, tandai STRUCTURE MISMATCH; jangan mengisi ruang kosong dengan teks, ikon, atau fakta buatan.
