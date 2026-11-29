# ORBIS Feed Intelligence: Laporan Riset 2026-11-29 (sesi uji)

## Kemampuan sesi ini

- Browser login: tidak ada. Sesi ini berjalan di container cloud tanpa Claude in Chrome atau browser bawaan yang login.
- Akses Instagram: tidak ada. Proxy jaringan menolak `www.instagram.com` (403), dan WebFetch gagal (`ENOTFOUND`).
- Screenshot: tidak tersedia untuk Instagram.
- Vision dan PDF: tersedia dan sudah diuji (`pdftoppm` lalu membaca PNG).
- Web search: tersedia. Hasilnya hanya halaman profil dan artikel, bukan isi slide.
- Penyimpanan: JSON lokal lewat `scripts/ofi.py`, sudah diuji.

## PART A: Executive Summary

- Tanggal riset: 2026-11-29.
- Metode: riset terarah, terbatas pada penemuan akun lewat web search. Pipeline analisis diuji dengan carousel uji buatan (lihat Part B).
- Carousel Instagram diamati: **0**. Dianalisis mendalam: **0**.
- Akun ditemukan sebagai *lead*: 12. Isi carousel mereka belum dibaca.
- Target 15-20 sampel, 5-10 analisis, dan 5 akun: **tidak tercapai**, karena Instagram tidak bisa diakses dari lingkungan ini.
- Keterbatasan: tidak ada pengamatan feed, tidak ada metrik, dan tidak ada teks slide nyata. Angka pengikut di bawah berasal dari cuplikan mesin pencari dan mungkin sudah usang.

Akun yang ditemukan (lead, belum diverifikasi sebagai pembuat carousel):

| Akun | Tipe penerbit | Kategori | Sumber |
|---|---|---|---|
| @isds.indonesia | edu_community | A, H | [instagram.com/isds.indonesia](https://www.instagram.com/isds.indonesia/) |
| @geopolitical.guy | independent_creator | A | [instagram.com/geopolitical.guy](https://www.instagram.com/geopolitical.guy/) |
| @insidegeopolitics | independent_creator | A | [instagram.com/insidegeopolitics](https://www.instagram.com/insidegeopolitics/) |
| @thegeopolitics | commentary | A, H | [instagram.com/thegeopolitics](https://www.instagram.com/thegeopolitics/) |
| @faktualindonesia | id_media | C, B | [instagram.com/faktualindonesia](https://www.instagram.com/faktualindonesia/) |
| @hi.unpad | academic | A | [instagram.com/hi.unpad](https://www.instagram.com/hi.unpad/) |
| @hi.unpar | academic | A | [instagram.com/hi.unpar](https://www.instagram.com/hi.unpar/) |
| @intrelationsuii | academic | A | [instagram.com/intrelationsuii](https://www.instagram.com/intrelationsuii/) |
| @hi_unhas | academic | A | [instagram.com/hi_unhas](https://www.instagram.com/hi_unhas/) |
| @indonesiabaik.id | government | C, D | disebut dalam [eprints.upj.ac.id](https://eprints.upj.ac.id/id/eprint/11441/11/11.%20BAB%20IV.pdf) sebagai pengguna carousel |
| What Is Up Indonesia (WIUI) | independent_creator | C, F | [medium.com/the-equator](https://medium.com/the-equator/socio-political-news-from-and-for-the-young-generation-e2fbf9f6aa6f) |
| CNBC Indonesia | id_media | B | [hypeauditor.com](https://hypeauditor.com/top-instagram-finance-economics-indonesia/) |

Konteks audiens: [Reuters Institute](https://reutersinstitute.politics.ox.ac.uk/news-creators-influencers/2025/Indonesia) mencatat anak muda Indonesia lebih tertarik pada kreator individu daripada merek berita besar. [Databoks/Katadata](https://databoks.katadata.co.id/en/technology-telecommunications/statistics/7374885aba94635/social-media-used-by-young-people-to-access-political-information) melaporkan Instagram sebagai media sosial yang paling banyak dipakai anak muda untuk informasi politik. Keduanya adalah klaim dari sumber tersebut dan belum dicek ulang di sesi ini.

## PART B: Top Five Carousel Analyses

Tidak ada carousel Instagram nyata yang bisa dianalisis. Contoh di bawah adalah **carousel uji buatan** (3 slide, PDF). Contoh ini hanya membuktikan alur baca, skor, dan penyimpanan. Ini bukan temuan riset.

### 1. @test_fixture: Nikel Indonesia dan baterai EV (UJI)
- Sumber: PDF uji, id `manual:a49bdf0095f4` | Slide: 3 | Metrik: tidak ada
- Hook: "Kenapa nikel Indonesia diperebutkan?" (tipe: question)
- Alur: slide 1 pertanyaan; slide 2 klaim "1 dari 2 baterai EV butuh nikel"; slide 3 "Apa artinya buat kamu?" tanpa jawaban.
- Visual: teks sans tebal di latar biru tua, terbaca, tanpa gambar atau hierarki kedua.
- Skor editorial (estimasi): **4.4/10**

| Dimensi | Skor | Alasan |
|---|---|---|
| Hook | 7 | Pertanyaan jelas dan terkait Indonesia, tapi tanpa ketegangan atau angka. |
| Storytelling | 3 | Slide 3 bertanya tetapi tidak menjawab. Tidak ada payoff. |
| Arsitektur informasi | 4 | Klaim slide 2 tanpa sumber. |
| Visual | 4 | Terbaca, tetapi tanpa visual pendukung. |
| Nilai edukasi | 3 | Pembaca tidak belajar mekanisme apa pun. |
| Potensi engagement | 5 | Topik relevan. Pertanyaan penutup bisa memancing komentar. |

- Cek fakta: "1 dari 2 baterai EV butuh nikel" belum terverifikasi.
- Pelajaran: pertanyaan di slide 1 harus terjawab sebelum slide terakhir. Setiap angka butuh sumber.

## PART C: Editorial Pattern Discovery

Belum ada temuan. `hook_library.json` hanya berisi 1 contoh uji dengan evidence `single_example`. Satu contoh tidak membuktikan pola. Pola baru bisa dilaporkan setelah ada minimal 3 post dari 2 akun.

## PART D: ORBIS Content Opportunities

Semua ide di bawah **belum didukung riset carousel**. Ide-ide ini disusun dari identitas ORBIS saja. Skor adalah estimasi editorial untuk konsep, bukan prediksi performa. Fakta di setiap ide masih harus dicek.

1. **"Nikel kita, baterai siapa?"**
   - Sudut: hilirisasi nikel dan siapa yang menangkap nilainya.
   - Penting karena: menyangkut industri, lingkungan, dan lapangan kerja.
   - Audiens: mahasiswa dan pekerja muda.
   - Hook: "Indonesia punya cadangan nikel terbesar di dunia. Kenapa kita belum jadi raja baterai?"
   - Alur: hook, rantai nilai, siapa investornya, dampak ke daerah tambang, trade-off, posisi Indonesia, pertanyaan diskusi.
   - Fakta dicek: cadangan dan produksi, nilai ekspor sebelum dan sesudah larangan bijih, kepemilikan smelter.
   - Sumber: USGS, BPS, ESDM, IEA.
   - Visual: peta rantai pasok.
   - Diskusi: "Hilirisasi untung buat siapa?"
   - Skor: 8.3.
2. **"Natuna bukan sekadar peta"**
   - Sudut: sengketa klaim di Laut Natuna Utara dari kacamata nelayan.
   - Penting karena: menyangkut kedaulatan dan mata pencaharian.
   - Audiens: umum.
   - Hook: "Kenapa kapal asing berani masuk perairan kita?"
   - Alur: insiden, peta klaim, hukum laut (UNCLOS), respons RI, dampak ke nelayan, pertanyaan.
   - Fakta dicek: putusan arbitrase 2016, data insiden.
   - Sumber: Kemlu, Bakamla, teks UNCLOS.
   - Visual: peta berlapis.
   - Diskusi: "Diplomasi atau kekuatan?"
   - Skor: 8.0.
3. **"Indonesia masuk BRICS: lalu apa?"**
   - Sudut: memisahkan simbol dan dampak nyata.
   - Audiens: pekerja muda.
   - Hook: "Satu keputusan diplomatik. Apa yang berubah buat dompetmu?"
   - Alur: apa itu BRICS, alasan RI bergabung, apa yang berubah dan tidak, risiko, pertanyaan.
   - Fakta dicek: tanggal keanggotaan, perdagangan dengan anggota BRICS.
   - Sumber: Kemlu, BPS, dokumen resmi BRICS.
   - Visual: perbandingan sebelum dan sesudah.
   - Diskusi: "Bebas aktif masih relevan?"
   - Skor: 7.8.
4. **"Tarif di Washington, PHK di Jawa Barat?"**
   - Sudut: rantai dampak kebijakan dagang AS ke industri padat karya.
   - Audiens: pekerja dan UMKM.
   - Hook: format consequence.
   - Alur: kebijakan, sektor ekspor terdampak, rantai ke pabrik, respons pemerintah, pertanyaan.
   - Fakta dicek: tarif yang berlaku, nilai ekspor tekstil dan alas kaki ke AS.
   - Sumber: USTR, BPS, Kemendag.
   - Visual: diagram rantai.
   - Diskusi: "Siapa yang harus menanggung?"
   - Skor: 7.9.
5. **"Kenapa ASEAN lambat soal Myanmar?"**
   - Sudut: prinsip non-intervensi lawan krisis kemanusiaan.
   - Audiens: mahasiswa HI.
   - Hook: format contrarian.
   - Alur: krisis, Konsensus Lima Poin, prinsip ASEAN, peran Indonesia, pilihan ke depan.
   - Fakta dicek: isi konsensus, data pengungsi.
   - Sumber: ASEAN Secretariat, UNHCR.
   - Visual: linimasa.
   - Diskusi: "Non-intervensi perlu direvisi?"
   - Skor: 7.4.
6. **"Batam vs Johor: perebutan pusat data"**
   - Sudut: siapa yang dapat investasi AI dan apa ongkosnya (listrik, air).
   - Audiens: pekerja teknologi.
   - Hook: format comparison.
   - Alur: tren pusat data, keunggulan tiap lokasi, kebutuhan energi, kebijakan, pertanyaan.
   - Fakta dicek: kapasitas MW dan investasi yang diumumkan.
   - Sumber: BKPM, laporan industri, media kredibel.
   - Visual: peta dan ikon.
   - Diskusi: "Untung atau beban?"
   - Skor: 7.6.
7. **"Cara membaca anggaran program raksasa"**
   - Sudut: literasi anggaran lewat program Makan Bergizi Gratis.
   - Audiens: umum.
   - Hook: format question.
   - Alur: besaran anggaran, perbandingan dengan pos lain, cara mengawasi, sumber data terbuka.
   - Fakta dicek: pagu APBN dan realisasi.
   - Sumber: Kemenkeu, BGN, laporan BPK.
   - Visual: grafik batang sederhana.
   - Diskusi: "Indikator sukses apa yang adil?"
   - Skor: 7.7.
8. **"Bonus demografi: peluang atau jebakan?"**
   - Sudut: lapangan kerja anak muda.
   - Audiens: Gen Z.
   - Hook: format problem.
   - Alur: definisi, data pengangguran muda, sektor penyerap, kebijakan, pertanyaan.
   - Fakta dicek: TPT usia muda.
   - Sumber: BPS Sakernas, Bappenas.
   - Visual: piramida penduduk.
   - Diskusi: "Apa yang kamu butuhkan dari negara?"
   - Skor: 7.5.
9. **"Cuaca di Pasifik, harga beras di pasar"**
   - Sudut: iklim, pangan, dan impor.
   - Audiens: ibu rumah tangga dan pekerja.
   - Hook: format hidden link.
   - Alur: El Niño, produksi, impor, harga, kebijakan cadangan, pertanyaan.
   - Fakta dicek: produksi dan impor beras.
   - Sumber: BPS, Bapanas, BMKG.
   - Visual: alur sebab-akibat.
   - Diskusi: "Swasembada itu realistis?"
   - Skor: 7.6.
10. **"IKN: apa kata datanya?"**
    - Sudut: progres dan investasi, dibedakan dari klaim politik.
    - Audiens: umum.
    - Hook: format myth versus reality.
    - Alur: target, realisasi, sumber dana, pertanyaan terbuka, cara mengecek sendiri.
    - Fakta dicek: realisasi investasi dan anggaran.
    - Sumber: Otorita IKN, Kemenkeu, BPK.
    - Visual: tabel klaim dan data.
    - Diskusi: "Indikator apa yang kamu tunggu?"
    - Skor: 7.2.

## PART E: ORBIS Content Creation Brief

Lihat `sample-brief.md` (ide #1).

## PART F: Research History

- Ini sesi pertama, jadi belum ada pembanding.
- Database uji berisi 1 post buatan, 1 akun uji, dan 1 tipe hook (`question`, single example).
- Langkah berikutnya: jalankan `/orbis-research` di Claude desktop atau Chrome dengan Instagram yang sudah login. Alternatifnya, kirim URL, screenshot, atau PDF carousel dari akun di tabel Part A.
