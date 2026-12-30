# SLIPSTREAM · V31

[![Drift di depan truk](Galeri/2134.jpg)](Galeri/2134.jpg)

[Film 720p](https://github.com/cheskyy/Slipstream/releases/download/v31/SLIPSTREAM-31-720p.mp4) · [Galeri](Galeri.md) · [Kredit dan lisensi](Kredit.md)

## Adegan 3D

Pilih arsip yang ingin dirender. File ZIP ada di [GitHub Releases](https://github.com/cheskyy/Slipstream/releases/tag/v31-blender) dan harus diunduh terpisah dari repositori. [Checksum SHA-256](SHA256-Blender.txt)

| Sumber Blender | Frame sumber | Objek | Unduhan |
| --- | ---: | ---: | ---: |
| [Garasi-27](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Garasi-27.zip) | 1–406 | 737 | 150.2 MB |
| [Dermaga-27](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Dermaga-27.zip) | 457–750 | 513 | 146.9 MB |
| [Kabin-27](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Kabin-27.zip) | 751–1026 | 3298 | 324.6 MB |
| [Kota-28](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Kota-28.zip) | 751–1026 | 5534 | 375.1 MB |
| [Simpang-31](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Simpang-31.zip) | 1037–2383 | 8459 | 557.2 MB |
| [Akhir-29](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Akhir-29.zip) | 2384–2495 | 4960 | 338.3 MB |

1. Ekstrak seluruh ZIP. Pertahankan folder Audio di sebelah file Blender. Tekstur sudah dikemas dalam proyek.
2. Buka file .blend dengan Blender 5.3.1 dan pilih frame dari rentang di atas. Tekan Numpad 0 untuk melihat kamera aktif.
3. Pilih Cycles dan perangkat yang tersedia. Matikan Sequencer di bagian Post Processing untuk merender kamera 3D. Tentukan folder hasil yang bisa ditulis dan pilih PNG.
4. Tekan F12 untuk menguji satu gambar. Untuk animasi, atur rentang frame lalu tekan Ctrl+F12. Gunakan 25 fps dan area gambar 2560 × 1088. Untuk keluaran 2560 × 1440, tambahkan bilah hitam 176 piksel di atas dan bawah.

Kabin dan Kota berbagi nomor frame sumber. Gunakan linimasa di bawah untuk melihat pemilihan gambar, transisi, judul, warna akhir dan suara film. Nomor versi tiap file mengikuti revisi terakhir adegan tersebut. Rincian penggunaan aset tercantum di Kredit.md dalam tiap paket.

### Memilih frame untuk render 2K

Untuk tes singkat, buka **Simpang-31.blend**, pindah ke frame **2134** lalu tekan F12. Kamera aktif memperlihatkan BMW menghindari truk. Untuk mengecek kamera garasi, gunakan **Garasi-27.blend** frame **310**.

Tabel berikut memetakan nomor frame film ke sumber 3D. Semua rentang mencakup frame pertama dan terakhir. Cukup render sekali bila satu gambar dipakai di beberapa bagian film.

| Frame film | Sumber | Frame sumber atau perlakuan |
| --- | --- | --- |
| 1–406 | Garasi | 1–406, mulai redup di akhir adegan |
| 407–456 | Grafis | Judul proyek |
| 457–591 | Dermaga | 457–588, tahan frame 588 selama tiga frame tambahan sambil meredup |
| 592–652 | Grafis | Judul film |
| 653–760 | Dermaga | Perlambat 653–750 menjadi 108 frame dan naikkan zoom dari 100% ke 105% |
| 761–770 | Kabin | 751–760 |
| 771–782 | Simpang | 1107–1118 |
| 783–794 | Simpang | 1941–1952 |
| 795–797 | Kabin dan Simpang | Kabin 788, Simpang 1954, Kabin 788 |
| 798–949 | Kabin | 788–939 |
| 950–1036 | Kota | 940–1026 |
| 1037–2383 | Simpang | 1037–2383 |
| 2384–2495 | Akhir | 2384–2495 |
| 2496–2734 | Grafis | Judul akhir dan kredit |

Untuk menyusun ulang film, gunakan **Sunting-31.blend** sebagai acuan penyuntingan 720p. Ganti klip yang diperlukan dengan hasil render baru. Terapkan transisi dan koreksi warna saat menyunting. Pertahankan posisi awal trek audio di frame 1.

## Membuka linimasa

1. Unduh [arsip repositori](https://github.com/cheskyy/Slipstream/archive/refs/heads/main.zip) dan ekstrak. Versi 31 juga bisa dibuka dari hasil kloning Git.
2. Di folder Film/V31, buka **Sunting-31.blend** menggunakan Blender 5.3.1. Pertahankan folder Sunting dan Audio di sebelahnya.
3. Tekan spasi untuk memutar. Gunakan penanda kamera untuk melompat ke adegan. File ini memuat 43 klip hasil render dan satu trek stereo.

| Frame awal | Adegan |
| --- | --- |
| 1 | Hanggar |
| 359 | Pintu dan lintasan keluar |
| 653 | Drift di dermaga |
| 798 | Kabin |
| 1037 | Simpang dari udara |
| 1213 | Patroli |
| 2118 | Menghindari truk |
| 2269 | Benturan dan putaran |
| 2384 | Bulevar |
| 2497 | Judul dan kredit |

**2.734 frame · 25 fps · 1280 × 720 · stereo 44,1 kHz**

Untuk membuat ulang linimasa, simpan salinan proyek, pindahkan Sunting-31.blend dari folder ini lalu jalankan perintah berikut dari folder V31.

```sh
blender --background --factory-startup --python Sumber/sunting.py
```
