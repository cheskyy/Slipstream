# Slipstream 14 · Terminal Sagara

**39 detik · 25 fps · 975 frame**

BMW M2 F87 dan pembalap dengan setelan kulit biru petrol, panel grafit, garis reflektif dan helm beraksen toska.

## Buka proyek

Ekstrak seluruh paket. Buka **Slipstream-14.blend** untuk melihat urutan film, dua kartu judul, 14 potongan kamera dan 11 jalur audio. Biarkan kedua berkas adegan serta folder **Audio** di samping berkas utama.

Untuk menyunting gerak, buka **Garasi-14.blend** atau **Dermaga-14.blend**. Geser penunjuk waktu ke frame di bawah. Tekan Numpad 0 untuk kembali ke kamera aktif bila diperlukan. Pakai Solid untuk mengecek pose dan Rendered untuk menilai material dan transparansi. Pemutaran langsung di Sequencer bisa lambat karena memuat adegan 3D.

| Frame | Adegan | Yang terlihat |
|---|---|---|
| 1–69 | Garasi | Pembalap mendekat, meraih gagang dan membuka pintu kiri. |
| 70–124 | Garasi | Kepala menunduk, kaki melewati ambang dan pinggul turun ke kursi. |
| 125–179 | Garasi | Tangan menarik pintu. Kaca kembali rapat. |
| 180–229 | Garasi | Kaca samping turun. Bandingkan frame 181, 201 dan 221. |
| 230–309 | Garasi | Dari sisi penumpang terlihat setir, pakaian dan kaca yang naik lagi. |
| 310–406 | Garasi | Roda membelok dan mobil meninggalkan hanggar. |
| 457–588 | Dermaga | Mobil melintas. Kaca turun dan kembali naik. |
| 653–750 | Dermaga | Kamera udara mengikuti putaran sebelum beralih ke tangan di setir pada frame 714. |
| 751–815 | Dermaga | Mobil melambat, kaca turun dan kendaraan berhenti. |
| 816–975 | Dermaga | Pintu terbuka, pembalap keluar, menutup pintu dan berdiri di samping mobil. |

Kartu judul ada di frame 407–456 dan 589–652 pada berkas utama.

## Kontrol pintu dan kaca

1. Buka **Garasi-14.blend** pada frame **221**. Pilih objek **00  |  KONTROL • Pintu & Kaca** di Outliner jika belum aktif. Cari kata **KONTROL** agar cepat ditemukan.
2. Di **Object Properties → Custom Properties**, ubah **Manual** dari 0 ke 1. Ketiga penggeser akan mengambil alih gerakan otomatis.
3. Atur **Kaca kiri** untuk sisi pengemudi dan **Kaca kanan** untuk penumpang. Nilai 0 menutup kaca, 0,5 menurunkannya separuh dan 1 menurunkannya penuh. Kaca kecil belakang tetap di tempatnya.
4. Atur **Pintu** dari 0 sampai 1 untuk membuka pintu pengemudi hingga 67°. Gunakan frame 130 untuk melihat panel dalam dan gagang.
5. Untuk menyimpan gerak baru, arahkan kursor ke nilai yang diubah lalu tekan **I** pada tiap frame kunci. Kembalikan **Manual** ke 0 untuk memakai animasi bawaan. Kedua adegan punya kontrol masing-masing.

Penggeser menggerakkan bagian mobil. Gerak badan, tangan dan kaki mengikuti keyframe terpisah. Jika mengubah waktu buka pintu, sesuaikan pose pada rig di koleksi **14 / Pembalap**. Klik ikon mata untuk menampilkan rig. Ini animasi Blender, dengan lintasan mobil dan aksi pembalap yang sudah diatur di timeline.

## Kualitas gambar

- Master memakai H.264, AAC stereo dan kanvas 3840 × 2160. Gambar film berukuran 3840 × 1632 dengan bidang hitam di atas dan bawah. Tekan **Ctrl F12** pada berkas utama untuk merender animasi ke folder Render14.
- Adegan sumber memakai Cycles, hingga 192 sampel adaptif, denoising dan PNG 16-bit. Cadangkan hasil ekspor sebelum merender ulang. Untuk tes cepat, turunkan persentase resolusi pada salinan kerja.
- Notebook **Gambar-14-T4.ipynb** menyediakan render gambar pilihan di Colab. Notebook mengikuti alur GPU proyek asli. Pemeriksaan hash berlaku untuk berkas asli versi 14 sebelum disimpan ulang.
- Sumber dibuat di Blender 5.3.1. Edisi 14 disimpan dan diuji di Blender 5.1.0, yang memberikan peringatan kompatibilitas saat membaca edisi lama. Edisi 13 dipertahankan terpisah dalam repositori. Nama internal kedua scene masih memuat angka 13 untuk menjaga referensi di Sequencer.

## Kredit

- [Racer](https://sketchfab.com/3d-models/racer-719cc1246f5642fbbd8512108f114028) karya Luqman.artwork, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), dari racer.zip. Perubahan mencakup skala, rig, bobot kulit, bentuk genggaman, pola pakaian, material, helm dan animasi.
- [BMW M2](https://sketchfab.com/3d-models/bmw-m2-394feedd0a0742c595917c7b0f6edcad) karya Manuel Contento, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Edisi ini memisahkan pintu, spion dan kaca samping, menata ulang kabin serta menambahkan kontrol dan kamera. Kredit material bawaan ada dalam [catatan produksi versi 13](https://github.com/cheskyy/Slipstream/blob/2457e98/Film/Baca.md#bmw-m2).
- Jalur 01–10 berasal dari proyek Slipstream. Jalur 11 memadukan efek mekanis baru dengan potongan suara ruang dan mesin milik proyek. Rincian sumber tersedia di [catatan audio asli](https://github.com/cheskyy/Slipstream/blob/2457e98/Film/Audio/Catatan.md).
