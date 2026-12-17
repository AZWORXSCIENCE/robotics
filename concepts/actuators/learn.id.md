# Aktuator (Actuators)

- **ID Konsep Kanonik:** `robotics.fundamentals.actuators`
- **Versi Sumber Inggris:** `0.1.0` | **Skema:** `1.2.0` | **Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `physics.mechanics.newtons-second-law`, `physics.mechanics.energy-conservation`

## 1. Tujuan Pembelajaran

1. Mendefinisikan **aktuasi** secara konseptual dan membedakan fungsi **mengamati (sensor)** dari **bertindak (aktuator)**.
2. Menghubungkan prinsip fisik aktuasi dengan Hukum II Newton, usaha mekanis, kekekalan energi, efisiensi konversi, dan derajat kebebasan.
3. Mengenal kategori umum aktuator fisik (elektrik, hidrolik, pneumatik, termal/piezoelektrik) khusus untuk literasi ilmiah non-operasional.
4. Memodelkan aksi virtual diskret, pembaruan keadaan terbatas, **saturasi** matematis, dan pembatas laju (*rate limiting*).
5. Membedakan aksi virtual ideal pada simulasi dari perilaku aktuator fisik nyata.

## 2. Penjelasan Intuitif

Sensor ibarat "indra" yang membaca keadaan dunia, sedangkan **aktuator** ibarat "otot" yang benar-benar mengubah keadaan sistem (`iso2021robotics`, Klausul 4.1). Dalam simulasi kelas, aktuator dimodelkan sebagai operator matematis yang mengubah posisi token atau angka keadaan $x_k$ berdasarkan perintah masukan $u_k$—dengan batas maksimum (**saturasi**) yang mencerminkan keterbatasan nyata tanpa melibatkan rangkaian listrik atau mesin fisik.

## 3. Definisi Istilah Penting

- **Aktuator:** Mekanisme pengubah energi menjadi gerak atau gaya pada robot fisik (`iso2021robotics`, Klausul 4.1); dalam sistem matematis, operator perubahan keadaan terbatas $(x_k, u_k) \mapsto x_{k+1}$.
- **Masukan ($u$) dan Keluaran ($x$ atau $y$):** Perintah yang diberikan ke sistem dan perubahan keadaan yang dihasilkan (`astrom2021feedback`).
- **Usaha Mekanis ($W = F\Delta s$) & Efisiensi ($\eta = E_{\text{out}}/E_{\text{in}}$):** Energi yang dipindahkan gaya konstan searah perpindahan (`J`) serta rasio tak berdimensi $0 \le \eta \le 1$ (`moebs2016physics`).
- **Saturasi ($\operatorname{sat}$) & Pembatas Laju:** Penjepitan amplitudo perintah ke $[u_{\min}, u_{\max}]$ serta pembatasan perubahan antar langkah $|u_k^{\text{eff}} - u_{k-1}^{\text{eff}}| \le \Delta u_{\max}$.

## 4. Analogi Sederhana

Bayangkan keran air di wastafel: memutar keran adalah perintah masukan $u_k$. Begitu keran terbuka penuh, memutar lebih jauh tidak menambah debit air (**saturasi**). Selain itu, memutar pegangan dari tertutup ke terbuka penuh membutuhkan beberapa detik secara bertahap (**pembatas laju**).

## 5. Penjelasan Matematis

$$F_{\text{net}} = ma, \qquad W = F\Delta s, \qquad \eta = \frac{E_{\text{out}}}{E_{\text{in}}}, \qquad E_{\text{loss}} = E_{\text{in}} - E_{\text{out}}$$
$$\operatorname{sat}(u;\; u_{\min}, u_{\max}) = \min(u_{\max}, \max(u_{\min}, u)), \qquad x_{k+1} = x_k + \operatorname{sat}(u_k;\; -u_{\max}, u_{\max})$$

Kategori aktuator fisik untuk literasi ilmiah (non-operasional, tanpa pengkabelan atau pemilihan motor): **elektrik/elektromagnetik**, **hidrolik** (fluida cair bertekanan), **pneumatik** (gas terkompresi), dan **termal/piezoelektrik** (`siciliano2009robotics`, Bab 5).

## 6. Contoh Perhitungan Langkah demi Langkah

**Soal:** Keadaan virtual 1D di $x_0 = 2.0$ `sim_unit` dengan batas langkah $u_{\max} = 2.0$ menerima perintah $u = 6.0$. Hitung keadaan baru, serta hitung efisiensi untuk $E_{\text{in}} = 100$ J dan $E_{\text{out}} = 75$ J!

1. Periksa batas saturasi: $6.0 > 2.0$, maka perintah efektif terjepit menjadi $+2.0$ (`saturated = True`).
2. Perbarui keadaan: $x_1 = 2.0 + 2.0 = 4.0$ `sim_unit`.
3. Hitung efisiensi: $\eta = 75 / 100 = 0.75$ (75%, tak berdimensi).
4. Hitung rugi energi: $E_{\text{loss}} = 100 - 75 = 25.0$ J.

## 7. Contoh Simulasi Virtual

Di `examples.py`:
- `apply_discrete_grid_action([0, 2], "LEFT", 5, 5)` tertahan dinding kiri sehingga mengembalikan `position=[0, 2]`, `blocked=True`.
- `apply_rate_limited_sequence([5.0, 5.0, 5.0], 0.0, 2.0, -4.0, 4.0)` menghasilkan `[2.0, 4.0, 4.0]`.
- `conceptual_energy_efficiency(120.0, 100.0)` melempar `ValueError` karena $\eta > 1$ melanggar kekekalan energi.

## 8. Kesalahan Pemahaman Umum

1. **Menukar peran sensor dan aktuator:** Sensor mengamati; aktuator bertindak mengubah keadaan.
2. **Mengira perintah perangkat lunak selalu terwujud penuh:** Saturasi, dinding batas, atau gaya beban membatasi gerak nyata.
3. **Mengira efisiensi bisa lebih dari 100%:** Hukum kekekalan energi melarang $E_{\text{out}} > E_{\text{in}}$.
4. **Mengira aktuator yang diam menahan beban tidak membuang energi:** Meski perpindahan $\Delta s = 0$ sehingga usaha mekanis $W = 0$ ($\eta = 0$), energi masukan tetap berubah menjadi panas!

## 9. Latihan Konseptual

1. Mengapa operator saturasi $\operatorname{sat}(u; -u_{\max}, u_{\max})$ bersifat **non-linear**?
2. Jelaskan dua perbedaan mendasar antara aksi sel kisi virtual dan gerak aktuator fisik di dunia nyata!

## 10. Latihan Numerik

1. Sebuah benda uji konseptual bermassa $m = 3.0$ kg menerima gaya bersih $F_{\text{net}} = 12.0$ N. Berapa percepatannya $a$?
2. Gaya konstan 10.0 N mendorong benda sejauh 2.5 m searah gaya; hitung usaha mekanis $W$ dalam Joule!

## 11. Jawaban dan Pembahasan

- **Jawaban Konseptual 1:** Fungsi linear wajib memenuhi $f(u_1 + u_2) = f(u_1) + f(u_2)$. Untuk $u_1 = u_2 = 0.75 u_{\max}$, $\operatorname{sat}(u_1) + \operatorname{sat}(u_2) = 1.5 u_{\max}$, sedangkan $\operatorname{sat}(u_1 + u_2) = \operatorname{sat}(1.5 u_{\max}) = 1.0 u_{\max}$. Ketidaksamaan ini membuktikan saturasi bersifat non-linear (`astrom2021feedback`).
- **Jawaban Konseptual 2:** (a) Aksi kisi virtual berpindah instan tanpa inersia, sedangkan aktuator fisik bermassa dan berbatas percepatan; (b) aktuator fisik mengalami gesekan, *backlash* roda gigi, pemanasan, dan keausan yang tidak ada pada bilangan virtual.
- **Jawaban Numerik 1:** $a = F_{\text{net}}/m = 12.0 / 3.0 = 4.0$ m/s².
- **Jawaban Numerik 2:** $W = F\Delta s = 10.0 \times 2.5 = 25.0$ J.

## 12. Kesimpulan

Aktuator merepresentasikan transformasi perintah (dan energi pada sistem fisik) menjadi perubahan keadaan terbatas yang tunduk pada Hukum Newton, kekekalan energi ($\eta \le 1$), serta saturasi, melengkapi pasangan sensor-aktuator bagi kendali umpan balik.
