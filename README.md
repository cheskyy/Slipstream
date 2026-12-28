# Slipstream

**Terminal Sagara · BMW M2 F87 · Blender 5.3.1**

Pintu hanggar terangkat. BMW keluar dari bayangan, melintas di depan kamera, lalu masuk ke lintasan drift di antara kontainer. Potongan pertama berdurasi 30 detik dengan 750 frame pada 25 fps. Proyek ini berisi adegan 3D yang bisa disunting, gambar uji, dan campuran suara stereo.

![BMW M2 di dalam hanggar, sesaat sebelum rem dilepas](Film/Pratinjau/353.png)

[Timeline Blender](Film/Slipstream-13.blend) · [Panduan adegan](Film/Baca.md) · [Tata suara dan kredit](Film/Audio/Catatan.md) · [Proyek BeachWise](BeachWise.md)

## Membuka proyek

Dua file adegan memakai [Git LFS](https://git-lfs.com/). Untuk salinan baru, jalankan perintah berikut dari folder tempat proyek akan disimpan.

```sh
git lfs install
git clone https://github.com/cheskyy/BeachWise.git Slipstream
cd Slipstream
git lfs pull
```

Kalau sudah punya salinan repo, simpan pekerjaan lokal lebih dulu. Di folder repo, jalankan `git lfs install`, `git pull --ff-only`, lalu `git lfs pull`. Pastikan kedua file adegan berukuran sekitar 140 MB.

Buka **`Film/Slipstream-13.blend`** untuk menyunting potongan kamera, dua kartu judul dan sepuluh jalur audio. Pertahankan susunan folder `Film` saat menyalin proyek agar tautan antarberkas tetap berfungsi.

| Berkas | Isi |
| --- | --- |
| [Garasi-13.blend](Film/Garasi-13.blend) | Frame 1–406. Pintu hanggar, starter, gerak kemudi dan lintasan keluar. |
| [Dermaga-13.blend](Film/Dermaga-13.blend) | Frame 457–750. Kamera samping, gerak roda, drift dan asap ban. |
| [Lihat.html](Film/Lihat.html) | Buka dari komputer setelah mengunduh proyek. Pilih empat gambar uji dan bandingkan tiga versi audio pada waktu yang sama. |
| [Gambar-T4.ipynb](Film/Gambar-T4.ipynb) | Render gambar uji di Colab dengan GPU T4. Unggah satu atau kedua file adegan dari folder `Film`. |

## Dari hanggar ke dermaga

| Keluar dari hanggar · 15,40 detik | Lintasan samping · 19,20 detik | Drift dari udara · 28,16 detik |
| --- | --- | --- |
| ![Ambang pintu](Film/Pratinjau/386.png) | ![Roda depan di dermaga](Film/Pratinjau/481.png) | ![Asap dan jejak ban dari atas](Film/Pratinjau/705.png) |

Gambar di halaman ini memakai sampel rendah untuk meninjau komposisi. [Buka notebook di Colab](https://colab.research.google.com/github/cheskyy/BeachWise/blob/main/Film/Gambar-T4.ipynb) untuk mengambil ulang gambar pada 1280 × 544 dan dua gambar detail pada 1920 × 816.

## Membandingkan suara

Mulai dari detik 24 untuk mendengarkan pengereman, perpindahan gigi dan awal selip.

- [Master](Film/Audio/Master.wav) memuat audio yang sama dengan campuran sepuluh jalur di timeline.
- [Drift Plus](Film/Audio/Drift-Plus.wav) menonjolkan mesin dan ban pada lima detik terakhir.
- [Tanpa musik](Film/Audio/Tanpa-Musik.wav) memperdengarkan ambience hanggar, mesin, suara ban dan pantulan di dermaga.

## Kredit

Model dasar [BMW M2](https://sketchfab.com/3d-models/bmw-m2-394feedd0a0742c595917c7b0f6edcad) karya Manuel Contento digunakan dengan [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tim menyesuaikan bodi, material, aero, kabin, suspensi dan rig roda. Lihat [sumber model dan tekstur](Film/Baca.md#bmw-m2) serta [kredit rekaman dan status lisensi](Film/Audio/Catatan.md) sebelum mendistribusikan ulang aset.

## BeachWise

[Dokumentasi proyek pantai](BeachWise.md) memuat panduan untuk membuka [BeachWise.blend](BeachWise.blend) dan [Animasi Pantai.blend](Animasi%20Pantai.blend). Berkas proyek pantai tetap berada di lokasi semula.