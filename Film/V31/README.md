# SLIPSTREAM · V31

[![Drift di depan truk](Galeri/2134.jpg)](Galeri/2134.jpg)

[Film 720p](https://github.com/cheskyy/Slipstream/releases/download/v31/SLIPSTREAM-31-720p.mp4) · [Galeri](Galeri.md) · [Kredit dan lisensi](Kredit.md)

## Membuka linimasa

1. Unduh [arsip repositori](https://github.com/cheskyy/Slipstream/archive/refs/heads/main.zip) dan ekstrak. Versi 31 juga bisa dibuka dari hasil kloning Git.
2. Di folder Film/V31, buka **Sunting-31.blend** menggunakan Blender 5.3.1. Pertahankan folder Sunting dan Audio di sebelahnya.
3. Tekan spasi untuk memutar. Gunakan penanda kamera untuk melompat ke adegan. File ini memuat 43 klip hasil render dan satu trek stereo. Model pihak ketiga yang tidak dapat dibagikan terpisah hanya tampil dalam hasil render.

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
