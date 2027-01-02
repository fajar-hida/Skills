# Storyboard Preflight & Editorial QA — Carousel v1.5.0

## Tujuan

Gerbang wajib sebelum Carousel Skill menulis headline dan copy slide. Cegah hook tanpa payoff, komparasi tanpa dua sisi konten, langkah tanpa urutan, dan placeholder atau klaim yang tidak didukung sumber.

## 1. Pisahkan Sumber dan Status Informasi

1. Identifikasi bagian yang memang ditujukan kepada publik. Untuk paket Publishing, hanya WordPress-ready article menjadi sumber editorial; editorial metadata, quick summary, editor notes, QA checklist, dan catatan internal bukan copy publik.
2. Catat fakta, angka, batas pemakaian, klaim, ulasan, dan kesimpulan yang dapat digunakan beserta lokasi sumber.
3. Bedakan fakta terverifikasi, klaim produsen/penjual, pengalaman pengguna, interpretasi teknis, hipotesis, dan hal yang belum diketahui.
4. Jangan mengubah klaim produsen/penjual menjadi fakta independen.
5. Catat informasi kosong, bertentangan, tidak dapat diakses, atau tidak jelas scope produk/variannya hanya di meta.data_gaps.

### Aturan data gap

- Jangan pernah menulis literal [ISI DATA] atau [KONFLIK DATA] pada headline, body, content blocks, swipe trigger, Caption, atau Alt Text.
- Jangan memilih salah satu nilai konflik tanpa bukti baru.
- Jika klaim terdampak bukan inti angle, hilangkan klaim itu dan lanjutkan dengan bukti tersisa.
- Jika klaim inti tidak dapat dipakai, cari angle lain yang sepenuhnya didukung sumber.
- Jika tidak ada angle publik yang jujur dan berguna, set editorial_status BLOCKED, isi meta.blockers, kosongkan slides, dan jangan buat Caption/Alt Text publik.
- READY_WITH_OMISSIONS digunakan bila ada data yang dihilangkan, tetapi narasi yang tersisa tetap utuh dan akurat.

## 2. Pattern Eligibility Gate

Periksa prasyarat pada pola-15.md sebelum memilih pola. Jangan memilih pola hanya karena formatnya menarik. Komparasi butuh dua objek pada kriteria yang sama. Pola storytelling personal/first-person (terutama pola 6–9) butuh pengalaman atau kejadian nyata yang terdokumentasi; narasi editorial non-first-person boleh merangkai fakta dari artikel selama tidak menciptakan orang, adegan, dialog, atau pengalaman. Testimoni butuh ulasan asli yang dapat ditelusuri. Unboxing/BTS/before-after butuh bukti kejadian dan/atau foto asli yang sesuai. Flash sale butuh validasi harga dan periode promo pada waktu produksi.

Jika pola tidak eligible, pilih pola alternatif yang eligible dalam kategori sama dan catat di storyboard_qa.pattern_selection. Jika tidak ada alternatif valid atau pengguna melarang penggantian pola, set BLOCKED.

Urutan slide pada katalog pola adalah kerangka rekomendasi, bukan urutan wajib yang kaku. Setelah memilih pola, susun ulang posisi fungsi slide bila diperlukan agar penjelasan mengikuti urutan bukti dan kebutuhan pembaca. Pertahankan tujuan inti pola, prasyarat buktinya, jumlah slide yang diminta, dan satu slot foto asli. Posisi foto yang ditandai sebagai default juga merupakan saran awal; pindahkan ke slide yang paling relevan secara naratif dan perbarui `meta.slide_foto_asli`.

## 3. Tentukan Angle dan Peta Alur

Tentukan satu angle paling bernilai dari sumber dan satu pertanyaan/kebutuhan pembaca yang dijawab. Susun outline internal sebelum copy:

| Slide | Fungsi | Satu gagasan | Bukti | Payoff yang harus diterima |
|---|---|---|---|---|

Pastikan:
- Tiap slide punya fungsi berbeda; hindari mengulang ide.
- Slide 1 menyebut masalah, kondisi, atau trade-off spesifik yang didukung sumber.
- Slide 1 tidak menjanjikan perbandingan, hasil, angka, atau kesimpulan yang tidak dibahas slide berikutnya.
- Slide foto asli ditempatkan pada bagian cerita yang memang memerlukan identifikasi visual.
- Slide saveable memberi manfaat praktis mandiri di paruh kedua.
- Tampilkan kondisi produk kurang cocok hanya bila sumber menyediakan bukti spesifik. Jika bukti itu tidak ada, jangan membuatnya demi memenuhi checklist; gunakan trade-off, keterbatasan yang benar-benar diketahui, atau pertanyaan verifikasi yang didukung sumber. Kondisi `kurang cocok` tidak boleh disimpulkan hanya dari ketiadaan informasi.
- Jangan menyamakan keterbatasan data dengan bukti bahwa produk tidak cocok. Bila angle yang diminta secara eksplisit bergantung pada klaim ketidakcocokan yang tidak didukung, pilih angle lain atau set BLOCKED.

## 4. Swipe Trigger → Payoff Audit

Untuk setiap pasangan slide i → i+1:
1. Tulis apa yang dijanjikan headline, body, dan swipe trigger slide i.
2. Identifikasi kalimat atau content block pada slide i+1 yang menjawab janji tersebut.
3. Pastikan jawaban didukung sumber_data.
4. Jika trigger menyebut angka/perbandingan, slide berikutnya harus memuat semua angka/sisi yang diperlukan dengan satuan, varian, kondisi, dan basis pembanding sama.
5. Jika slide berikutnya hanya melanjutkan topik umum tanpa menjawab, tulis ulang trigger agar sesuai payoff nyata atau susun ulang urutan.
6. Jangan membuat open loop palsu atau cliffhanger yang tidak dibayar.

PASS hanya jika setiap trigger memiliki payoff eksplisit dan dapat ditelusuri. Trigger slide terakhir wajib null.

Contoh:
- Tidak valid: Slide 1 "Beda 60W vs 110W" → Slide 2 hanya menyebut "Pilih sesuai kebutuhan".
- Valid: Slide 1 "60W atau 110W?" → Slide 2 menampilkan dua blok berlabel 60W dan 110W, membandingkan kriteria sama dan mencantumkan sumber.

## 5. Layout ↔ Content Contract

Pilih struktur konten dahulu, lalu pilih layout yang dapat menampungnya.

Setiap slide wajib memiliki field content_blocks. Gunakan array kosong bila tidak dibutuhkan. Bentuk setiap item:

```json
{
  "role": "left_panel",
  "label": "60 W",
  "text": "Klaim daya yang tertulis pada varian A.",
  "sumber_data": "artikel.md > Spesifikasi > Varian A"
}
```

Field:
- role: fungsi blok berdasarkan layout.
- label: maksimal 4 kata.
- text: satu fakta/poin ringkas, maksimal 12 kata.
- sumber_data: lokasi bukti untuk teks faktual; boleh null hanya untuk instruksi navigasi/CTA non-faktual.

| layout_type | Kontrak content_blocks |
|---|---|
| hook_asymmetric | Biasanya []; maksimal 1 supporting point bila diperlukan. |
| two_column_compare | Tepat 2 blok: left_panel dan right_panel; bandingkan kriteria sama dengan tingkat detail seimbang. |
| numbered_steps | 2–3 blok ber-role step; urutannya adalah urutan langkah. |
| split_photo_right | Biasanya []; jangan menaruh fakta baru sebagai dekorasi di area foto. |
| checklist_saveable | 3–5 blok ber-role check_item; setiap item harus dapat diperiksa/dilakukan. |
| quote_proof | 1–3 blok ber-role evidence_point; wajib bersumber. Kutipan langsung hanya bila benar-benar tersedia. |
| closing_cta | Biasanya []; CTA harus berasal dari tujuan/kanal yang ditetapkan. |

Jangan membandingkan angka teknis di satu sisi dengan konteks penggunaan yang tidak sepadan di sisi lain. Jika konten tidak muat, pecah ke slide lain atau ganti layout; jangan mengecilkan teks atau menghilangkan konteks penting.

## 6. Public Copy & Evidence Audit

- Tidak ada penanda [ISI DATA]/[KONFLIK DATA], Evidence ID, Source ID, Request ID, internal status, metadata SEO, catatan editor, atau data persona sintetis pada copy publik.
- Semua angka, harga, spesifikasi, promosi, nama varian, testimoni, dan klaim yang tampil memiliki sumber_data.
- Setiap fakta tetap berada dalam scope produk/varian yang benar.
- Klaim produsen/penjual diberi atribusi wajar; jangan ditulis seolah hasil uji independen.
- Tidak ada testimoni sintetis, pengalaman first-person yang tidak terjadi, atau kutipan komposit.
- Kondisi produk kurang cocok disampaikan bersyarat dan faktual.
- Caption dan Alt Text tidak menambahkan klaim baru.

## 7. Pisahkan Editorial Readiness dan Asset Readiness

`editorial_status` menilai apakah cerita, bukti, pola, transisi, layout, dan copy publik dapat dipertanggungjawabkan. Status ini tidak mengukur apakah semua file visual sudah tersedia.

Tambahkan `meta.asset_readiness` dengan bentuk:

```json
{
  "status": "PENDING",
  "missing_assets": ["Foto asli untuk slide 4", "Artwork raster untuk slide 1, 2, 3, 5, 6"],
  "notes": ["Slot foto asli dapat memakai placeholder sampai aset diberikan."]
}
```

Gunakan `READY` hanya bila seluruh aset yang diperlukan untuk produksi akhir tersedia dan teridentifikasi. Gunakan `PENDING` bila satu atau lebih aset wajib belum dilampirkan. `missing_assets` hanya memuat aset yang benar-benar dibutuhkan oleh desain/permintaan aktif, misalnya foto untuk slot foto_asli, artwork raster wajib, atau logo/font yang secara eksplisit diminta; jangan memasukkan aset opsional yang tidak digunakan. Sebutkan aset yang hilang secara spesifik dan jangan menandai aset yang sebenarnya sudah tersedia sebagai missing.

Aturan penting:
- Foto untuk satu slot `foto_asli` yang belum dilampirkan biasanya hanya membuat `asset_readiness.status = PENDING`; storyboard tetap dapat berstatus `READY` atau `READY_WITH_OMISSIONS`.
- Artwork raster eksternal yang belum tersedia juga membuat kesiapan aset `PENDING`, bukan `editorial_status = BLOCKED`.
- Jika foto/dokumen merupakan bukti yang diwajibkan oleh pola (misalnya bukti before-after, unboxing, BTS, atau pengalaman nyata), ketiadaannya adalah masalah `pattern eligibility`, bukan sekadar kekurangan aset produksi.
- Jangan mengklaim visual final atau ekspor final telah selesai selama aset wajib masih pending.

## 8. Meta QA Output

Isi meta.storyboard_qa:

```json
{
  "pattern_selection": "Pola dan alasan evidence-fit; catat bila diubah.",
  "transition_audit": "PASS",
  "layout_content_fit": "PASS",
  "evidence_coverage": "PASS atau READY_WITH_OMISSIONS",
  "public_copy_audit": "PASS",
  "notes": []
}
```

Jangan tulis PASS bila pemeriksaan belum terpenuhi.

## 9. Gerbang Status Akhir

- READY: angle, bukti, pola, transition, layout, dan copy publik lolos tanpa penghilangan material.
- READY_WITH_OMISSIONS: sebagian data/klaim dihilangkan, tetapi storyboard yang tersisa tetap lengkap dan akurat.
- BLOCKED: tidak ada angle/struktur yang dapat diselesaikan dengan bukti tersedia tanpa mengarang atau menyesatkan.

Status editorial tersebut berdiri sendiri dari `asset_readiness`. Storyboard editorial yang READY dapat memiliki aset PENDING.

Jika BLOCKED, meta.blockers berisi alasan konkret, slides harus [], dan Caption/Alt Text publik tidak dibuat.
