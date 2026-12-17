# Simulasi Robot Virtual (Virtual Robot Simulation)

- **ID Konsep Kanonik:** `robotics.fundamentals.virtual-robot-simulation`
- **Versi Sumber Inggris:** `0.1.0` | **Skema:** `1.2.0` | **Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `robotics.fundamentals.kinematics`, `robotics.fundamentals.feedback-control`, `computer-science.algorithms.algorithm-design`

## 1. Tujuan Pembelajaran

1. Menjelaskan tujuan ilmiah simulasi robotika serta abstraksi model dari sistem nyata menjadi simulator diskret yang dapat dieksekusi.
2. Merepresentasikan dunia kisi 2D hingga (*finite grid world*), kondisi awal, keadaan token virtual, aksi simbolis, dan pengamatan virtual memakai **mesin keadaan hingga**.
3. Menerapkan fungsi transisi deterministik beserta penjaga batas lingkungan, penghindaran rintangan, dan **invarian simulasi**.
4. Memverifikasi lintasan, benturan batas/rintangan, penolakan aksi ilegal, dan reproduksibilitas deterministik secara luring dan terbatas.
5. Membedakan **verifikasi** kode dari **validasi** model serta menjelaskan kesenjangan *sim-to-real*.

## 2. Penjelasan Intuitif

Sebelum menguji gagasan pada mesin fisik yang mahal atau berisiko rusak, ilmuwan dan pelajar mengujinya di **dunia virtual** (`collins2021simulators`). Bayangkan papan kotak $5 \times 5$ berisi beberapa kotak terlarang (rintangan) dan bidak panah kecil. Di tiap ketukan diskret, bidak menerima satu aksi simbolis (`FORWARD`, `TURN_LEFT`, `TURN_RIGHT`, atau `WAIT`) dan berpindah mengikuti aturan yang 100% pasti serta selalu dapat diulang dengan hasil identik.

## 3. Definisi Istilah Penting

- **Abstraksi Model:** Penyederhanaan terencana untuk menonjolkan aturan inti transisi sambil mengesampingkan detail fisik sekunder (`zeigler2019simulation`).
- **Dunia Kisi Hingga (*Finite Grid World*):** Papan bilangan bulat $W \times H$ terbagi atas sel rintangan $\mathcal{O}$ dan sel bebas $\mathcal{F}$.
- **Mesin Keadaan Hingga (Otomata Hingga):** Model matematis 5-tupel $(Q, \Sigma, \delta, q_0, F)$ dengan himpunan keadaan hingga $Q$, alfabet aksi $\Sigma$, dan fungsi transisi deterministik $\delta: Q \times \Sigma \to Q$ (`sipser2012computation`, Def. 1.5).
- **Invarian Simulasi:** Syarat logika yang selalu benar di setiap langkah (token tetap di dalam papan dan tidak pernah menempati sel rintangan).
- **Reproduksibilitas Deterministik:** Masukan identik selalu menghasilkan lintasan identik bit-demi-bit.
- **Kesenjangan Sim-to-Real (*Reality Gap*):** Perbedaan antara simulasi ideal dan dunia fisik akibat gesekan, selip roda, derau sensor, dan keterlambatan nyata (`collins2021simulators`).

## 4. Analogi Sederhana

Bayangkan permainan papan strategi dengan aturan ketat: pion hanya boleh maju ke petak kosong di depannya atau berputar 90° di tempat. Jika pemain memerintahkan maju saat di depan ada tembok, pion tertahan di petak semula (benturan dicatat) tanpa keluar papan. Aturan ini persis sama dengan **fungsi transisi deterministik** $\delta(s_k, a_k)$.

## 5. Penjelasan Matematis

$$s_{k+1} = \delta(s_k, a_k), \qquad o_k = h(s_k), \qquad |Q_{\text{grid}}| = (W \cdot H - |\mathcal{O}|) \cdot 4, \qquad d_1(p, g) = |x - x_g| + |y - y_g|$$

## 6. Contoh Perhitungan Langkah demi Langkah

**Soal:** Pada kisi $5 \times 5$ kosong, token mulai di $s_0 = (0, 0, \text{E})$ dengan tujuan $g = (2, 1)$ dan urutan aksi `["FORWARD", "FORWARD", "TURN_LEFT", "FORWARD"]`. Telusuri keadaan tiap langkah dan hitung jarak Manhattan awal!

1. Jarak Manhattan awal: $d_1((0, 0), (2, 1)) = |0 - 2| + |0 - 1| = 3$ sel kisi.
2. Langkah 1 (`FORWARD`, hadap Timur): `(1, 0, 'E')`.
3. Langkah 2 (`FORWARD`, hadap Timur): `(2, 0, 'E')`.
4. Langkah 3 (`TURN_LEFT`, $\text{E} \to \text{N}$): `(2, 0, 'N')`.
5. Langkah 4 (`FORWARD`, hadap Utara): `(2, 1, 'N')` — tepat mencapai tujuan (`reached_goal = True`, `collision_count = 0`).

## 7. Contoh Simulasi Virtual

Di `examples.py` (dibatasi `MAX_GRID_DIM = 100`, `MAX_ACTIONS = 500`):
- `step_grid_robot([0, 2, "W"], "FORWARD", 5, 5)` tertahan dinding Barat: `next_state=[0, 2, "W"]`, `moved=False`, `collision=True`.
- `observe_grid_state([1, 1, "E"], 5, 5, obstacles=[[2, 1]], goal=[4, 4])` mengembalikan `front_blocked=True`, `at_goal=False`, `manhattan_to_goal=6`.
- `verify_simulation_determinism(...)` menjalankan simulasi dua kali independen dan memastikan hasil identik (`True`).

## 8. Kesalahan Pemahaman Umum

1. **Mengira lolos uji unit simulasi berarti siap diterapkan pada robot fisik:** Uji unit membuktikan **verifikasi** logika terhadap spesifikasi model, bukan **validasi** dunia nyata (`zeigler2019simulation`).
2. **Menyamakan benturan dinding dengan galat spesifikasi input:** Maju menabrak dinding adalah kejadian simulasi yang sah (`collision = True`), sedangkan perintah ilegal `"JUMP"` atau posisi awal di atas rintangan adalah masukan tak valid (`ValueError`).
3. **Mengira kisi 4-arah sama dengan ruang pose kontinu:** Gerak serong 30° atau selip roda tidak ada pada model kisi diskret ini.

## 9. Latihan Konseptual

1. Jelaskan perbedaan antara **verifikasi** dan **validasi** dalam pemodelan dan simulasi!
2. Mengapa invarian *"token tidak pernah menempati sel rintangan"* dijamin berlaku untuk seluruh langkah $k \ge 0$?

## 10. Latihan Numerik

1. Kisi $5 \times 5$ memiliki 2 sel rintangan dan 4 arah hadap (`N, E, S, W`). Berapa jumlah total keadaan bebas sah $|Q_{\text{grid}}|$?
2. Di manakah keadaan akhir dari `(2, 2, 'N')` setelah 4 kali `TURN_RIGHT`, dan berapa jarak Manhattan dari `(1, 1)` ke `(4, 4)`?

## 11. Jawaban dan Pembahasan

- **Jawaban Konseptual 1:** **Verifikasi** memastikan implementasi perangkat lunak sesuai persis dengan spesifikasi matematisnya; **validasi** menilai sejauh mana model tersebut mewakili perilaku sistem fisik nyata (`zeigler2019simulation`).
- **Jawaban Konseptual 2:** Pada basis $k = 0$, validasi masukan menolak posisi awal di dalam $\mathcal{O}$; pada setiap langkah induksi $k \to k + 1$, penjaga transisi hanya memindahkan posisi ke sel kandidat apabila sel berada di dalam batas dan bukan anggota $\mathcal{O}$.
- **Jawaban Numerik 1:** $|Q_{\text{grid}}| = (25 - 2) \times 4 = 92$ keadaan bebas.
- **Jawaban Numerik 2:** Empat kali `TURN_RIGHT` memutar $\text{N} \to \text{E} \to \text{S} \to \text{W} \to \text{N}$, kembali persis ke `(2, 2, 'N')`; jarak Manhattan $d_1((1, 1), (4, 4)) = |1 - 4| + |1 - 4| = 6$ sel kisi.

## 12. Kesimpulan

Simulasi robot virtual menyatukan seluruh konsep dasar robotika dalam kerangka mesin keadaan hingga yang deterministik, terverifikasi secara logis, reproduksibel, dan sadar terhadap kesenjangan dunia fisik.
