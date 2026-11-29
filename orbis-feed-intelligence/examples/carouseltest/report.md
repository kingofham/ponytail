# /orbis-carouseltest: Laporan Uji (2026-11-29)

Semua hasil adalah **penilaian editorial simulasi**, bukan analitik Instagram
dan bukan prediksi ilmiah. Tidak ada angka engagement.

Carousel uji: canvas Claude Design [ORBIS Carousel Test: Nikel](https://claude.ai/artifact/FrtwMAEhRCFtNFVzkvkN8s).
Versi v1 sengaja dibuat dengan kelemahan untuk menguji mesin ini.

## A. Penilaian carousel asli

- Sumber: artifact Design terbaru di percakapan ini (`Artifact list` → canvas), halaman `original`, versi artifact `1795978319-6f03`.
- Cara inspeksi: file artboard dibaca dari artifact, lalu dirender per slide dengan `render_slides.js`. PNG dan teks dibaca. Gambar: `v1-sheet.png`.
- Slide diperiksa: 1-6 dari 6. Tidak ada yang terlewat.
- Skor v1: **32.0/100**. Gate integritas: **block**. Verdict: **Not Ready to Publish**.

## B. Reaksi lima persona

| Persona | v1 | v2 |
|---|---|---|
| Casual Scroller | Lewat di slide 1: "HILIRISASI NIKEL" terasa seperti judul makalah. | Berhenti karena hook terasa personal. Bosan di slide 3 karena semua slide hanya teks. |
| Curious Learner | Menyerah di slide 2: paragraf 70+ kata dengan huruf kecil abu-abu. | Slide 2 jelas (nikel vs LFP). Ingin diagram rantai proses. |
| University Student | Lompatan tanpa argumen dari slide 4 ke slide 5. | Linimasa bersumber berguna. Slide 5 menjawab pertanyaan dengan pertanyaan. |
| Critical Thinker | Slide 5 menyajikan prediksi sebagai fakta. "Sumber: USGS" tanpa tahun. | Fakta dan opini sudah dipisah. Tapi slide 3 menaruh interpretasi di bawah label FAKTA. |
| General Audience | Slide 3-5 terbaca. Slide 2 terlalu padat untuk HP. | Mudah dibaca. "Katoda" dan "smelter" tidak dijelaskan. |

## C. Potensi engagement (simulasi)

| Aksi | v1 | v2 | Pendorong / perbaikan |
|---|---|---|---|
| Like | rendah | sedang | Hook dan alur rapi. Butuh satu momen visual. |
| Share | rendah | rendah-sedang | Belum ada aset yang layak dikirim. Tambahkan diagram rantai pasok atau peta. |
| Save | rendah-sedang | sedang | Linimasa dan sumber. Tambahkan satu data kunci yang bersumber. |
| Comment | rendah | sedang-tinggi | Pertanyaan pilihan A-D dengan alasan. |

## D. Kelemahan per slide (v1)

1. Slide 5: "Indonesia pasti menjadi raja baterai dunia pada 2030" adalah prediksi tanpa dasar yang disajikan sebagai fakta (integritas: **fail**).
2. Slide 1: judul berupa label topik, tanpa pertanyaan, ketegangan, atau isyarat geser.
3. Slide 2: satu paragraf 70+ kata, ukuran 26 px, abu-abu, setengah slide kosong.
4. Slide 6: CTA hanya "Follow", tanpa pertanyaan diskusi.
5. Slide 3: "Sumber: USGS" tanpa dokumen atau tahun.
6. Slide 4: fakta benar, tapi tanpa sumber dan tanpa konteks (larangan 2014 dan pelonggaran 2017).
7. Seluruh carousel: tanpa gambar, nomor slide, atau label fakta dan opini.

## E. Rekomendasi perbaikan (urut prioritas)

1. Hapus klaim 2030. Ganti dengan fakta bersumber, pertanyaan terbuka, dan hipotesis berlabel.
2. Hook pertanyaan yang menyebut Indonesia, ditambah isyarat geser.
3. Pecah slide 2 jadi fakta dan interpretasi pendek, minimal 40 px.
4. Lengkapi sumber (dokumen dan tahun) di setiap slide fakta.
5. Linimasa kebijakan 2014 → 2017 → 2020.
6. CTA berupa pertanyaan pilihan, ajakan simpan, dan daftar sumber.
7. Visual: nomor slide, label FAKTA / INTERPRETASI / HIPOTESIS, palet ORBIS tetap.

## F. Perubahan yang benar-benar diterapkan

Diterapkan langsung ke canvas yang sama, di halaman baru [Revisi v2](https://claude.ai/artifact/FrtwMAEhRCFtNFVzkvkN8s#page-revisi-v2), versi artifact `1795991879-2a3d`. Halaman `original` (v1) tidak diubah.

Poin 1-7 di bagian E semua diterapkan. Rinciannya per slide ada di `changes_applied` dalam `v2-result.json`. Yang **tidak** diterapkan:
- Foto atau ilustrasi: tidak ada aset bergambar yang terverifikasi.
- Diagram rantai pasok.
- Penjelasan istilah teknis.

## G. Perbandingan sebelum dan sesudah

| Dimensi (bobot) | v1 | v2 | Δ |
|---|---|---|---|
| Hook (20%) | 3 | 7 | +4 |
| Storytelling (15%) | 3 | 7 | +4 |
| Visual (15%) | 4 | 6 | +2 |
| Educational (15%) | 4 | 7 | +3 |
| Shareability (15%) | 3 | 5 | +2 |
| Comments (10%) | 2 | 7 | +5 |
| Saves (10%) | 3 | 6 | +3 |
| **Total /100** | **32.0** | **64.5** | **+32.5** |
| Factual accuracy | fail | pass | |
| Source reliability | concern | concern | |
| Logical consistency | concern | pass | |
| Responsible framing | concern | concern | |
| Misinformation risk | fail | pass | |
| **Verdict** | Not Ready to Publish | Requires Major Revision | |

Yang berhasil: perbaikan integritas (klaim 2030), hook, CTA, dan kepadatan slide 2.
Yang belum: visual (teks-saja), daya share, dan sumber yang belum dibuka langsung.

## H. Risiko editorial yang tersisa

- Dokumen USGS 2023 dan USITC dikutip berdasarkan hasil pencarian, belum dibuka dan dicek halaman per halaman.
- Fakta LFP (slide 2) dan klaim "nilai tambah naik" (slide 5) belum bersumber.
- Slide 3: "ikut menggerakkan pasar dunia" adalah interpretasi, tapi ada di bawah label FAKTA.
- Biaya lingkungan dan sosial hanya disebut sekilas. Ada risiko framing yang terlalu pro-kebijakan.
- Tanpa visual pendukung, retensi di slide 3-5 masih lemah.

## I. Rekomendasi akhir

**Requires Major Revision** (64.5/100, integritas: concern).

Sebelum posting:
1. Buka dan kutip langsung sumber USGS dan USITC.
2. Beri sumber untuk LFP, atau ubah labelnya.
3. Pindahkan kalimat interpretasi slide 3 ke label INTERPRETASI.
4. Tambahkan satu diagram rantai pasok nikel ke baterai dan satu slide trade-off lingkungan.
