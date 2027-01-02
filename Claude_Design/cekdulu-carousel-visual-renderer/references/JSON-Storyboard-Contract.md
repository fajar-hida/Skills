# JSON Storyboard Contract — CekDulu Carousel Renderer

## Tujuan

Dokumen ini menjelaskan cara membaca output JSON dari Carousel Skill v1.5.0 (backward-compatible dengan v1.4.0 dan v1.3.0) untuk produksi visual. JSON adalah kontrak storyboard universal; bukan format file impor native Claude Design.

Jangan meminta pengguna membuat JSON baru bila output Carousel Skill yang lengkap sudah tersedia.

## Prinsip Prioritas

1. Isi JSON adalah sumber kebenaran untuk seluruh keputusan editorial dan urutan slide.
2. Instruksi revisi terbaru dari pengguna dapat mengubah desain atau konten hanya pada bagian yang secara eksplisit diminta.
3. Aset foto asli dan logo harus berasal dari file yang benar-benar diberikan pengguna.
4. Ketika data tidak tersedia, jangan melengkapi dari asumsi. Penanda internal `[ISI DATA]` dan `[KONFLIK DATA]` tidak boleh tampil pada artwork publik; ikuti aturan Data Gap pada dokumen ini.
5. Jangan menampilkan metadata internal ke dalam artwork.

## Struktur Tingkat Atas

JSON storyboard memiliki dua bagian utama; keberadaan kedua bagian ini tidak berarti seluruh aset visual sudah siap diproduksi:

- meta: spesifikasi dokumen, platform, target ukuran, aturan desain, status editorial, dan metadata QA.
- slides: array berurutan berisi spesifikasi visual dan editorial setiap artboard.

**Pengecualian status BLOCKED:** jika `meta.editorial_status = "BLOCKED"`, `slides` harus `[]`. Renderer cukup menyampaikan `meta.blockers` dan tidak membangun artboard. Jangan menuntut field yang hanya relevan untuk storyboard siap produksi.

Caption dan Alt Text berada di luar objek JSON pada output Carousel Skill. Simpan sebagai materi publikasi pendamping, bukan sebagai teks yang otomatis ditempel pada artboard.

## Field Meta

| Field | Cara menggunakan |
|---|---|
| file_konteks | Metadata asal konteks. Jangan tampilkan sebagai elemen slide. |
| platform | Menentukan aturan safe zone dan gaya CTA yang sudah dipilih. |
| target_viewport | Acuan perangkat/viewport. |
| export_targets | Daftar target ekspor yang diinginkan, bukan jaminan semua format tersedia pada UI saat ini. |
| cta_channel | Konteks kanal CTA. Jangan menambahkan CTA yang tidak ada di slide. |
| kategori | Konteks editorial; jangan menuliskannya di desain kecuali ada di copy slide. |
| nomor_pola | Metadata pola, bukan label yang harus ditampilkan. |
| nama_pola | Metadata pola, bukan label yang harus ditampilkan. |
| tema_visual | Nama tema visual yang harus konsisten. |
| reference_audit | Jika berisi objek, gunakan hasil audit visual dan anchor_string. Jika null, jangan memakai style reference dari sesi lain. |
| artwork_renderer | Petunjuk memilih artwork vektor atau raster terpisah dari teks. |
| rasio | Rasio artboard. Default Carousel adalah 4:5. |
| ukuran | Ukuran target artboard. Default Carousel adalah 1080x1350 px. |
| jumlah_slide | Jumlah artboard yang harus dibuat. |
| slide_foto_asli | Nomor tunggal slide dengan mode foto_asli. |
| slide_saveable | Penanda slide yang harus tetap berguna saat disimpan/screenshot. |
| safe_zone | Batas area aman platform. Terapkan konsisten. |
| design_tokens | Palet, tipografi, bentuk, garis, dan gaya artwork. |
| brand_assets | Nama aset yang dapat digunakan bila file aktual tersedia. |
| data_gaps | Catatan kekurangan atau konflik data. Metadata internal; jangan tampilkan pada artwork. |
| editorial_status | READY, READY_WITH_OMISSIONS, atau BLOCKED. Ini status editorial; jangan render storyboard BLOCKED. |
| asset_readiness | Status aset yang memang diperlukan (`READY` atau `PENDING`), beserta missing_assets dan notes. Jangan masukkan aset opsional yang tidak dipakai. Tidak mengubah editorial_status. |
| blockers | Alasan mengapa storyboard tidak siap; metadata internal. |
| storyboard_qa | Hasil audit editorial; jangan render sebagai teks desain. |

## Field Per Slide

| Field | Cara menggunakan |
|---|---|
| slide | Nomor urut artboard. |
| artboard_name | Nama artboard; pertahankan agar mudah dikelola. |
| fungsi | Peran naratif slide. Gunakan untuk memahami hierarki, bukan otomatis menambahkan teks. |
| mode_visual | ai_penuh atau foto_asli. Menentukan penggunaan visual. |
| layout_type | Nama layout wajib. Implementasikan sesuai definisi resmi. |
| layers | Urutan layer dari bawah ke atas. Ikuti selama canvas mendukung. |
| headline_on_image | Teks utama; salin persis sebagai layer teks. |
| body_on_image | Teks pendukung; salin persis sebagai layer teks. |
| content_blocks | Blok teks terstruktur sesuai layout. Setiap blok memiliki role, label, text, dan sumber_data. Render sebagai native editable text layers. |
| swipe_trigger | Teks pengarah geser; harus memiliki payoff pada slide berikutnya; null pada slide akhir. |
| continuity_cue | Petunjuk kesinambungan desain antar slide. |
| artwork_directive | Arahan khusus objek/ilustrasi utama. |
| visual_prompt | Arahan visual keseluruhan dan batasan teks. |
| foto_asli_slot | Instruksi khusus penempatan foto asli pada satu slide. |
| sumber_data | Jejak asal informasi untuk audit internal. Jangan tampilkan di artwork. |

## Validasi Struktural

Lakukan pemeriksaan berikut sebelum membangun canvas:

- meta harus tersedia.
- Jika editorial_status = BLOCKED, slides harus [] dan produksi dihentikan.
- Jika editorial_status = READY/READY_WITH_OMISSIONS, slides harus tersedia dan jumlah objek slides harus sama dengan meta.jumlah_slide.
- Pada JSON v1.5.0, periksa meta.asset_readiness secara terpisah. Jika field ini tidak ada pada JSON v1.3.0/v1.4.0, inventarisasikan aset dari lampiran; jangan anggap ketiadaan field sebagai kesalahan format.
- Nomor slide harus berurutan 1 sampai N.
- Tepat satu slide mempunyai mode_visual foto_asli.
- Nomor slide tersebut harus sama dengan meta.slide_foto_asli.
- Slide foto_asli harus memakai layout_type split_photo_right.
- Semua slide lain harus memakai mode_visual ai_penuh.
- Layout yang sama tidak boleh muncul pada dua slide berurutan.
- Swipe trigger pada slide terakhir harus null.
- Slide foto_asli harus mencantumkan kebutuhan area foto di foto_asli_slot/layers.
- Caption dan Alt Text tidak boleh dianggap bagian dari array slides.
- Untuk `raster_bg_plus_html_text`, pastikan satu raster artwork tersedia untuk setiap slide ai_penuh sebelum status produksi final. Kekurangan aset raster membuat kesiapan aset/produksi pending atau blocked, bukan mengubah status editorial storyboard.
- Periksa keselarasan setiap swipe trigger dengan payoff eksplisit pada slide berikutnya. Tandai mismatch untuk revisi storyboard; jangan mengarang isi.
- Jika editorial_status = BLOCKED, jangan bangun artboard final; tampilkan blockers.
- Untuk storyboard v1.4.0, validasi content_blocks sesuai layout. Jika field tersebut hilang pada layout yang memerlukannya, tandai STRUCTURE MISMATCH.
- Metadata storyboard_qa, blockers, data_gaps, dan sumber_data tidak boleh dirender sebagai teks publik.

## Peta Layout

### hook_asymmetric

Gunakan komposisi asimetris, headline kuat rata kiri, satu visual hero yang cukup dominan, dan ruang kosong yang disengaja.

### two_column_compare

Gunakan tepat dua content_blocks dengan role left_panel dan right_panel. Kedua kolom harus memiliki label dan teks sebanding pada kriteria yang sama. Jangan membuat kolom kosong, mengulang satu kalimat generik di satu panel, atau menambahkan skor pemenang yang tidak ada di JSON.

### numbered_steps

Gunakan 2–3 content_blocks ber-role step. Susun nomor dan arah baca menurut urutan array. Pertahankan label tindakan dan teks setiap blok; jangan menggabungkan beberapa langkah menjadi satu kalimat.

### split_photo_right

Hanya untuk slide foto_asli. Area teks menempati sekitar sisi kiri; sisi kanan disediakan untuk foto aktual. Bila foto tidak tersedia, gunakan placeholder yang jelas dan mudah diganti, catat slot tersebut sebagai aset pending, dan jangan membuat gambar generatif untuk menutup slot. Placeholder tidak boleh disamarkan sebagai foto asli.

### checklist_saveable

Gunakan 3–5 content_blocks ber-role check_item. Buat setiap item sebagai native text layer yang dapat dibaca mandiri ketika disimpan. Jangan menambah, mengurangi, atau meringkas item.

### quote_proof

Gunakan 1–3 content_blocks ber-role evidence_point. Gunakan hanya kutipan/ringkasan validasi yang terdapat dalam JSON dan memiliki sumber_data. Jangan mengarang tanda kutip, nama pengguna, avatar, tanggal, atau rating.

### closing_cta

Tampilkan CTA persis dari storyboard dengan penekanan visual secukupnya. Jangan menambahkan urgensi, diskon, atau tautan yang tidak tercantum.

## Aturan Copy

- Salin headline_on_image dan body_on_image secara persis.
- Salin swipe_trigger jika nilainya bukan null.
- Teks boleh dipecah menjadi beberapa baris tanpa mengubah kata, angka, tanda baca, atau urutannya.
- Jangan memasukkan fungsi, sumber data, nama pola, metadata platform, atau data gaps sebagai teks dekoratif.
- Jangan pernah merender literal `[ISI DATA]` atau `[KONFLIK DATA]` pada artwork publik. Jika penanda muncul pada headline/body/swipe trigger, hilangkan penanda beserta klausa yang tidak dapat dipastikan hanya bila sisa kalimat tetap utuh dan tidak menyesatkan. Jika tidak, hilangkan seluruh text layer yang terdampak. Bila makna inti slide bergantung pada data tersebut, tandai BLOCKED dan minta copy yang telah disetujui atau JSON yang direvisi. Jangan menciptakan kalimat pengganti yang berisi fakta baru.
- Jangan mengubah caption atau alt text menjadi teks di artwork.
- Jangan menambahkan logo, slogan, rating, harga, badge, watermark, atau label yang tidak ada dalam input/aset.

## Artwork Renderer

### svg_inline

Gunakan grafis vektor hanya untuk referensi yang memang bersifat vektor datar, diagram, panel, garis, atau bentuk. Hindari ikon generik sebagai pengganti hero artwork.

### raster_bg_plus_html_text

Artwork raster eksternal wajib tersedia satu per slide ai_penuh. Claude Design tidak memiliki model image generation, sehingga tidak dapat menghasilkan ilustrasi cat air/gouache/tekstur secara native. Impor artwork raster sebagai image layer; headline, body, swipe trigger, nomor progres, dan CTA tetap native text layers. Jangan mengganti aset raster dengan SVG/shape flat. Gunakan `references/Raster-Artwork-Workflow.md`.

### Data Gap pada Copy Publik

- `[ISI DATA]` dan `[KONFLIK DATA]` adalah penanda internal, bukan copy publik.
- Jangan menampilkan penanda tersebut di artwork.
- Hapus hanya klausa terdampak bila sisa kalimat tetap utuh, aman, dan tidak mengubah makna. Jika tidak, hilangkan text layer terkait.
- Jika klaim/inti slide tidak dapat dipahami tanpa data yang hilang/konflik, tandai BLOCKED. Jangan mengarang kalimat pengganti atau memilih salah satu data konflik tanpa bukti.

## Penanganan Konflik

Jika meta, layout, atau jumlah slide bertentangan dengan elemen slides:

1. Jangan memilih nilai sendiri bila dapat mengubah makna atau cerita.
2. Sebutkan field yang bertentangan.
3. Tanyakan keputusan pengguna hanya untuk konflik yang benar-benar menghalangi produksi.
4. Jika masalah tidak menghalangi produksi visual, bangun desain dengan data yang valid dan tandai keterbatasannya dalam laporan.


## Editorial Status dan Asset Readiness (Carousel v1.5.0)

Dua status ini menjawab pertanyaan yang berbeda:

- `meta.editorial_status`: apakah storyboard jujur, didukung bukti, dan memiliki struktur naratif yang valid.
- `meta.asset_readiness.status`: apakah seluruh file visual yang dibutuhkan untuk produksi akhir sudah tersedia.

Contoh: storyboard dapat berstatus editorial `READY` sementara `asset_readiness.status = PENDING` karena foto produk asli atau artwork raster belum dilampirkan. Renderer boleh membangun kerangka artboard dan placeholder yang jelas, tetapi tidak boleh menyebut hasilnya final atau PASS produksi.

Jika aset yang hilang justru merupakan bukti wajib pola (misalnya dokumentasi before-after/unboxing), masalahnya harus ditangani pada pattern eligibility sebelum status editorial READY diberikan.

## Content Blocks v1.4.0

Carousel Skill v1.4.0 menambahkan content_blocks agar layout terstruktur mempunyai konten yang dapat disusun, bukan hanya ilustrasi.

Setiap item memiliki role, label, text, dan sumber_data. Render label dan text sebagai native editable text layers; jangan memasukkan source path atau metadata ke gambar.

### Layout block count

- two_column_compare: tepat 2 blok, satu left_panel dan satu right_panel.
- numbered_steps: 2–3 blok step, nomor mengikuti urutan array.
- checklist_saveable: 3–5 blok check_item.
- quote_proof: 1–3 blok evidence_point.
- Layout lain biasanya memakai array kosong, kecuali storyboard secara eksplisit membutuhkan maksimal satu supporting point.

### Backward compatibility

- Storyboard v1.3.0 tidak memiliki editorial_status, storyboard_qa, atau content_blocks; tetap baca field yang tersedia.
- Untuk layout v1.3.0 yang memerlukan struktur dua kolom/langkah/checklist tetapi tidak menyediakan content_blocks, jangan mengarang konten. Laporkan mismatch dan minta storyboard v1.4.0 atau revisi layout/copy.
- Untuk storyboard v1.4.0 dengan editorial_status BLOCKED, jangan membangun artboard final.
