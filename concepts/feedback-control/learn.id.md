# Kendali Umpan Balik (Feedback Control)

- **ID Konsep Kanonik:** `robotics.fundamentals.feedback-control`
- **Versi Sumber Inggris:** `0.1.0` | **Skema:** `1.2.0` | **Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `robotics.fundamentals.virtual-sensors`, `robotics.fundamentals.actuators`, `math.functions.linear-functions`

## 1. Tujuan Pembelajaran

1. Mendefinisikan **umpan balik** (*feedback*) serta membedakan sistem **lup terbuka** dan **lup tertutup**.
2. Menulis dan menyelesaikan relasi rekurensi skalar waktu-diskret untuk kendali umpan balik proporsional.
3. Menentukan selang tepat $K_p$ yang menghasilkan konvergensi monoton, *deadbeat*, osilasi teredam, osilasi tetap, dan divergensi.
4. Memahami peran matematis konseptual suku P, I, dan D, serta pengaruh ketidakpastian sensor (bias/derau) dan saturasi aktuator.
5. Membedakan konvergensi matematis model abstrak dari keandalan sistem kendali fisik nyata.

## 2. Penjelasan Intuitif

Bayangkan mengisi segelas air hingga garis target $r = 10$ cm. Jika Anda menuang dengan mata tertutup selama 3 detik saja, itulah **lup terbuka**—setiap perubahan aliran membuat tinggi air meleset. Jika Anda terus mengamati tinggi air ($y_k$), menghitung selisih terhadap target ($e_k = r - y_k$), lalu mengecilkan kucuran saat mendekati garis, itulah **kendali umpan balik lup tertutup** (`astrom2021feedback`, Bab 1).

## 3. Definisi Istilah Penting

- **Nilai Acuan ($r$), Keadaan Teramati ($y_k$), dan Galat ($e_k = r - y_k$):** Target, bacaan sensor virtual, dan selisihnya.
- **Relasi Rekurensi / Persamaan Beda:** Aturan iteratif penentu $x_{k+1}$ dari $x_k$ (`ogata1995discrete`).
- **Umpan Balik Negatif vs. Positif:** Negatif ($K_p > 0$) mengurangi galat menuju $r$; positif ($K_p < 0$) memperbesar galat menjauhi $r$.
- **Kesetimbangan ($x^*$) & Stabilitas:** Titik tetap tempat keadaan konvergen (**stabil asimtotik**), berayun tetap (**stabil marjinal**), atau membesar tak terbatas (**divergen / tak stabil**).

## 4. Analogi Sederhana

Bayangkan melangkah menuju garis lurus berjarak 10 m dengan melompat $K_p$ kali sisa jarak di tiap langkah: $K_p = 0.5$ mendekat halus ($0 \to 5 \to 7.5 \to 8.75 \to 9.375$); $K_p = 1.0$ tepat mendarat di 10 dalam 1 langkah (*deadbeat*); $K_p = 1.5$ melampaui lalu mengecil (**osilasi teredam**); $K_p = 2.0$ memantul di 0 dan 20 selamanya (**osilasi tetap**); $K_p = 2.5$ memantul makin liar (**divergensi osilatif**).

## 5. Penjelasan Matematis

$$e_k = r - y_k, \qquad x_{k+1} = x_k + K_p(r - x_k), \qquad e_k = (1 - K_p)^k e_0$$

Syarat eksak konvergensi ($e_k \to 0$) adalah $|1 - K_p| < 1 \iff 0 < K_p < 2$. Jika sensor memiliki bias konstan $b$ ($y_k = x_k + b$), kesetimbangan bergeser ke $x^* = r - b$. Secara konseptual, bentuk PID diskret menjumlahkan galat sekarang (P), akumulasi galat lampau (I), dan laju perubahan galat (D):

$$u_k = K_p e_k + K_i\sum_{j=0}^{k} e_j\Delta t + K_d\frac{e_k - e_{k-1}}{\Delta t}$$

## 6. Contoh Perhitungan Langkah demi Langkah

**Soal:** Diketahui $x_0 = 0.0$, target $r = 8.0$, dan $K_p = 1.5$ (tanpa bias/saturasi). Hitung $x_1, x_2, x_3, x_4$ dan tentukan rezim stabilitasnya!

1. Pengali lup tertutup $a = 1 - 1.5 = -0.5 \in (-1, 0)$ $\implies$ **osilasi teredam** (stabil asimtotik).
2. $k = 0$: $e_0 = 8$, $u_0 = 12 \implies x_1 = 12.0$.
3. $k = 1$: $e_1 = -4$, $u_1 = -6 \implies x_2 = 6.0$.
4. $k = 2$: $e_2 = 2$, $u_2 = 3 \implies x_3 = 9.0$.
5. $k = 3$: $e_3 = -1$, $u_3 = -1.5 \implies x_4 = 7.5$.

Deret keadaan `[0.0, 12.0, 6.0, 9.0, 7.5]` berayun melintasi 8.0 sambil menyusut setengahnya tiap langkah!

## 7. Contoh Simulasi Virtual

Di `examples.py`:
- `simulate_scalar_feedback(0.0, 10.0, 0.5, 4, max_action=3.0)` menunjukkan saturasi: `[0.0, 3.0, 6.0, 8.0, 9.0]`.
- `simulate_scalar_feedback(0.0, 10.0, 1.0, 2, sensor_bias=2.0)` menghasilkan `[0.0, 8.0, 8.0]` (membuktikan pergeseran $x^* = r - b = 8.0$).
- `simulate_bounded_grid_feedback_1d(0, 5, 0, 10, 2, 5)` melangkah pada kisi bilangan bulat: `[0, 2, 4, 5, 5, 5]`.

## 8. Kesalahan Pemahaman Umum

1. **Mengira $K_p$ makin besar selalu mempercepat konvergensi:** Di waktu diskret, $K_p \ge 2$ justru membuat sistem tidak stabil.
2. **Mengira kendali umpan balik meniadakan bias sensor tetap:** Pengendali mempercayai bacaan $y_k$, sehingga bias $b$ menggeser keadaan sejati ke $r - b$.
3. **Menyamakan konvergensi rumus 1D dengan keamanan robot fisik:** Sistem nyata memiliki inersia multi-orde, jeda waktu, dan risiko kegagalan perangkat keras; modul ini bukan panduan penyetelan pengendali fisik.

## 9. Latihan Konseptual

1. Jelaskan perbedaan pola divergensi antara $K_p = -0.5$ (umpan balik positif) dan $K_p = 2.5$ (umpan balik negatif terlalu besar)!
2. Apa yang dimaksud dengan *integrator windup* secara konseptual saat suku I bertemu saturasi aktuator?

## 10. Latihan Numerik

1. Untuk $x_0 = 0.0$, $r = 10.0$, dan $K_p = 0.5$, hitung $x_4$ secara langsung memakai rumus tertutup $x_k = r + (1 - K_p)^k(x_0 - r)$!
2. Diberikan riwayat galat `[4.0, 2.0]` dengan $\Delta t = 1.0$ s, $K_p = 1.0$, $K_i = 0.5$ s⁻¹, dan $K_d = 0.25$ s. Hitung suku P, I, D, dan total $u_1$!

## 11. Jawaban dan Pembahasan

- **Jawaban Konseptual 1:** Keduanya memiliki $|1 - K_p| > 1$ sehingga $|e_k|$ membesar eksponensial; namun pada $K_p = -0.5$ ($a = +1.5$), tanda galat tetap sama (**divergensi monoton**), sedangkan pada $K_p = 2.5$ ($a = -1.5$), tanda galat berganti di setiap langkah (**divergensi osilatif**).
- **Jawaban Konseptual 2:** Saat aktuator sudah jenuh di batas maksimum, suku integral terus mengakumulasi galat menjadi terlalu besar sehingga memicu lonjakan berlebih (*overshoot*) lama setelah galat berbalik arah (`astrom2021feedback`, Bab 11).
- **Jawaban Numerik 1:** $x_4 = 10 + (0.5)^4(-10) = 10 - 0.625 = 9.375$.
- **Jawaban Numerik 2:** $P = 2.0$, $I = 0.5(4.0 + 2.0)(1.0) = 3.0$, $D = 0.25(2.0 - 4.0)/1.0 = -0.5$, total $u_1 = 4.5$.

## 12. Kesimpulan

Kendali umpan balik menutup hubungan sensor dan aktuator melalui galat $e_k = r - y_k$, menetapkan syarat stabilitas tepat $0 < K_p < 2$, serta memperlihatkan dampak nyata bias sensor dan saturasi sebelum memasuki simulasi robot virtual utuh.
