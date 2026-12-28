# SLIPSTREAM 13 · Tata suara

[Dengarkan master stereo](Master.wav) · 30,00 detik · 25 fps · WAV PCM 24 bit, 48 kHz

Musik **Garis Cahaya** berasal dari rekaman instrumental asli proyek yang dibuat dengan Sound. Edisi ini menyusun ulang bagian awal, jeda, ketukan dan akhir dari rekaman itu. *The Escape* menjadi acuan irama penyuntingan dan jarak suara. Seluruh musik serta efek di sini berasal dari pustaka SLIPSTREAM.

## Perbandingan untuk peninjauan

[Drift Plus](Drift-Plus.wav) memakai campuran yang sama selama 25 detik pertama. Perubahan level di lima detik terakhir mengikuti turunnya gigi dan sudut kamera udara. Mesin naik hingga 3 dB dan ban hingga 4,1 dB. Musik turun hingga 2,8 dB. Hasil pengukuran −15,7 LUFS-I dan −1,9 dBTP.

[Tanpa musik](Tanpa-Musik.wav) menjumlahkan jalur 01–09 tanpa penambahan volume. Hasil pengukuran −18,7 LUFS-I dan −3,3 dBTP. Keduanya bisa dibandingkan di [pemutar lokal](../Lihat.html). Angka per adegan berikut berlaku untuk Master.

## Penempatan di Blender

Pasang [Master.wav](Master.wav) pada frame 1 untuk mendengarkan hasil lengkap. Untuk menyunting, pakai sepuluh file WAV bernomor 01–10 pada frame 1 dengan volume 1,0 dan pan tengah. Matikan master saat sepuluh jalur itu aktif. Volume, penempatan stereo dan reduksi puncak sudah dicetak pada masing-masing jalur.

## Urutan suara

| Waktu (detik) | Frame awal | Peristiwa |
|---|---|---|
| 0,00–2,76 | 1 | [Ruang hanggar](01-Ruang.wav) dan kait [pintu gulung](02-Pintu.wav) mengawali ketukan. |
| 2,76–4,96 | 70 | Pantulan di kaca. Motor pintu dan aliran udara bertambah seiring bukaan. |
| 4,96–7,16 | 125 | Kamera atap. Tarikan sabuk mulai masuk dari [kabin](03-Kabin.wav). |
| 7,16–9,16 | 180 | Ruang atap terbuka. Kunci sabuk sekitar 8,40, kemudian pintu mencapai batas. |
| 9,16–12,36 | 230 | Pedal rem, sakelar sekitar 10,40, [starter](04-Mesin.wav) dan semburan knalpot di atas jeda musik. Putaran turun sebelum pemilih gigi. |
| 12,36–14,32 | 310 | Gesekan [karet pada lantai](05-Aspal.wav) mengikuti kemudi 12,72–13,88. Rem lepas dan pedal gas masuk menjelang gerak 14,08. |
| 14,32–16,24 | 359 | Kamera di belakang. Ketukan as depan di pelat pada 15,67 lalu belakang sekitar 16,18. Pantulan hanggar memendek. |
| 16,24–18,24 | 407 | Saat judul pertama, pelepasan torsi dan perpindahan gigi 1 ke 2 sekitar 16,43 terdengar menjauh. |
| 18,24–23,52 | 457 | Ban depan lalu ban belakang melintasi lensa. Mesin, udara dan [pantulan](09-Pantulan.wav) bergerak dari kiri ke kanan. Putaran stabil dalam gerak lambat. |
| 23,52–26,08 | 589 | Bunyi [pedal](06-Pedal-Rem.wav) dan rem sekitar 24,42, [turun gigi](07-Gigi.wav) sekitar 24,90 lalu naik gigi sekitar 25,30. Suara selip masuk sebelum gambar udara. |
| 26,08–30,00 | 653 | Ketukan utama [musik](10-Garis-Cahaya.wav) kembali. Mesin mengikuti poros belakang, [ban selip](08-Drift.wav) terdengar jauh dan bergerak sedikit ke kanan saat putaran berlanjut. |

## Penyesuaian gerak dan jarak

Gerak kemudi dan laju keluar diambil dari lintasan rig. Kedua ketukan pelat mengikuti titik lintasan gandar. Untuk lintasan samping yang diperlambat, pitch suara mengikuti perkiraan laju sebelum gerak lambat. Perpindahan gigi antara kedua adegan adalah pilihan penyuntingan saat mobil di luar gambar.

Pada drift, laju permukaan belakang dihitung dari rata-rata dua roda penggerak dengan radius efektif 0,3342 m. Estimasi putaran memakai rasio gigi dua 2,593 dan rasio gardan 3,462. Target berkisar 4129–4796 rpm. Sudut lintasan dan kecepatan roda dibedakan agar suara tetap naik saat ban berputar di tempat. [Target suara per frame](Putaran.csv) dan [data drift](Drift.csv) memuat perhitungan untuk film.

Derit ban dan mesin disaring untuk perspektif kamera udara. [Catatan level per frame](Level.csv) memuat RMS stereo dBFS dalam jendela 1.920 sampel, dengan batas tampilan −100 dBFS. Pada drift, RMS musik rata-rata 6,2 dB di atas mesin dan 14,6 dB di atas gesekan ban. Saat starter, musik memberi ruang untuk mesin.

## Pemeriksaan ekspor

- Seluruh 13 berkas berisi tepat 1.440.000 sampel stereo per kanal, 48.000 Hz, 24 bit. Penjumlahan digital 10 jalur sama persis dengan master untuk kedua kanal.
- Master terukur −15,6 LUFS-I, LRA 5,8 LU, puncak sejati −1,9 dBTP. Perubahan RMS saat dijumlahkan ke mono −0,39 dB.
- Kanal kiri mesin unggul 4,0 dB saat mobil masuk ke sisi gambar, lalu kanal kanan unggul 5,5 dB saat mobil meninggalkan layar.
- Waktu diselaraskan ke kamera dan rig 3D. Sinkronisasi dengan gerakan akhir tetap perlu diputar bersama film saat urutan gambar tersedia.

| Detik | Musik | Mesin dan gigi | Selip | Semua efek | Master |
|---|---|---|---|---|---|
| 0,00–2,76 | −22,8 | — | — | −28,3 | −21,8 |
| 2,76–4,96 | −19,7 | — | — | −29,0 | −19,2 |
| 4,96–7,16 | −17,9 | — | — | −27,3 | −17,5 |
| 7,16–9,16 | −20,8 | — | — | −27,9 | −20,0 |
| 9,16–10,40 | −22,2 | −47,6 | — | −26,8 | −20,8 |
| 10,40–11,56 | −59,0 | −15,8 | — | −15,7 | −15,7 |
| 11,56–12,36 | −28,8 | −22,0 | — | −20,3 | −19,9 |
| 12,36–14,32 | −20,6 | −20,1 | — | −19,4 | −16,9 |
| 14,32–16,24 | −19,8 | −16,3 | — | −15,5 | −14,2 |
| 16,24–18,24 | −17,4 | −24,6 | — | −23,1 | −16,4 |
| 18,24–23,52 | −20,1 | −18,2 | — | −17,7 | −15,7 |
| 23,52–26,08 | −23,1 | −21,8 | −36,7 | −20,9 | −18,9 |
| 26,08–30,00 | −16,1 | −22,3 | −30,7 | −20,8 | −14,8 |

Tabel memakai RMS stereo dBFS untuk tiap bagian. Tanda pisah menandai jalur yang diam. Perbandingan angka membantu meninjau keseimbangan dan tidak menunjukkan tingkat kenyaringan yang dirasakan secara langsung.

## Rekaman kendaraan

| Rekaman | Pembuat | Lisensi | Bagian yang dipakai |
| --- | --- | --- | --- |
| [BMW 335i N55, engine and exhaust](https://commons.wikimedia.org/wiki/File%3ABMW_335i_-_engine_and_exhaust_sound_%28YouTube_dsUE2KJEpqQ%29.opus) | [때먕TV](https://www.youtube.com/watch?v=dsUE2KJEpqQ) | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) | Starter, nyala awal, putaran stasioner dan lapisan rendah ketika mobil bergerak |
| [BMW M2 Competition dengan Remus](https://commons.wikimedia.org/wiki/File%3ABMW_M2_Competition_with_Remus_exhaust_-_engine_and_exhaust_sound_%28YouTube_51_uOnGip4w%29.opus) | [PointShiftDrive](https://www.youtube.com/watch?v=51_uOnGip4w) | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) | Lapisan starter, knalpot, akselerasi dan perpindahan gigi, perubahan torsi dan gas singkat ketika turun gigi |
| [Classic Car Dolomite Pedals Interior](https://freesound.org/people/mincedbeats/sounds/630541/) | mincedbeats | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) | Bunyi pedal kabin sebagai pijakan dan pelepasan rem |
| [Gas Pedal on 1979 Mercury Zephyr Sedan](https://freesound.org/people/j_soundeffects/sounds/636003/) | j_soundeffects | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Aksen pedal gas di bawah suara mesin |

Cuplikan diolah dengan pemotongan, penyesuaian laju putar, penyaringan frekuensi, penempatan stereo, gema, dan pengaturan volume mengikuti kamera. Sumber mesin diambil dari rekaman efek suara di Wikimedia Commons. Saat diperiksa, dua halaman berkas tersebut mencantumkan CC BY 3.0 dan menandai lisensi sumber untuk peninjauan komunitas. Pertahankan kredit dan periksa status sumber sebelum publikasi. Produsen dan perekam tidak berafiliasi dengan proyek.

Target suara adalah BMW M2 F87 awal. Rekaman N55 berasal dari 335i sesuai judul yang diberikan perekam. M2 Competition menggunakan varian mesin dan sistem pembuangan berbeda. Hasil campuran adalah interpretasi untuk film. Versi ini tidak memuat rekaman M4 dan M6.

## Rekaman lapangan dan foley

Semua sumber suara di bawah tercantum sebagai [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) di Freesound. Berkas yang dipakai berasal dari pratinjau HQ penerbit. Bagian terpilih dipotong, diselaraskan, disaring, dilapis, diberi posisi stereo dan dicampur pada 48 kHz. WAV yang disertakan merupakan ekspor hasil olah 24 bit. Klik judul untuk membuka sumber asli.

| Lapisan | Rekaman dan pembuat | Pemakaian |
| --- | --- | --- |
| Ruang | [Gudang luas, kyles](https://freesound.org/people/kyles/sounds/637513/) | Suara dalam ruang dan aktivitas lalu lintas dari kejauhan |
| Ruang | [Dermaga Saint-Nazaire, bruno.auzet](https://freesound.org/people/bruno.auzet/sounds/838021/) | Suasana dari luar mengikuti bukaan pintu |
| Ruang | [Derek pelabuhan, bruno.auzet](https://freesound.org/people/bruno.auzet/sounds/838014/) | Satu isyarat jauh saat gambar dari atas |
| Pintu | [Garage door, kyles](https://freesound.org/people/kyles/sounds/637576/) | Detail rantai dan pengunci, waktu buka mengikuti gerak pintu |
| Pintu | [Roller shutter, nicola_ariutti](https://freesound.org/people/nicola_ariutti/sounds/335364/) | Lapisan rendah motor dan rel, waktu buka mengikuti gerak pintu |
| Kabin | [Seat belt pulling and clicking, evsecrets](https://freesound.org/people/evsecrets/sounds/170743/) | Tarikan dan penguncian sabuk |
| Kabin | [Button click wheel, Audy_Leonard](https://freesound.org/people/Audy_Leonard/sounds/431818/) | Tombol sebagai penanda lampu |
| Kabin | [Gear select, greatsoundstube](https://freesound.org/people/greatsoundstube/sounds/629324/) | Masuk gigi |
| Roda | [Gesekan ban pelindung dermaga, kyles](https://freesound.org/people/kyles/sounds/450257/) | Foley kontak karet dengan beton |
| Roda | [Car rolling on asphalt, orlandorizo](https://freesound.org/people/orlandorizo/sounds/591079/) | Ban menggelinding dan hentakan suspensi |
| Roda | [Car soundz, Vesperia94](https://freesound.org/people/Vesperia94/sounds/380801/) | Dua bunyi roda melewati logam |
| Akustik | [Garage 1.7s IR, djericmark](https://freesound.org/people/djericmark/sounds/732134/) | Konvolusi untuk pintu, kabin, roda dan mesin |
| Lintasan | [Passing car + road bump, Breviceps](https://freesound.org/people/Breviceps/sounds/508170/) | Lapisan udara saat mobil melewati kamera |
| Ban | [Chrysler LHS tire squeal 03, audible-edge](https://freesound.org/people/audible-edge/sounds/71738/) | Awal selip di jeda judul lalu aksen karet saat kamera di atas |
| Ban | [Chrysler LHS tire squeal 04, audible-edge](https://freesound.org/people/audible-edge/sounds/71739/) | Gesekan pada tikungan dan pengambilan dari atas |
| Ban | [Car peels off, therisingorder](https://freesound.org/people/therisingorder/sounds/271337/) | Aksen pendek saat ban kehilangan traksi |
