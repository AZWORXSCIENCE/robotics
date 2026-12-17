# Kinematika (Kinematics)

- **ID Konsep Kanonik:** `robotics.fundamentals.kinematics`
- **Versi Sumber Inggris:** `0.1.0` | **Skema:** `1.2.0` | **Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `robotics.fundamentals.coordinate-systems`, `physics.mechanics.uniform-motion`

## 1. Tujuan Pembelajaran

1. Mendefinisikan **kinematika** serta membedakannya secara tegas dari **dinamika**.
2. Menghitung posisi, perpindahan (*displacement*), panjang lintasan (*path length*), kecepatan (*velocity*), kelajuan (*speed*), serta gerak lurus dan sudut beraturan 2D.
3. Menyatakan pose virtual 2D memakai tiga **derajat kebebasan** $(x, y, \theta)$.
4. Menerapkan pembaruan waktu diskret (*discrete-time update*) Euler maju serta menilai galat diskretisasi numerik.
5. Menjelaskan batasan model kinematika ideal dibanding perilaku robot fisik nyata.

## 2. Penjelasan Intuitif

Bayangkan menonton animasi agen virtual meluncur di atas lantai kisi datar. Jika Anda hanya mencatat *"agen berpindah dari $(1, 2)$ ke $(9, 0)$ dalam 4 detik sambil berputar 1 rad"* tanpa membahas berat agen atau gaya dorong motornya, Anda sedang mempelajari **kinematika**. Begitu gaya, torsi, dan massa diperhitungkan, kajian berpindah ke **dinamika** (`craig2018robotics`).

## 3. Definisi Istilah Penting

- **Kinematika:** Geometri gerak (posisi, perpindahan, orientasi, kecepatan) sebagai fungsi waktu tanpa membahas gaya penyebabnya (`moebs2016physics`).
- **Dinamika:** Studi hubungan antara gerak dengan gaya, torsi, massa, dan inersia.
- **Perpindahan ($\Delta\mathbf{p}$):** Selisih vektor posisi akhir dikurangi posisi awal, $\mathbf{p}_2 - \mathbf{p}_1$.
- **Panjang Lintasan ($L$):** Total jarak skalar sepanjang jalur tempuh; selalu memenuhi $L \ge \|\Delta\mathbf{p}\|_2$.
- **Kecepatan ($\mathbf{v}$) vs. Kelajuan ($v$):** Kecepatan memiliki arah $(v_x, v_y)$; kelajuan adalah besar skalarnya $v = \sqrt{v_x^2 + v_y^2}$.
- **Derajat Kebebasan (DOF):** Jumlah koordinat bebas minimum penentu konfigurasi (`lynch2017modern`; `iso2021robotics`). Benda tegar datar memiliki **3 DOF**: $(x, y, \theta)$.
- **Pose Virtual ($\mathbf{q}$):** Tupel $(x, y, \theta)$ yang menyatukan posisi dan arah hadap agen virtual.

## 4. Analogi Sederhana

Bayangkan seekor semut berjalan mengelilingi tepi segitiga siku-siku bersisi 3 cm, 4 cm, dan 5 cm hingga kembali persis ke titik awal. **Panjang lintasannya** adalah 12 cm, tetapi **perpindahan bersihnya** adalah **0 cm** karena titik akhir berimpit dengan titik awal.

## 5. Penjelasan Matematis

Untuk gerak global beraturan dengan kecepatan konstan $(v_x, v_y)$ dan kecepatan sudut $\omega$:

$$x(t) = x_0 + v_x\Delta t, \qquad y(t) = y_0 + v_y\Delta t, \qquad \theta(t) = \theta_0 + \omega\Delta t$$

Untuk agen virtual yang melaju searah hadapnya $\theta_k$ dengan kelajuan $v$ dan laju belok $\omega$ pada langkah waktu diskret $\Delta t > 0$ (metode **Euler maju**):

$$x_{k+1} = x_k + v\cos(\theta_k)\Delta t, \qquad y_{k+1} = y_k + v\sin(\theta_k)\Delta t, \qquad \theta_{k+1} = \theta_k + \omega\Delta t$$

## 6. Contoh Perhitungan Langkah demi Langkah

**Soal:** Sebuah agen virtual mulai di pose $\mathbf{q}_0 = (0, 0, \pi/2)$ (menghadap Utara) dengan kelajuan maju $v = 2.0$ `sim_unit/s`, kecepatan sudut $\omega = 0.5$ rad/s, dan langkah waktu $\Delta t = 0.5$ s. Hitung pose $\mathbf{q}_1$ setelah 1 langkah Euler maju!

1. Evaluasi trigonometri arah awal $\theta_0 = \pi/2$: $\cos(\pi/2) = 0$ dan $\sin(\pi/2) = 1$.
2. Perbarui $x$: $x_1 = 0 + 2.0 \cdot 0 \cdot 0.5 = 0.0$ `sim_unit`.
3. Perbarui $y$: $y_1 = 0 + 2.0 \cdot 1 \cdot 0.5 = 1.0$ `sim_unit`.
4. Perbarui sudut hadap: $\theta_1 = \pi/2 + 0.5 \cdot 0.5 = \pi/2 + 0.25 \approx 1.820796$ rad.
5. Pose baru adalah $\mathbf{q}_1 = (0.0, 1.0, 1.820796)$.

## 7. Contoh Simulasi Virtual

Di `examples.py` (dibatasi `MAX_SIMULATION_STEPS = 1000`):
- `simulate_uniform_trajectory([0.0, 0.0, 0.0], vx=1.0, vy=2.0, omega=0.1, dt=0.5, steps=4)` menghasilkan 5 pose berturut-turut mulai `(0, 0, 0)` hingga `(2.0, 4.0, 0.2)`.
- Pada busur seperempat lingkaran eksak ($v = 1$, $\omega = 1$, $T = \pi/2$, titik akhir eksak $(1, 1)$), galat posisi metode Euler maju turun sebanding $\Delta t$: 1.151 ($N = 1$), 0.278 ($N = 4$), 0.069 ($N = 16$), dan 0.011 `sim_unit` ($N = 100$).

## 8. Kesalahan Pemahaman Umum

1. **Mengira kelajuan konstan berarti kecepatan konstan:** Saat berbelok melingkar dengan kelajuan tetap, arah terus berubah sehingga vektor kecepatan berubah.
2. **Menyamakan jarak tempuh dengan perpindahan:** Pada lintasan tertutup, perpindahan bersih nol walau panjang lintasan positif.
3. **Menganggap langkah Euler besar tetap akurat saat berbelok:** Membekukan $\theta_k$ selama $\Delta t$ besar membuat lintasan melenceng keluar dari busur lingkaran sejati.
4. **Mengira kinematika saja cukup untuk menggerakkan robot fisik:** Kinematika mengabaikan massa, gesekan, selip roda, dan batas torsi motor.

## 9. Latihan Konseptual

1. Mengapa partikel titik di bidang 2D memiliki 2 DOF, sedangkan agen virtual berbentuk panah tegar memiliki 3 DOF?
2. Jelaskan mengapa metode Euler maju bersifat eksak ketika $\omega = 0$, tetapi menghasilkan galat numerik ketika $\omega \ne 0$!

## 10. Latihan Numerik

1. Partikel virtual mulai di $\mathbf{p}_0 = (1, 2)$ dengan kecepatan konstan $(3, -4)$ `sim_unit/s` selama 2 s. Hitung kelajuan skalar dan posisi akhirnya!
2. Sudut orientasi agen mencapai $3\pi/2$ rad. Nyatakan sudut setara dalam selang utama $(-\pi, \pi]$!

## 11. Jawaban dan Pembahasan

- **Jawaban Konseptual 1:** Partikel titik tidak memiliki arah hadap sehingga cukup ditentukan oleh 2 koordinat $(x, y)$. Benda tegar datar dapat bergeser sepanjang $x$ dan $y$ sekaligus berputar sebesar sudut $\theta$, sehingga membutuhkan 3 koordinat bebas $(x, y, \theta)$.
- **Jawaban Konseptual 2:** Saat $\omega = 0$, $\theta(t)$ tetap konstan di sepanjang $\Delta t$ sehingga $\cos\theta$ dan $\sin\theta$ tidak berubah dan langkah linear identik dengan integral eksaknya. Saat $\omega \ne 0$, arah gerak melengkung terus-menerus di dalam selang $\Delta t$, sementara Euler maju tetap melangkah lurus mengikuti arah awal $\theta_k$.
- **Jawaban Numerik 1:** Kelajuan $v = \sqrt{3^2 + (-4)^2} = 5.0$ `sim_unit/s`; posisi akhir $x = 1 + 6 = 7.0$ dan $y = 2 - 8 = -6.0$, yakni $(7.0, -6.0)$.
- **Jawaban Numerik 2:** Kurangi $2\pi$: $3\pi/2 - 2\pi = -\pi/2 \approx -1.570796$ rad.

## 12. Kesimpulan

Kinematika memodelkan evolusi posisi dan pose virtual 2D $(x, y, \theta)$ secara geometris melalui gerak beraturan dan pembaruan diskret Euler maju sambil menandai galat diskretisasi serta perbedaan mendasar terhadap dinamika fisik.
