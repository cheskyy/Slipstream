# Panduan Blender

[Halaman utama](README.md) · [Pemutar](#jelajahi-film) · [Sunting video](#sunting-video) · [Unduh adegan](#unduh-adegan) · [Render satu gambar](#render-satu-gambar) · [Peta frame](#peta-frame)

[Tonton film di browser](https://slipstream-sagara.dikadana34.chatgpt.site/) atau simpan MP4 dalam [720p](https://github.com/cheskyy/Slipstream/releases/download/v32.1/SLIPSTREAM-32-720p-Rev1.mp4) atau [2K](https://github.com/cheskyy/Slipstream/releases/download/v32.1/SLIPSTREAM-32-2K-Rev1.mp4). Untuk mengubah model, kamera, dan animasi, gunakan **Blender 5.3.1**.

## Jelajahi film

1. Buka [pemutar SLIPSTREAM](https://slipstream-sagara.dikadana34.chatgpt.site/). Film diputar langsung dari GitHub. Jika perlu, tekan **Putar** atau **Aktifkan suara**.
2. Gunakan **720p** untuk menghemat data atau **2K** untuk melihat detail. Kamu bisa berganti resolusi di waktu yang sama.
3. Pilih adegan atau klik gambar di deretan cuplikan. Gunakan **←** dan **→** untuk berpindah satu frame. Ikon tautan menyalin alamat sesuai waktu film.
4. Lihat nama paket dan nomor **frame sumber** di bawah video. Klik nama paket untuk mengunduh ZIP yang bisa dibuka di Blender.

Contohnya, [buka drift di depan truk](https://slipstream-sagara.dikadana34.chatgpt.site/?t=85.32). Frame **2134** di film cocok dengan frame **2134** di paket **Simpang**.

## Sunting video

Gunakan master 2K untuk linimasa Blender. Unduh dua file ini, lalu simpan dalam satu folder. Pertahankan nama file agar Blender menemukan videonya.

- [Sunting-32.blend](https://github.com/cheskyy/Slipstream/releases/download/v32.1/Sunting-32.blend) menyimpan 52 potongan gambar dan satu trek suara stereo.
- [SLIPSTREAM-32-2K-Rev1.mp4](https://github.com/cheskyy/Slipstream/releases/download/v32.1/SLIPSTREAM-32-2K-Rev1.mp4) menyediakan gambar dan suara untuk seluruh potongan.

Buka `Sunting-32.blend` dan tekan **Space** untuk memutar. Bila tidak semua potongan terlihat, arahkan kursor ke linimasa dan tekan **Home**. Geser penunjuk waktu ke frame **2134** untuk melihat BMW menghindari truk.

Kamu bisa mengubah urutan gambar atau mengganti satu potongan dengan hasil render baru. Suara akhir berada di satu trek terpisah. Jika kamu memindahkan gambar, sesuaikan juga suaranya. Gunakan **File → Save As** untuk menyimpan versi sendiri.

## Unduh adegan

Untuk mengubah objek, material, atau kamera, klik nama adegan di tabel. Pilih satu ZIP saja untuk mulai. Tombol **Code → Download ZIP** di GitHub hanya memuat halaman web, panduan, galeri, kredit, dan linimasa. Film serta enam paket 3D tersedia lewat tautan unduhan terpisah.

| Unduh ZIP | Ukuran | Frame sumber yang dipakai | Coba di Blender |
| --- | ---: | --- | --- |
| [Garasi](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Garasi-27.zip) | 150,2 MB | 1–406 | **315** · BMW sebelum keluar |
| [Dermaga](https://github.com/cheskyy/Slipstream/releases/download/v32.1/SLIPSTREAM-32-Dermaga-Rev1.zip) | 146,9 MB | 457–588, 653–750 | **694** · Asap dan jejak ban |
| [Kabin](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Kabin-27.zip) | 324,6 MB | 751–760, 788–939 | **863** · Pengemudi di hanggar |
| [Kota](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Kota-28.zip) | 375,1 MB | 940–1026 | **983** · Lampu depan BMW |
| [Simpang](https://github.com/cheskyy/Slipstream/releases/download/v32.1/SLIPSTREAM-32-Simpang-Rev1.zip) | 555,8 MB | 1037–2383 | **2134** · Drift di depan truk |
| [Akhir](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Akhir-29.zip) | 338,3 MB | 2384–2495 | **2409** · Mobil di bulevar |

Paket **Dermaga** dan **Simpang** sudah memuat perbaikan Revisi 1. Garasi, Kabin, Kota, dan Akhir menggunakan file dari rilis sebelumnya yang masih dipakai di master ini. Angka pada nama file menandai revisi masing-masing adegan.

## Render satu gambar

1. Ekstrak [ZIP Garasi](https://github.com/cheskyy/Slipstream/releases/download/v31-blender/SLIPSTREAM-31-Garasi-27.zip). Biarkan folder `Audio` di sebelah `Garasi-27.blend`.
2. Buka `Garasi-27.blend`. Di linimasa Blender, ubah nomor frame menjadi **315** dan tekan **Enter**.
3. Tekan **Numpad 0** untuk melihat kamera. Tanpa numpad, pilih **View → Cameras → Active Camera** di tampilan 3D.
4. Untuk uji cepat, buka **Output Properties** dan turunkan persentase resolusi ke **25%**. Pilih **Render → Render Image** atau tekan **F12**. Kembalikan ke **100%** untuk ukuran penuh.
5. Di jendela hasil render, pilih **Image → Save As** lalu simpan sebagai PNG.

[![Contoh hasil pada frame 315](Galeri/0315.jpg)](Galeri/0315.jpg)

*Frame 315 di film setelah koreksi warna. Warna hasil render langsung dari kamera bisa sedikit berbeda.*

Untuk merender beberapa frame, atur **Start**, **End**, dan folder keluaran yang bisa ditulis. Gunakan format PNG lalu tekan **Ctrl + F12**. Coba rentang pendek seperti **310–315** sebelum merender satu adegan penuh.

## Peta frame

Nomor pada linimasa film dan di dalam adegan 3D kadang berbeda. Misalnya, gambar pengemudi pada frame **873** di film berasal dari frame **863** di file Kabin. Kolom paling kanan menunjukkan angka yang harus dimasukkan ke Blender.

| Frame film | Adegan | Frame sumber |
| --- | --- | --- |
| 1–406 | Garasi | 1–406 |
| 407–456 | Judul proyek | Gunakan potongan di linimasa |
| 457–591 | Dermaga | 457–588, lalu tahan 588 selama tiga frame lagi |
| 592–652 | Judul film | Gunakan potongan di linimasa |
| 653–760 | Putaran di dermaga | 653–750 diperlambat menjadi 108 frame |
| 761–770 | Kabin | 751–760 |
| 771–782 | Kilas kota di Simpang | 1107–1118 |
| 783–794 | Kilas patroli di Simpang | 1941–1952 |
| 795–797 | Kilas pengemudi | Kabin 788, Simpang 1954, Kabin 788 |
| 798–949 | Kabin | 788–939 |
| 950–1036 | Kota | 940–1026 |
| 1037–2383 | Simpang | 1037–2383 |
| 2384–2495 | Akhir | 2384–2495 |
| 2496–2734 | Judul penutup dan kredit | Gunakan potongan di linimasa |

<details>
<summary>Pengaturan render master dan gerak lambat</summary>

- Cycles dengan maksimal 128 sampel, pengambilan sampel adaptif (minimum 6, ambang 0,05), denoise, dan motion blur.
- Gambar kamera berukuran **2560 × 1088**. Saat menyunting, tambahkan bilah hitam setinggi 176 piksel di atas dan bawah untuk keluaran **2560 × 1440**. Pertahankan rasio gambar dan 25 fps.
- Pada putaran dermaga, untuk frame film `f` antara 653 dan 760, waktu sumbernya adalah `653 + (f − 653) × 97 / 107`. Render langsung pada waktu pecahan tersebut agar putaran tetap halus. Perbesaran bertahap dari 100% ke 105% dilakukan saat penyuntingan.
- Penyesuaian warna, pengurangan kedip di kabin dan jalan, transisi, judul, serta campuran suara akhir sudah menyatu di video master. Audio WAV di tiap ZIP membantu menyelaraskan animasi adegan.

</details>

## Jika ada kendala

| Gejala | Yang bisa dicoba |
| --- | --- |
| Video tidak terlihat atau suara hilang di linimasa | Pastikan MP4 selesai diunduh dan namanya tidak berakhiran `(1)`. Taruh di sebelah `Sunting-32.blend`, lalu buka ulang. |
| F12 menampilkan video saat kamu ingin melihat objek 3D | Buka file Blender dari ZIP adegan. Pada **Output Properties → Post Processing**, nonaktifkan **Sequencer** untuk memakai kamera 3D. |
| Kamera mengarah ke bagian lain | Cocokkan nomor frame sumber di tabel. Periksa juga apakah adegan dan kamera aktif sudah benar. |
| ZIP gagal diekstrak | Unduh ulang dan cocokkan ukuran file. [Daftar SHA-256](https://github.com/cheskyy/Slipstream/releases/download/v32.1/SHA256.txt) memuat nilai untuk master 2K dan paket Blender. Nilai untuk 720p ada di [catatan rilis](https://github.com/cheskyy/Slipstream/releases/tag/v32.1). |

[Galeri](Galeri/README.md) · [Kredit dan lisensi](Kredit/README.md) · [Rilis film](https://github.com/cheskyy/Slipstream/releases/tag/v32.1)
