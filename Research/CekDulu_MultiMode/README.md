---
title: CekDulu - Multi Mode
emoji: 🛍️
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 6.32.0
python_version: 3.12
app_file: app.py
pinned: false
---

# CekDulu - Product Discovery & Riset Produk

Versi multi-mode CekDulu. Folder ini berdiri sendiri dan tidak menggantikan
folder Research/CekDulu/.

## Mode form

- **Product Discovery** adalah mode default. Pengguna memasukkan nama produk
  atau kategori yang ingin dicari. Input tidak divalidasi sebagai URL dan tidak
  memicu konversi affiliate.
- **Riset Produk** meminta link produk Shopee. Fitur Tempel link dan prefetch
  affiliate aktif pada mode ini. Ketika brief dikirim, aplikasi menggunakan
  link affiliate seperti versi sebelumnya.

Kedua mode menggunakan input kebutuhan, preferensi, kekhawatiran, dan catatan
tambahan yang sama. Label, pilihan, placeholder, dan nilai default input yang
sudah ada dipertahankan.

Checkbox alternatif tetap dipertahankan:
- Pada Riset Produk, jawaban menjadi preferensi untuk mempertimbangkan produk
  alternatif yang lebih sesuai.
- Pada Product Discovery, jawaban menjadi preferensi apakah pencarian boleh
  diperluas ke opsi terkait yang mungkin lebih sesuai.

## Konfigurasi Hugging Face Spaces

Atur Variables berikut di Settings > Variables and secrets:

- WHATSAPP_NUMBER: nomor tujuan WhatsApp format internasional, angka saja.
  Contoh 6281234567890.
- AFFILIATE_ID: Affiliate ID Shopee berupa angka. Digunakan hanya pada mode
  Riset Produk.

WhatsApp dibuka dengan pesan yang sudah terisi. Pengguna tetap perlu memeriksa
pesan dan menekan tombol Kirim sendiri.

## File dalam folder ini

- app.py: aplikasi Gradio multi-mode.
- affiliate_converter.py: converter affiliate dari versi CekDulu yang sudah ada.
- requirements.txt: dependensi aplikasi.
- logo.svg: logo CekDulu.

## Menjalankan secara lokal

~~~bash
pip install -r requirements.txt
python app.py
~~~

Aplikasi memakai ZeroGPU pada Hugging Face Free Tier. Fungsi `_gpu_placeholder()` dengan `@spaces.GPU` disediakan agar ZeroGPU mendeteksi decorator saat startup. Fungsi ini tidak menjalankan komputasi GPU; fitur aplikasi tetap berjalan sebagai proses Gradio biasa.
