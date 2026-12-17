# Sistem Koordinat (Coordinate Systems)

- **ID Konsep Kanonik:** `robotics.fundamentals.coordinate-systems`
- **Versi Sumber Inggris:** `0.1.0` | **Skema:** `1.2.0` | **Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `math.geometry.vectors-2d`, `math.trigonometry.right-triangles`

## 1. Tujuan Pembelajaran

1. Menjelaskan pengertian sistem koordinat Kartesius 2D, titik asal (*origin*), kerangka acuan (*reference frame*), koordinat lokal, dan koordinat global.
2. Mengonversi sudut antara derajat dan radian secara tepat serta menerapkan konvensi sudut positif berlawanan arah jarum jam (*counterclockwise*, CCW).
3. Menyusun dan menerapkan matriks rotasi 2D serta transformasi benda tegar lokal-ke-global beserta transformasi inversnya.
4. Membedakan transformasi **aktif** dan **pasif**, menyusun komposisi transformasi, serta membuktikan kekekalan jarak Euclidean.
5. Menganalisis kasus batas (rotasi nol, rotasi penuh, sudut negatif, titik berimpit) serta batas presisi bilangan titik mengambang (*floating-point*).

## 2. Penjelasan Intuitif

Bayangkan sebuah robot virtual berbentuk panah bergerak di atas lantai datar. Jika seseorang mengatakan *"ada penanda 2 langkah tepat di depan robot"*, kita belum bisa menentukan lokasinya di peta ruangan sebelum tahu dua hal: **di mana robot berdiri** dan **ke arah mana robot menghadap**.

Sistem koordinat menyelesaikan hal ini lewat dua sudut pandang: **kerangka global $\{G\}$** sebagai peta ruangan yang diam dengan titik asal $(0, 0)$ (sumbu $+x_G$ ke Timur/kanan, $+y_G$ ke Utara/atas), dan **kerangka lokal $\{L\}$** yang menempel pada robot virtual, ikut bergeser (*translasi*) dan ikut berputar (*rotasi*).

## 3. Definisi Istilah Penting

- **Sistem Koordinat Kartesius 2D:** Sistem penandaan posisi pada bidang datar memakai dua sumbu tegak lurus ($x$ dan $y$) yang bertemu di titik asal $(0, 0)$.
- **Kerangka Acuan (*Reference Frame*):** Gabungan titik asal dan pasangan sumbu satuan saling tegak lurus untuk mengukur posisi dan orientasi (`lynch2017modern`).
- **Vektor Posisi ($\mathbf{p}$):** Pasangan terurut $(x, y)^T$ dari titik asal menuju titik target.
- **Radian (`rad`):** Satuan turunan koheren SI untuk sudut bidang; satu putaran penuh bernilai $2\pi$ rad = 360° (`bipm2026si`).
- **Matriks Rotasi 2D ($R(\theta)$):** Matriks ortogonal $2 \times 2$ ($R^T R = I_2$, $\det R = +1$) yang memutar vektor tanpa mengubah panjangnya (`strang2023linear`).
- **Invarian Matematis:** Besaran yang nilainya tidak berubah oleh transformasi tegar, seperti jarak Euclidean antar dua titik.

## 4. Analogi Sederhana

Bayangkan meja belajar sebagai **kerangka global $\{G\}$** dan sebuah buku catatan di atas meja sebagai **kerangka lokal $\{L\}$**. Jika Anda menggambar dua titik berjarak 5 cm di halaman buku lalu menggeser dan memutar buku itu: koordinat global kedua titik terhadap ujung meja berubah, koordinat lokal terhadap sudut buku tetap sama, dan jarak antar kedua titik tetap persis **5 cm** (**invarian jarak**).

## 5. Penjelasan Matematis

$$\theta_{\text{rad}} = \theta_{\text{deg}} \cdot \frac{\pi}{180}, \qquad R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \qquad R(\theta)\mathbf{p} = \begin{bmatrix} x\cos\theta - y\sin\theta \\ x\sin\theta + y\cos\theta \end{bmatrix}$$

- **Transformasi aktif** (kerangka diam, titik diputar CCW $+\theta$): $\mathbf{p}' = R(\theta)\mathbf{p}$.
- **Transformasi pasif** (titik diam, sumbu kerangka diputar CCW $+\theta$): $\mathbf{p}_{\text{baru}} = R(\theta)^T\mathbf{p} = R(-\theta)\mathbf{p}$ (`craig2018robotics`).
- **Lokal ke global dan inversnya:** Jika asal $\{L\}$ berada di $\mathbf{t} = (t_x, t_y)^T$ dengan sudut $+\theta$, maka $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$ dan $\mathbf{p}_L = R(\theta)^T(\mathbf{p}_G - \mathbf{t})$.
- **Komposisi $T_{AC} = T_{AB}T_{BC}$:** $\mathbf{t}_{AC} = R(\theta_{AB})\mathbf{t}_{BC} + \mathbf{t}_{AB}$ dan $\theta_{AC} = \theta_{AB} + \theta_{BC}$ (tidak komutatif secara umum).

## 6. Contoh Perhitungan Langkah demi Langkah

**Soal:** Sebuah kerangka lokal $\{L\}$ berada di titik asal global $\mathbf{t} = (3, 4)$ `sim_unit` dengan orientasi $\theta = +90°$ ($\pi/2$ rad, menghadap Utara). Titik target lokal berada di $\mathbf{p}_L = (2, 0)$. Hitung koordinat globalnya lalu buktikan transformasi invers mengembalikan koordinat semula!

1. **Konversi sudut:** $\theta = 90° \times \pi/180° = \pi/2$ rad, sehingga $\cos(\pi/2) = 0$ dan $\sin(\pi/2) = 1$.
2. **Matriks rotasi:** $R(\pi/2) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.
3. **Transformasi lokal ke global:** $\mathbf{p}_G = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 2 \\ 0 \end{bmatrix} + \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 0 \\ 2 \end{bmatrix} + \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 3 \\ 6 \end{bmatrix}$.
4. **Transformasi invers (global ke lokal):** $\mathbf{p}_L = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}\left(\begin{bmatrix} 3 \\ 6 \end{bmatrix} - \begin{bmatrix} 3 \\ 4 \end{bmatrix}\right) = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ 2 \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$.

Koordinat lokal $(2, 0)$ pulih persis!

## 7. Contoh Simulasi Virtual

Pada `examples.py`, fungsi murni Python 3 memodelkan transformasi virtual secara deterministik:
- `local_to_global_2d([2.0, 0.0], [3.0, 4.0], math.pi / 2)` mengembalikan `[3.0, 6.0]` (dengan residu binary64 $\cos(\pi/2) \approx 6.12 \times 10^{-17}$ di dalam toleransi 10⁻¹²).
- `rotate_point_2d([1.0, 0.0], math.pi / 2, mode="active")` menghasilkan `[0.0, 1.0]`, sedangkan `mode="passive"` menghasilkan `[0.0, -1.0]`.
- `compose_transforms_2d([1.0, 0.0], math.pi / 2, [2.0, 0.0], math.pi / 2)` menghasilkan asal `[1.0, 2.0]` dan sudut $\pi$ rad.

## 8. Kesalahan Pemahaman Umum

1. **Memasukkan derajat langsung ke fungsi trigonometri komputer:** `math.cos` dan `math.sin` di Python wajib menerima **radian**, bukan derajat.
2. **Menukar tanda rotasi aktif dan pasif:** Memutar sumbu kerangka $+90°$ membuat titik diam $(1, 0)$ tampak berada di $(0, -1)$, bukan $(0, 1)$.
3. **Mengira invers translasi cukup mengganti $+\mathbf{t}$ menjadi $-\mathbf{t}$ tanpa memutar:** Pengurangan $\mathbf{t}$ wajib dilakukan *sebelum* perkalian dengan $R^T$.
4. **Membandingkan `float` dengan `== 0.0`:** Karena $\pi$ tak dapat ditulis eksak dalam biner (`ieee2019floating`), gunakan toleransi numerik seperti 10⁻¹².

## 9. Latihan Konseptual

1. Mengapa determinan matriks rotasi murni 2D harus bernilai $+1$ dan bukan $-1$? Apa arti geometris jika $\det(Q) = -1$?
2. Jelaskan mengapa komposisi dua rotasi murni di bidang 2D bersifat komutatif, sedangkan komposisi translasi dan rotasi tidak komutatif!

## 10. Latihan Numerik

1. Kerangka lokal $\{L\}$ berpusat di $\mathbf{t} = (1, -2)$ `sim_unit` dengan sudut rotasi $+90°$. Tentukan koordinat global untuk titik lokal $\mathbf{p}_L = (3, 4)$ serta hitung jarak titik tersebut dari asal lokal $(1, -2)$!
2. Titik $\mathbf{p} = (0, 5)$ diputar secara aktif sebesar $-90°$ (searah jarum jam). Hitung koordinat barunya!

## 11. Jawaban dan Pembahasan

- **Jawaban Konseptual 1:** Nilai $\det(R) = +1$ menjaga orientasi tangan kanan tanpa membalik benda; jika $\det(Q) = -1$, transformasi mengandung pencerminan (*reflection*) yang tidak dapat dilakukan oleh gerak tegar di bidang 2D.
- **Jawaban Konseptual 2:** Untuk rotasi murni 2D, $R(\alpha)R(\beta) = R(\alpha + \beta) = R(\beta)R(\alpha)$ karena penjumlahan sudut komutatif. Saat translasi terlibat, rotasi pertama ikut memutar vektor translasi kedua ($R(\theta_{AB})\mathbf{t}_{BC}$), sehingga menukar urutan mengubah hasil akhir.
- **Jawaban Numerik 1:** Dengan $R(\pi/2) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, $\mathbf{p}_G = (-4, 3) + (1, -2) = (-3, 1)$. Jarak dari $(1, -2)$ ke $(-3, 1)$ ialah $\sqrt{(-4)^2 + 3^2} = 5.0$ `sim_unit`, tepat sama dengan panjang lokal $\sqrt{3^2 + 4^2} = 5.0$.
- **Jawaban Numerik 2:** $\cos(-\pi/2) = 0$ dan $\sin(-\pi/2) = -1$, maka $x' = 0 - 5(-1) = 5$ dan $y' = 0 + 0 = 0$, sehingga $\mathbf{p}' = (5, 0)$.

## 12. Kesimpulan

Sistem koordinat Kartesius 2D, matriks rotasi ortogonal $R(\theta) \in \mathrm{SO}(2)$, dan transformasi benda tegar $\mathbf{p}_G = R(\theta)\mathbf{p}_L + \mathbf{t}$ membangun bahasa spasial yang konsisten dan teruji, menyiapkan dasar kuat untuk kinematika, sensor virtual, dan simulasi robot virtual.
