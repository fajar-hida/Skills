# Katalog 15 Pola Carousel & Penempatan 1 Foto Asli

> **Cara membaca alur:** Urutan inti dan nomor slide foto pada setiap pola adalah template/default untuk membantu memulai, bukan urutan wajib yang kaku. Storyboard wajib menyusun urutan aktual berdasarkan logika penjelasan, kebutuhan pembaca, dan urutan bukti yang tersedia. Fungsi inti pola dan prasyarat buktinya tetap harus dipenuhi. Posisi foto asli boleh dipindahkan ke slide yang paling relevan secara naratif; perbarui `meta.slide_foto_asli` sesuai posisi aktual. Aturan jumlah slide di bawah adalah kerangka minimum, bukan alasan untuk memasukkan tahap yang tidak didukung sumber.

Semua pola dirancang untuk rasio `4:5` (`1080x1350` px).
- Untuk Pola 1–11 dan 13–15:
  - Jika `jumlah_slide` adalah `4`, ikuti 4 tahap inti pola.
  - Jika `jumlah_slide` adalah `5`, tambahkan slide `CTA` (`layout_type`: `"closing_cta"`) di posisi terakhir sesuai `cta_channel` platform.
  - Jika `jumlah_slide` adalah `6` atau lebih, sisipkan slide `Validasi` (`layout_type`: `"checklist_saveable"` atau `"quote_proof"`) tepat sebelum slide `CTA`.
- Khusus Pola 12 (`Top 5 Rekomendasi`):
  - Disarankan minimal `6` slide. Jika pengguna meminta `4` slide, gabungkan menjadi `Hook Kategori & Batas Harga` -> `Item 1-3` -> `Item 4-5 & Unggulan` (`foto_asli`) -> `CTA Daftar Produk`. Jika diminta `5` slide, tambahkan `Validasi Kriteria` (`checklist_saveable`) sebelum `CTA`.

## Kategori 1: Edukasi & Solusi (Soft Selling)
Fokus membangun kepercayaan sebelum menawarkan produk. Default `slide_foto_asli`: slide rekomendasi produk (Slide 4 pada alur 4–6 slide).

1. **Before-After**
   - Alur inti: `Kondisi Sebelum` -> `Proses Usaha` -> `Hasil Akhir` -> `Spill Produk` (`foto_asli`)
   - Isi slot foto asli: foto nyata produk yang digunakan untuk mencapai hasil akhir.
2. **Tutorial How-To**
   - Alur inti: `Hook Judul Cara Praktis` -> `Langkah 1` -> `Langkah 2` -> `Hasil & Alat Utama` (`foto_asli`)
   - Isi slot foto asli: foto nyata alat atau produk utama yang dipakai dalam tutorial.
3. **Mitos vs Fakta**
   - Alur inti: `Anggapan Umum (Mitos)` -> `Fakta Sebenarnya` -> `Solusi Praktis` -> `Rekomendasi Produk` (`foto_asli`)
   - Isi slot foto asli: foto nyata produk pendukung solusi.
4. **Checklist Praktis**
   - Alur inti: `Hook Daftar Saveable` -> `Checklist Kategori A` -> `Checklist Kategori B` -> `Rekomendasi Produk` (`foto_asli`)
   - Isi slot foto asli: foto nyata produk prioritas dari daftar checklist.
5. **Solusi Masalah Spesifik**
   - Alur inti: `Hook (Pain Point)` -> `Penyebab Umum` -> `Cara Mengatasi` -> `Rekomendasi Produk` (`foto_asli`)
   - Isi slot foto asli: foto nyata produk yang membantu menyelesaikan masalah utama.

## Kategori 2: Storytelling (Personal Touch)
Fokus pada penyajian cerita yang runtut dan dekat dengan pembaca. Pola personal/first-person (6–9) tetap membutuhkan pengalaman atau kejadian nyata yang terdokumentasi; pola Q&A (10) membutuhkan pertanyaan/FAQ yang benar-benar dapat ditelusuri. Default `slide_foto_asli`: Slide 1 (`Hook`).

6. **Kenapa Aku Memilih Produk Ini**
   - Alur inti: `Hook & Keraguan Awal` (`foto_asli`) -> `Alasan Ragu` -> `Momen Turning Point` -> `Alasan Worth It`
   - Isi slot foto asli: foto nyata produk saat dipegang atau dilihat pertama kali.
7. **Fail to Success Story**
   - Alur inti: `Hook Cerita Gagal` (`foto_asli`) -> `Dampak Kegagalan` -> `Penemuan Solusi Baru` -> `Ajakan Hindari Kesalahan Sama`
   - Isi slot foto asli: foto nyata produk pengganti atau solusi yang berhasil.
8. **A Day in My Life (Versi Foto)**
   - Alur inti: `Hook Aktivitas Utama` (`foto_asli`) -> `Urutan Kegiatan Awal` -> `Urutan Kegiatan Inti` -> `Ringkasan Produk Dipakai`
   - Isi slot foto asli: foto nyata produk dalam konteks pemakaian harian.
9. **Behind The Scene (BTS)**
   - Alur inti: `Hook Di Balik Layar` (`foto_asli`) -> `Setup Alat` -> `Proses Kerja` -> `Rekomendasi Alat Utama`
   - Isi slot foto asli: foto nyata meja kerja atau perangkat utama yang dipakai.
10. **Menjawab Pertanyaan Netizen (Q&A)**
    - Alur inti: `Hook Pertanyaan Audiens` (`foto_asli`) -> `Jawaban Bagian 1` -> `Jawaban Bagian 2` -> `Solusi Produk Terkait`
    - Isi slot foto asli: tangkapan layar pertanyaan audiens atau foto nyata unit yang ditanyakan.

## Kategori 3: Promosi & Review (Hard Selling)
Fokus pada keputusan beli saat audiens sudah siap membandingkan. Default `slide_foto_asli`: slide inti produk.

11. **Battle Produk (Komparasi)**
    - Alur inti: `Hook Produk A vs B` (`foto_asli`) -> `Plus & Minus Produk A` -> `Plus & Minus Produk B` -> `Kesimpulan Kecocokan`
    - Isi slot foto asli: foto berdampingan Produk A dan Produk B (default Slide 1).
12. **Top 5 Rekomendasi**
    - Alur inti (6 slide): `Hook Kategori & Batas Harga` -> `Item 1-2` -> `Item 3-4` -> `Item Unggulan` (`foto_asli`) -> `Validasi Kriteria` -> `CTA Daftar Produk`
    - Isi slot foto asli: foto nyata 1 produk unggulan utama dari daftar (bila diminta 7–8 slide, pecah 1 produk per slide sambil tetap menjaga tepat 1 slide `"foto_asli"`).
13. **Unboxing Slide by Slide**
    - Alur inti: `Paket Datang` -> `Kemasan Dibuka` -> `Detail Tekstur & Bahan` (`foto_asli`) -> `Saat Dipakai`
    - Isi slot foto asli: foto jarak dekat tekstur, bodi, atau isi paket asli (default Slide 3).
14. **Testimoni Pelanggan (Social Proof)**
    - Alur inti: `Hook Kata Pengguna` -> `Tangkapan Layar Testimoni Utama` (`foto_asli`) -> `Rangkuman Poin Validasi` -> `Ajakan Membuktikan`
    - Isi slot foto asli: tangkapan layar ulasan asli dari data pengguna (default Slide 2).
15. **Flash Sale / Promo Alert**
    - Alur inti: `Hook Diskon & Produk` (`foto_asli`) -> `Detail Promo & Kode Voucher` -> `Batas Waktu Promo` -> `CTA Cek Tautan`
    - Isi slot foto asli: foto nyata produk yang sedang promo (default Slide 1).


---

# Kelayakan Pola Berbasis Bukti (Wajib untuk Carousel v1.5.0)

Pola tidak dipilih hanya karena menarik secara visual. Periksa prasyarat berikut sebelum menetapkan nomor_pola. Jika prasyarat tidak terpenuhi, pilih pola lain yang didukung sumber. Jangan mengarang adegan, pengalaman, testimoni, bukti, atau data pembanding.

| Pola | Bukti minimum agar boleh dipakai | Jika bukti tidak tersedia |
|---|---|---|
| 1. Before-After | Kondisi awal dan hasil akhir terdokumentasi pada konteks/objek yang sebanding. | Pilih tutorial, checklist, atau solusi masalah. |
| 2. Tutorial How-To | Langkah nyata, urutan benar, serta alat/bahan dan batas keselamatan bila relevan. | Jangan mengarang langkah; gunakan edukasi/checklist yang didukung. |
| 3. Mitos vs Fakta | Anggapan/mitos benar-benar disebut sumber atau terbukti sebagai klaim umum, serta fakta penyanggah bersumber. | Jangan menciptakan strawman; gunakan edukasi satu topik. |
| 4. Checklist Praktis | Minimal 3 kriteria/aksi pemeriksaan spesifik dan didukung sumber. | Jangan mengisi daftar dengan saran generik. |
| 5. Solusi Masalah Spesifik | Masalah jelas, penyebab/kondisi didukung, dan langkah/opsi penyelesaian beralasan. | Jangan mengarang penyebab atau menjanjikan hasil. |
| 6. Kenapa Aku Memilih Produk Ini | Pengalaman nyata penulis/pengguna yang eksplisit tersedia dan boleh dipublikasikan. | Dilarang memakai persona sintetis, ringkasan riset, atau dugaan sebagai pengalaman "aku". |
| 7. Fail to Success Story | Kegagalan dan perubahan hasil benar-benar terdokumentasi dengan konteks yang cukup. | Jangan membuat kisah komposit; pilih edukasi. |
| 8. A Day in My Life | Urutan aktivitas nyata dan aset foto asli yang sesuai. | Jangan menciptakan rutinitas atau foto penggunaan. |
| 9. Behind The Scene | Proses kerja nyata yang dilakukan dan terdokumentasi. | Jangan menggambarkan proses yang tidak pernah terjadi. |
| 10. Menjawab Pertanyaan Netizen | Pertanyaan asli yang dapat diidentifikasi atau FAQ publik yang memang tercantum di artikel. | Jangan menciptakan "pertanyaan netizen"; ubah menjadi FAQ tanpa atribusi palsu. |
| 11. Battle Produk | Dua produk teridentifikasi dengan data pada kriteria yang sama dan cukup sebanding. | Jangan membandingkan angka beda konteks/varian. |
| 12. Top 5 Rekomendasi | Kandidat teridentifikasi, kriteria seleksi transparan, dan data cukup mutakhir untuk atribut yang ditampilkan. | Jangan mengisi kuota dengan kandidat tanpa bukti. |
| 13. Unboxing Slide by Slide | Dokumentasi pembukaan paket/isi kemasan yang benar-benar terjadi dan foto asli relevan. | Jangan merekayasa pengalaman unboxing atau isi paket. |
| 14. Testimoni Pelanggan | Ulasan asli dapat ditelusuri, konteks produk/varian jelas, dan aman dipublikasikan. | Dilarang membuat kutipan, menyamarkan persona sintetis, atau menggabungkan ulasan menjadi testimoni fiktif. |
| 15. Flash Sale / Promo Alert | Harga/promo/kode dan masa berlaku terverifikasi pada waktu produksi. | Jangan membuat urgensi atau menyebut promo aktif dari data lama. |

## Aturan khusus synthetic scenario dan persona

- Persona sintetis, skenario hipotetis, simulasi buyer fit, dan simulasi APD bukan pelanggan, pembeli, responden, reviewer, testimoni, atau bukti willingness to buy.
- Jangan menggunakannya untuk pola 6–10 atau 14, kutipan, social proof, first-person story, ataupun klaim permintaan pasar.
- Persona/skenario sintetis tidak boleh tampil di slide, Caption, atau Alt Text.
- Temuan sintetis hanya boleh membantu merumuskan pertanyaan/hipotesis internal. Materi publik harus didukung fakta produk atau sumber publik yang dapat ditelusuri.

## Ketentuan pemilihan pola

1. Jika pengguna hanya memberikan kategori, pilih pola yang prasyarat buktinya paling lengkap.
2. Jika pola pilihan pengguna tidak memenuhi prasyarat, pilih alternatif yang valid dalam kategori yang sama bila tersedia dan catat perubahan di meta.storyboard_qa.pattern_selection.
3. Jika pengguna secara eksplisit melarang penggantian pola, atau tidak ada alternatif yang jujur, set status BLOCKED.
4. Pola perbandingan wajib memiliki basis kriteria yang sama; storytelling first-person wajib punya pengalaman nyata; promo wajib punya masa berlaku terverifikasi.
5. Kata `aku` sebagai gaya bahasa tidak otomatis berarti klaim pengalaman langsung. Namun, kalimat seperti `aku memilih`, `aku mencoba`, `aku memakai`, atau `pengalamanku` hanya boleh digunakan bila pengalaman nyata penulis/pengguna benar-benar terdokumentasi dan boleh dipublikasikan.
