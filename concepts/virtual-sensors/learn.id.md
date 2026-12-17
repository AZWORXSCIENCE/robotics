# Sensor Virtual (Virtual Sensors)

- **ID Konsep Kanonik:** `robotics.fundamentals.virtual-sensors`
- **Versi Sumber Inggris:** `0.1.0` | **Skema:** `1.2.0` | **Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `robotics.fundamentals.coordinate-systems`, `physics.measurement.si-units`

## 1. Tujuan Pembelajaran

1. Membedakan keadaan sejati sistem (*underlying state* / besaran ukur) dari hasil pengamatan (*observation*) sensor virtual.
2. Menyusun persamaan pengukuran skalar dan vektor 2D dengan bias, derau, kuantisasi resolusi, batas rentang, dan data hilang (`None`).
3. Membedakan **akurasi**, **presisi**, **bias**, **resolusi**, dan **ketidakpastian baku kuantisasi** sesuai standar metrologi VIM/GUM.
4. Memodelkan pencuplikan seragam serta deret derau Gaussian deterministik memakai *seed* tetap.
5. Menjelaskan perbedaan model pengukuran matematis dari instrumen sensor fisik nyata serta menangani kasus batas dan input tak valid.

## 2. Penjelasan Intuitif

Ketika Anda berdiri di atas timbangan digital yang titik nolnya bergeser +0.2 kg dan layarnya hanya menampilkan kelipatan 0.1 kg, angka di layar bukanlah massa sejati Anda, melainkan **pengamatan** yang dipengaruhi pergeseran sistematis (*bias*) dan pembulatan (*kuantisasi*). Di ruang kelas virtual, **sensor virtual** memodelkan proses serupa secara matematis di atas koordinat atau sel kisi simulasi (`thrun2005probabilistic`; `jcgm2012vim`).

## 3. Definisi Istilah Penting

- **Besaran Ukur / Keadaan Sejati ($x$):** Nilai sebenarnya yang ingin diukur (`jcgm2012vim`, Klausul 2.3, 2.11).
- **Pengamatan Virtual ($y$):** Nilai keluaran model pengukuran matematis.
- **Galat Pengukuran ($e = y - x = b + \varepsilon$):** Gabungan **bias** sistematis ($b$) dan gangguan acak/sintetis ($\varepsilon$) (`jcgm2012vim`, Klausul 2.16–2.19).
- **Akurasi (*Accuracy*):** Kedekatan hasil ukur terhadap nilai sejati.
- **Presisi (*Precision*):** Kerapatan antar pembacaan berulang satu sama lain (presisi tinggi **tidak otomatis** akurat).
- **Resolusi ($\Delta$) dan Kuantisasi:** Langkah bacaan terkecil yang dapat dibedakan dan pembulatan ke kelipatan $\Delta$ (`jcgm2012vim`, Klausul 4.14).
- **Pengamatan Hilang (*Missing Observation*):** Kegagalan pembacaan yang dinyatakan secara eksplisit sebagai `None` (bukan 0).

## 4. Analogi Sederhana

Bayangkan memanah sasaran bernilai sejati $x = 10.0$: tiga anak panah yang seluruhnya menancap rapat di 10.2 memiliki **presisi sempurna ($s = 0$) namun berbias +0.2** (akurasi rendah); sebaliknya empat panah di 9.0, 11.0, 9.5, dan 10.5 memiliki rata-rata tepat 10.0 (**bias nol**) tetapi sebaran lebar ($s = 0.913$, presisi rendah).

## 5. Penjelasan Matematis

Model pengukuran skalar aditif dengan kuantisasi dan ketidakpastian baku persegi panjang GUM (`jcgm2008gum`, Lampiran F.2.2.1):

$$y = x + b + \varepsilon, \qquad e = y - x = b + \varepsilon, \qquad y_q = \Delta\cdot\operatorname{round}\!\left(\frac{y}{\Delta}\right), \qquad u_q = \frac{\Delta}{2\sqrt{3}}$$

Jika terdapat batas ukur $[y_{\min}, y_{\max}]$, nilai dijepit setelah kuantisasi. Pencuplikan waktu diskret mengambil nilai pada $t_k = t_0 + kT_s$ dengan frekuensi $f_s = 1/T_s$ (`ogata1995discrete`).

## 6. Contoh Perhitungan Langkah demi Langkah

**Soal:** Keadaan sejati $x = 10.0$ `sim_unit` diamati empat kali menjadi `[10.2, 10.2, None, 10.2]`. Hitung rata-rata, bias empiris, simpangan baku sampel, dan RMSE!

1. Hitung data valid: $n = 3$ (semua 10.2), data hilang = 1 (`None` diabaikan dari rata-rata).
2. Rata-rata pengamatan: $\bar{y} = (10.2 + 10.2 + 10.2)/3 = 10.2$ `sim_unit`.
3. Bias empiris: $\hat{b} = 10.2 - 10.0 = +0.2$ `sim_unit`.
4. Simpangan baku sampel: semua selisih $(y_i - \bar{y}) = 0$, sehingga $s = 0.0$ `sim_unit`.
5. RMSE: $\sqrt{[(0.2)^2 + (0.2)^2 + (0.2)^2]/3} = 0.2$ `sim_unit`.

## 7. Contoh Simulasi Virtual

Di `examples.py`:
- `observe_scalar_deterministic(10.0, bias=0.25, perturbation=-0.1)` menghasilkan `10.15`.
- `quantize_value(2.37, 0.25)` menghasilkan `2.25`, dan `quantize_value(2.5, 1.0)` menghasilkan `2.0` (aturan IEEE 754 *round-half-to-even*; `ieee2019floating`).
- `observe_seeded_gaussian_series(5.0, 4, 0.5, 0.0, seed=42)` memakai generator lokal `random.Random(42)` yang 100% reproduksibel.

## 8. Kesalahan Pemahaman Umum

1. **Menganggap presisi = akurasi:** Pembacaan rapat `[10.2, 10.2, 10.2]` tetap memiliki bias +0.2.
2. **Mengganti data hilang (`None`) dengan 0.0:** Menarik rata-rata ke arah nol secara artifisial.
3. **Mengira layar berdigit banyak pasti akurat:** Resolusi halus tidak menghapus bias kalibrasi.
4. **Mengira `round(2.5)` di Python menghasilkan 3:** Aturan IEEE 754 membulatkan nilai tengah tepat ke bilangan genap terdekat (2.0).

## 9. Latihan Konseptual

1. Jelaskan perbedaan antara sensor **proprioseptif** dan sensor **eksteroseptif** dalam robotika!
2. Mengapa mengganti data hilang (`None`) dengan 0.0 merusak analisis statistik pengukuran?

## 10. Latihan Numerik

1. Sensor virtual memiliki resolusi $\Delta = 0.6$ `sim_unit`. Hitung galat kuantisasi maksimum $|e_q|_{\max}$ serta ketidakpastian baku kuantisasi $u_q$ menurut GUM!
2. Sensor dengan rentang ukur [0.0, 10.0] mengamati keadaan sejati $x = 12.4$ dengan bias +0.6 dan gangguan 0.0. Berapa nilai keluaran akhirnya?

## 11. Jawaban dan Pembahasan

- **Jawaban Konseptual 1:** Sensor proprioseptif mengukur keadaan internal robot (mis. pose atau sudut sendi), sedangkan sensor eksteroseptif mengukur lingkungan luar (mis. status rintangan pada sel kisi tetangga) (`siciliano2009robotics`).
- **Jawaban Konseptual 2:** Angka 0.0 adalah nilai ukur yang sah; memakainya untuk data yang sebenarnya hilang akan menggeser rata-rata dan memperbesar bias serta RMSE secara palsu.
- **Jawaban Numerik 1:** $|e_q|_{\max} = \Delta/2 = 0.3$ `sim_unit`; $u_q = 0.6 / (2\sqrt{3}) = 0.1\sqrt{3} \approx 0.173205$ `sim_unit`.
- **Jawaban Numerik 2:** Bacaan mentah $12.4 + 0.6 = 13.0$ melebihi batas atas 10.0, sehingga keluaran terjepit (*clamped*) pada **10.0** `sim_unit`.

## 12. Kesimpulan

Model sensor virtual memformalkan perbedaan antara keadaan sejati dan pengamatan lewat bias, derau, kuantisasi ($u_q = \Delta/(2\sqrt{3})$), pencuplikan diskret, batas rentang, dan data hilang—membekali pemahaman metrologi yang kokoh sebelum melangkah ke kendali umpan balik.
