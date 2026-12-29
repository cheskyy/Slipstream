# Slipstream

**Terminal Sagara　/　BMW M2 F87　/　Blender 5.3.1**

## Versi 15 · Garasi dan dermaga

[Unduh animasi 2K · 2560 × 1440 · 60 detik · MP4 stereo · 111 MB](https://media.githubusercontent.com/media/cheskyy/Slipstream/main/Film/Render15/Slipstream-15-60s-2K.mp4)

Peti kayu, kotak perkakas, drum oli, kerucut lalu lintas dan rambu melengkapi area servis dan jalur bongkar muat.

Jalankan `git lfs pull` setelah mengkloning repositori, lalu buka [Slipstream-15.blend](Film/Slipstream-15.blend). Pertahankan Garasi-15.blend, Dermaga-15.blend dan folder Audio di dalam Film. Timeline Blender berdurasi 39 detik. Tempo gambar dan audio disesuaikan saat ekspor untuk menghasilkan video satu menit.

## Versi 14 · Pembalap dan kabin

**39 detik · 975 frame · 25 fps · proyek UHD**

[Unduh animasi lengkap · MP4 HD 720p · 35 MB](https://github.com/cheskyy/Slipstream/raw/refs/heads/main/Film/Render14/Slipstream-14-HD.mp4)

Pembalap membuka pintu, masuk, menurunkan kaca dan mengemudi ke dermaga. Setelah putaran terakhir, ia berhenti dan keluar dari BMW. Warna helm dan setelan mengikuti cat biru petrol mobil.

[Petunjuk dan kontrol](Film/Panduan-14.md) · [Timeline film](Film/Slipstream-14.blend) · [Garasi](Film/Garasi-14.blend) · [Dermaga](Film/Dermaga-14.blend) · [Notebook gambar](Film/Gambar-14-T4.ipynb)

| Kabin · frame 264 | Dermaga · frame 974 |
| --- | --- |
| [![Sarung tangan dan setelan di kabin](Film/Pratinjau-14/264.png)](Film/Pratinjau-14/264.png) | [![Pembalap dan BMW di Terminal Sagara](Film/Pratinjau-14/974.png)](Film/Pratinjau-14/974.png) |

Ambil seluruh proyek dengan Git LFS. Buka berkas adegan untuk mengatur **KONTROL • Pintu & Kaca**. Buka timeline untuk merender film. Sumber versi 13 dan pratinjaunya tetap tersedia di bawah.

Model [Racer](https://sketchfab.com/3d-models/racer-719cc1246f5642fbbd8512108f114028) karya Luqman.artwork menggunakan [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Rig, warna, detail pakaian dan gerakan ditambahkan dalam versi 14.

## Versi 13 · Potongan awal

[![BMW M2 meluncur di depan kontainer dengan asap ban di belakang](Film/Galeri/P04-Kemudi.png)](Film/Galeri/P04-Kemudi.png)

*Uji kamera lintasan dari tahap pengembangan.*

Pintu hanggar terangkat. BMW keluar ke dermaga, melintas di depan kamera, lalu berputar di antara deretan kontainer. Potongan pertama berdurasi **30 detik** dengan 750 frame pada 25 fps.

[Galeri versi 13](#galeri-versi-13) · [Galeri HD](#galeri-hd) · [Membuka proyek](#membuka-proyek) · [Tata suara](#membandingkan-suara) · [Panduan adegan](Film/Baca.md)

## Galeri versi 13

Klik gambar untuk membuka PNG. Urutan ini menggabungkan uji awal dan revisi kamera versi 13. Waktu dihitung dari frame pertama.

### Hanggar 08

| Pantulan pintu · 1,36 dtk | Cahaya di kaca depan · 3,88 dtk |
| :--- | :--- |
| [![Pantulan pintu · 1,36 dtk](Film/Pratinjau/35.png)](Film/Pratinjau/35.png) | [![Cahaya di kaca depan · 3,88 dtk](Film/Pratinjau/98.png)](Film/Pratinjau/98.png) |

| Lantai inspeksi · 6,44 dtk | Starter · 11,28 dtk |
| :--- | :--- |
| [![Lantai inspeksi · 6,44 dtk](Film/Pratinjau/162.png)](Film/Pratinjau/162.png) | [![Starter · 11,28 dtk](Film/Pratinjau/283.png)](Film/Pratinjau/283.png) |

| Roda depan · 12,44 dtk | Kemudi berbelok · 14,08 dtk |
| :--- | :--- |
| [![Roda depan · 12,44 dtk](Film/Pratinjau/312.png)](Film/Pratinjau/312.png) | [![Kemudi berbelok · 14,08 dtk](Film/Pratinjau/353.png)](Film/Pratinjau/353.png) |

### Keluar dari garasi

[![BMW melewati ambang hanggar pada detik 15,40](Film/Pratinjau/386.png)](Film/Pratinjau/386.png)

*15,40 detik · Cahaya dermaga menyapu bodi saat roda depan melewati ambang.*

| Menuju dermaga · 16,08 dtk | Melewati pilar · 19,20 dtk |
| :--- | :--- |
| [![Menuju dermaga · 16,08 dtk](Film/Pratinjau/403.png)](Film/Pratinjau/403.png) | [![Melewati pilar · 19,20 dtk](Film/Pratinjau/481.png)](Film/Pratinjau/481.png) |

### Drift

| Lintasan samping · 20,28 dtk | Awal putaran · 26,32 dtk |
| :--- | :--- |
| [![Lintasan samping · 20,28 dtk](Film/Pratinjau/508.png)](Film/Pratinjau/508.png) | [![Awal putaran · 26,32 dtk](Film/Pratinjau/659.png)](Film/Pratinjau/659.png) |

| Perpindahan beban · 28,16 dtk | Jejak ban · 29,76 dtk |
| :--- | :--- |
| [![Perpindahan beban · 28,16 dtk](Film/Pratinjau/705.png)](Film/Pratinjau/705.png) | [![Jejak ban · 29,76 dtk](Film/Pratinjau/745.png)](Film/Pratinjau/745.png) |

## Galeri HD

Render pengembangan pada **1920 × 816**. Gambar sampul dan dua belas gambar berikut berasal dari uji garasi versi 9 dan dermaga versi 10. Bentuk sayap, posisi kamera dan jalur mobil berbeda dari versi 13.

<details open>
<summary><strong>Uji material dan pencahayaan hanggar</strong></summary>

| Cat metalik | Pantulan plafon |
| :--- | :--- |
| [![Cat metalik](Film/Galeri/G01-Pintu.png)](Film/Galeri/G01-Pintu.png) | [![Pantulan plafon](Film/Galeri/G02-Kaca.png)](Film/Galeri/G02-Kaca.png) |

| Atap dari atas | Fokus ke pilar 08 |
| :--- | :--- |
| [![Atap dari atas](Film/Galeri/G03-Atap.png)](Film/Galeri/G03-Atap.png) | [![Fokus ke pilar 08](Film/Galeri/G04-Pilar.png)](Film/Galeri/G04-Pilar.png) |

| Rangka lift | Sudut rendah |
| :--- | :--- |
| [![Rangka lift](Film/Galeri/G05-Starter.png)](Film/Galeri/G05-Starter.png) | [![Sudut rendah](Film/Galeri/G06-Roda.png)](Film/Galeri/G06-Roda.png) |

</details>

<details open>
<summary><strong>Uji kamera luar dan asap ban</strong></summary>

| Garis cahaya di pintu | Hanggar terbuka |
| :--- | :--- |
| [![Garis cahaya di pintu](Film/Galeri/G07-Ambang.png)](Film/Galeri/G07-Ambang.png) | [![Hanggar terbuka](Film/Galeri/G08-Dermaga.png)](Film/Galeri/G08-Dermaga.png) |

| Roda melewati gerbang | Akselerasi |
| :--- | :--- |
| [![Roda melewati gerbang](Film/Galeri/P01-Gerbang.png)](Film/Galeri/P01-Gerbang.png) | [![Akselerasi](Film/Galeri/P02-Akselerasi.png)](Film/Galeri/P02-Akselerasi.png) |

| Putaran dari atas | Asap dari roda belakang |
| :--- | :--- |
| [![Putaran dari atas](Film/Galeri/P03-Putaran.png)](Film/Galeri/P03-Putaran.png) | [![Asap dari roda belakang](Film/Galeri/P05-Asap.png)](Film/Galeri/P05-Asap.png) |

</details>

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

[Buka notebook di Colab](https://colab.research.google.com/github/cheskyy/BeachWise/blob/main/Film/Gambar-T4.ipynb) untuk mengambil ulang gambar pada 1280 × 544 dan dua gambar detail pada 1920 × 816.

## Membandingkan suara

Mulai dari detik 24 untuk mendengarkan pengereman, perpindahan gigi dan awal selip.

- [Master](Film/Audio/Master.wav) memuat audio yang sama dengan campuran sepuluh jalur di timeline.
- [Drift Plus](Film/Audio/Drift-Plus.wav) menonjolkan mesin dan ban pada lima detik terakhir.
- [Tanpa musik](Film/Audio/Tanpa-Musik.wav) memperdengarkan ambience hanggar, mesin, suara ban dan pantulan di dermaga.

## Kredit

Model dasar [BMW M2](https://sketchfab.com/3d-models/bmw-m2-394feedd0a0742c595917c7b0f6edcad) karya Manuel Contento digunakan dengan [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tim menyesuaikan bodi, material, aero, kabin, suspensi dan rig roda. Lihat [sumber model dan tekstur](Film/Baca.md#bmw-m2) serta [kredit rekaman dan status lisensi](Film/Audio/Catatan.md) sebelum mendistribusikan ulang aset.
