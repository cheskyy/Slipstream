# SLIPSTREAM 13 · Terminal Sagara

**BMW M2 F87 · 30 detik · 750 frame · 25 fps · cuaca kering**

Buka [Lihat.html](Lihat.html) untuk memilih empat gambar dan membandingkan tiga versi audio. Untuk membandingkan suara mesin di tikungan, tekan **Rem & gigi**, lalu beralih dari **Master** ke **Drift Plus**. Posisi pemutaran tetap sama. Klik foto untuk membuka PNG aslinya.

## Render gambar dengan GPU

[Notebook Gambar-T4](Gambar-T4.ipynb) menggunakan Blender 5.3.1, Cycles dan GPU yang tersedia di Colab. Pilih T4 dan unggah satu atau kedua berkas adegan melalui panel Files. Tunggu unggahan selesai, lalu jalankan dua sel secara berurutan. File audio tidak diperlukan. Unduh arsip PNG sebelum sesi berakhir.

Notebook mengambil 18 posisi kamera pada 1280 × 544, dengan batas 36 sampel, serta dua gambar detail pada 1920 × 816, dengan batas 128 sampel. Detail kemudi ada di frame 353 dan detail drift di frame 705. Folder [Pratinjau](Pratinjau/) berisi 13 gambar uji versi 13 dengan sampel rendah. Empat di antaranya tersedia di pemutar lokal. Folder [Galeri](Galeri/) berisi 13 render pengembangan versi 9 dan 10 pada 1920 × 816.

## Penyuntingan

[Slipstream-13.blend](Slipstream-13.blend) memuat sembilan potongan dari kamera 3D, dua kartu judul dan sepuluh jalur suara. Simpan [Garasi-13.blend](Garasi-13.blend), [Dermaga-13.blend](Dermaga-13.blend) dan folder [Audio](Audio/) bersama file utama. Buka adegan masing-masing untuk menyunting kamera, rig atau material. Untuk memeriksa bentuk dan gerak pada perangkat dengan daya terbatas, gunakan tampilan Solid. Timeline memuat adegan 3D langsung sehingga pemutaran di PC dapat melewatkan frame.

| Detik | Frame | Gambar dan suara |
|---|---|---|
| 0,00–2,76 | 1–69 | Garis cahaya dari pintu bergerak di sepanjang cat. Kait dan rantai mulai terdengar. |
| 2,76–4,96 | 70–124 | Pantulan kaca depan dengan lensa 82 mm. Udara dari dermaga masuk. |
| 4,96–7,16 | 125–179 | Atap BMW di atas lantai inspeksi. Sabuk ditarik. |
| 7,16–9,16 | 180–229 | Kamera mengikuti struktur katrol hanggar. Bunyi sabuk mengunci. |
| 9,16–12,36 | 230–309 | Sakelar, starter dan putaran stasioner mengisi jeda musik. |
| 12,36–14,32 | 310–358 | Kamera dekat lantai. Ban depan berbelok dan rem dilepas. |
| 14,32–16,24 | 359–406 | Kamera rendah dari belakang. Dua ketukan mengikuti gandar yang melintasi pelat pintu. |
| 16,24–18,24 | 407–456 | Judul Terminal Sagara. Bunyi perpindahan gigi pertama ke kedua menjauh. |
| 18,24–23,52 | 457–588 | BMW melintas dari kiri ke kanan di depan kamera. |
| 23,52–26,08 | 589–652 | Judul Slipstream. Rem, turun gigi dan gesekan ban masuk lebih dulu. |
| 26,08–30,00 | 653–750 | Kamera dari atas. Asap mengikuti roda belakang selama drift sekitar 201°. |

*The Escape* menjadi acuan untuk sudut pandang, perubahan cahaya, ritme pengambilan dan jarak suara. Pengambilan luar mulai sekitar 0,12 detik lebih awal dan drift sekitar 0,20 detik lebih awal dari acuan agar busurnya selesai pada detik ke-30. Lokasi tetap Terminal Sagara dengan derek dan kontainer. BMW memakai sayap GT, splitter dan ambang samping buatan proyek. Semua gambar berasal dari adegan Blender. Suara dan musik dikerjakan dari pustaka proyek.

## Tata suara dan pemeriksaan

- [Master](Audio/Master.wav) sesuai dengan sepuluh jalur penyuntingan. Musik asli proyek berjudul *Garis Cahaya*. Mesin memakai rekaman BMW 335i N55 dan M2 Competition dengan knalpot Remus. [Kredit, lisensi dan penempatan efek](Audio/Catatan.md) memuat detail termasuk status lisensi rekaman sebelum publikasi.
- [Drift Plus](Audio/Drift-Plus.wav) mempertahankan 25 detik pertama. Di akhir, musik turun hingga 2,8 dB, mesin naik hingga 3 dB dan gesekan ban naik hingga 4,1 dB. [Tanpa musik](Audio/Tanpa-Musik.wav) memuat sembilan jalur efek dengan volume yang sama. Jika menggunakan satu WAV sebagai pengganti di timeline, matikan sepuluh jalur lama supaya suara tidak berlipat.
- Posisi poros dan sudut roda diperiksa terhadap lintasan, termasuk kemudi berlawanan saat drift. Kamera keluar diuji terhadap penghalang di 48 frame. Pemeriksaan raycast ke delapan titik mobil per frame tidak menemukan penghalang.
- Kedua adegan memuat 41 dan 39 tekstur terkemas. Timeline tersambung ke keduanya dan ke sepuluh WAV. Seluruh 750 frame memiliki satu potongan dasar atau judul. Warna timeline menggunakan AgX High Contrast dan mengikuti eksposur masing-masing kamera. Komposisi layar lebar diperiksa pada frame 353. Master 30 detik sesuai dengan hasil penjumlahan jalur Blender di kedua kanal.
- Tahap ini menguji gambar diam dan suara. Kelancaran seluruh gerak roda, efek asap dan sinkronisasi akhir masih perlu dinilai saat video pertama diputar.

## BMW M2

Aset dasar diambil dari [BMW M2](https://sketchfab.com/3d-models/bmw-m2-394feedd0a0742c595917c7b0f6edcad) karya [Manuel Contento](https://sketchfab.com/manuelcontento), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), melalui [salinan glTF proyek](https://github.com/GrantAlaverdyan/BMW_M2_3D/tree/f3c13834f3462f5aca4b370dfc2aa55d92529267/src/3d-model). Perubahan mencakup cat, kaca, lampu, tekstur roda, kaliper terpisah, geometri kabin, plafon, pelat fiksi, suspensi dan gerak ban.

### Bahan yang ditambahkan

| Bahan | Peta dan penerapan |
|---|---|
| [Old Tyre, Poly Haven](https://polyhaven.com/a/old_tyre) | Warna dasar, kekasaran dan normal OpenGL 2K. Koordinat UV baru mengikuti dinding dan bahu ban. Huruf SLIPSTREAM serta SAGARA RS mengikuti permukaan ban. |
| [Metal 011, ambientCG](https://ambientcg.com/view?id=Metal011) | Warna, kekasaran dan normal OpenGL 2K untuk pelek dan bidang rem. Lapisan grafit serta sisi logam yang dipoles menggunakan respons sorotan berbeda. |
| [Metal 051 A, ambientCG](https://ambientcg.com/view?id=Metal051A) | Peta kekasaran 2K untuk pola halus pada piringan rem dan variasi pantulan di lapisan pelindung cat. |

Peta tambahan memakai CC0 dari [Poly Haven](https://polyhaven.com/license) dan [ambientCG](https://docs.ambientcg.com/license/).

## Pencahayaan dan kaca

Langit memakai [Kloofendal 48d Partly Cloudy, Pure Sky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) dari Poly Haven, HDRI 2048 × 1024, [CC0](https://polyhaven.com/license). Rotasi dan distribusi langit disesuaikan dengan arah matahari di lokasi 3D. Garasi, derek, ambang, lantai dan kontainer berupa geometri.

Kaca memakai transmisi berwarna, pantulan Fresnel, tepi keramik dan jejak kering wiper. Cat memisahkan keping metalik, lapisan pelindung, debu tipis, dan bekas penggunaan dekat ambang bawah. Peta asli model BMW untuk cat dan kaca digunakan sebagai penanda variasi permukaan. Lampu depan dan belakang, logam mesin serta velg menggunakan 13 peta UV. Peta velg diperkecil hingga 2048 piksel.

## Material hanggar

Masing-masing berupa tiga berkas JPEG 2048 × 2048. Warna dasar memakai sRGB. Kekasaran dan normal OpenGL dibaca sebagai data linear. Sumber pemindaian berasal dari Poly Haven dengan [lisensi CC0](https://polyhaven.com/license).

| Bahan asal | Pemakaian | Bentang dasar |
|---|---|---|
| [Concrete Floor Worn 02](https://polyhaven.com/a/concrete_floor_worn_02) | Beton kering dan aus di bawah marka | 3,55 m |
| [Concrete Slab Wall 02](https://polyhaven.com/a/concrete_slab_wall_02) | Dinding beton dan pilar nomor 08 | 3,25 m |
| [Asphalt 02](https://polyhaven.com/a/asphalt_02) | Aspal kering di luar pintu | 3,46 m |
| [Painted Metal Shutter](https://polyhaven.com/a/painted_metal_shutter) | Pintu servis dan pintu gulung | 2,19 m |
| [Blue Metal Plate](https://polyhaven.com/a/blue_metal_plate) | Bekas aus, variasi kilap dan goresan pada baja, cat bengkel dan perlengkapan | 0,34–2,63 m |

Pewarnaan, kekasaran dan relief disesuaikan per bahan. Pada baja, relief memakai perubahan luma dan komponen Z peta normal agar arah tangennya tidak bertentangan antarsisi. Pada bidang lantai, peta normal bekerja langsung pada bidang XY. Pengambilan kedua dari tekstur warna dengan skala, arah, dan posisi berbeda mengurangi pengulangan pola. Lantai bebas lapisan air.

Alas inspeksi dibuat langsung di Blender dari ukuran ruang parkir. Ada 1.978 cekungan bertepi serong dan sambungan yang dibentuk oleh geometri. Profil permukaan alas setinggi 1,85 mm. Celah beton dan garis aus melengkapi area kerja. Efek jarak pada siluet pelabuhan dan sumber emisi lama dipertahankan.

## Alur kerja

Acuan pemeriksaan material dan kamera memakai [Photoreal Shots](https://github.com/ClaudeWorkflows/claude-photoreal-shots). Aset dan pergerakan diperiksa dengan Blender 5.3.1, Blender Colab dan FFmpeg. Pertahankan kredit sumber ketika membawa karya ke luar folder ini.
