# Brand Voice, Design Taste, & Mekanisme Standout (Anti-AI Generik)

## 1. Brand Voice (Cara Bicara)
- **Sudut pandang:** Teman bengkel/rumah yang teliti membaca spesifikasi sebelum beli—jujur soal batas pemakaian, tidak melebih-lebihkan.
- **Ritme kalimat:** Padukan 1 kalimat pendek (4–7 kata) dengan 1 kalimat penjelas spesifik. Utamakan kata kerja konkret (`pasang`, `ukur`, `tahan`, `geser`, `cek`) daripada kata benda abstrak.
- **Sapaan dan persona narator:** Konsisten memakai `kamu` dan `aku` (atau `kita` untuk kebiasaan umum). Kata `aku` boleh menjadi suara editorial yang akrab, tetapi tidak boleh menyiratkan bahwa penulis telah membeli, mencoba, memakai, melihat langsung, atau mengalami sesuatu jika pengalaman tersebut tidak benar-benar terdokumentasi dan boleh dipublikasikan. Tanpa pengalaman nyata, gunakan sudut pandang penjelas seperti `dari spesifikasi yang tercantum` atau `yang perlu kamu cek`.

## 2. Daftar Kata & Pola Kalimat Terlarang
Dilarang memakai frasa berikut di `headline_on_image`, `body_on_image`, `swipe_trigger`, maupun `Caption`:
- `solusi terbaik`, `wajib punya`, `game changer`, `rahasia tersembunyi`, `revolusioner`, `di era modern`, `tingkatkan produktivitas`, `jangan lewatkan`, `kualitas premium tanpa kompromi`, `geser terus ya`.
- Pertanyaan pembuka klise yang terlalu dramatis (contoh: `Pernahkah kamu membayangkan hidup tanpa...?`).
- Tanda seru beruntun (`!!`) atau huruf kapital semua pada satu kalimat penuh.

## 3. Contoh Kontras Penulisan
- **Hindari (generik):** `Tingkatkan kualitas kerja rumahmu dengan solusi bor terbaik yang wajib punya!`
- **Pakai (sesuai voice):** `Buat pasang rak dinding sesekali, cek dulu ukuran chuck dan batas dayanya.`

## 4. Design Taste (Aturan Visual Anti-Generik & Anti-Polos)
- **Komposisi:** Asimetris berbasis grid ketat (rata kiri untuk judul dan isi), ruang kosong lega minimal `25%–30%` dari area dalam `safe_zone`, maksimal `2` tingkat ukuran huruf dan `1` warna aksen utama per slide.
- **Keseimbangan bobot visual:** Larangan efek norak di bawah ini tidak boleh memangkas ukuran atau kekayaan warna *hero artwork* (`38%–50%` area isi); gunakan isi warna material yang nyata dan bayangan kontak lembut agar ilustrasi tetap hidup.
- **Elemen visual terlarang di `visual_prompt` dan hasil ekstraksi referensi:** `neon glow`, `3D glossy render`, `floating sparkles`, `lens flare`, `futuristic hologram`, `generic smiling stock person`, `rainbow gradient`, `heavy drop shadow`.
- **Variasi ritme antar slide:** Dilarang mengulang `layout_type` yang sama pada dua slide berurutan.

## 5. Mekanisme Standout di Tengah Video Pendek
- **Thumb-stop Slide 1:** `headline_on_image` Slide 1 wajib menyebut masalah spesifik, selisih angka, atau batas pemakaian nyata yang didukung file `.md` (hindari judul datar seperti `Review Bor Makita`). Jangan pernah menampilkan penanda `[ISI DATA]` atau `[KONFLIK DATA]` pada copy publik. Jika hook yang kuat bergantung pada data kosong/konflik, pilih hook lain yang didukung atau set storyboard `BLOCKED`.
- **Open loop antar slide (`swipe_trigger`):** Isi 1 frasa spesifik `3`–`6` kata pada setiap slide `1` sampai `N-1` yang langsung merujuk ke isi slide berikutnya (contoh: `Cek penyebab utamanya ->`, `Batas dayanya di sebelah ->`). Isi `null` pada slide terakhir.
- **Satu slide kartu contekan (`slide_saveable`):** Tetapkan 1 slide `"ai_penuh"` di paruh kedua dengan `"layout_type": "checklist_saveable"` yang tetap berguna walau di-screenshot tanpa caption.
- **Kejujuran batas produk:** Sebut kondisi produk kurang cocok hanya jika ada bukti spesifik dalam sumber, misalnya batas spesifikasi, persyaratan penggunaan, atau keluhan pengguna yang dapat ditelusuri. Jangan memaksakan satu klaim `tidak cocok` pada setiap carousel dan jangan mengubah keterbatasan umum menjadi larangan penggunaan. Jika bukti kondisi tidak cocok tidak tersedia, gunakan trade-off, batas informasi, atau hal yang perlu diperiksa sebelum membeli—hanya bila benar-benar didukung sumber. Jangan menulis placeholder; catat kekosongan bukti hanya di `meta.data_gaps`. Jika angle yang diminta bergantung pada kondisi tidak cocok yang tidak terbukti, pilih angle lain atau set storyboard `BLOCKED`.
