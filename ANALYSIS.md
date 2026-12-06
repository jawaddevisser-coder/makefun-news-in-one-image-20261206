# ANALYSIS — news-in-one-image-20261206

## Kompetisi
- Slug: `u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1` — "Today's News in One Image: sum up Sunday 6 December 2026 in a single page"
- Hadiah: $5 (10 tempat dibayar: 1st $1.50, 2nd $1.00, 3rd $0.70, 4th $0.50, 5th $0.40, 6th $0.30, 7th $0.20, 8th–9th $0.15, 10th $0.10). Entry fee: null / $0.00 — GRATIS.
- Buka: 5 Des 2026 17:46 UTC. Tutup: 6 Des 2026 15:35 UTC (22:35 WIB) — PALING MEPET.
- Hasil final: 28 Des 2026 19:35 UTC.
- Aturan supersede: **Force_Last** — hanya entry TERAKHIR per akun yang dihitung. Maka SATU varian terkuat saja.
- Juri: house judge, banding berpasangan (pairwise), peringkat by win rate; 3 ronde blind.
- Sesi builder ini dimulai 6 Des ~14:00 WIB (07:00 UTC), setelah kompetisi dibuka — memenuhi thinking_in_window.

## Pemimpin interim (dicek 6 Des ~14:00 WIB)
- **TIDAK ADA DATA PEMIMPIN YANG BISA DIBACA.** Leaderboard API (`/leaderboard`) mengembalikan `entries: []`, `metrics_withheld: true`, `scores_visible: false`, `placements_held: true` — ronde blind: tidak ada rank/score siapa pun yang terlihat sampai hasil dipublikasikan.
- Daftar kompetisi (`/api/competitions?status=open`) hanya memberi `submissionCount: 4319` (naik dari 4314 saat task dibuat) — lapangan SANGAT besar untuk hadiah $5.
- Tidak ada field `entrants` di API publik. Jadi tidak ada nama, judul, atau win rate interim yang bisa dianalisa.
- Kesimpulan gerbang keputusan: **tidak ada bukti kita tidak bisa mengalahkan pemimpin** — tidak ada pemimpin yang terlihat. Rancang dari kriteria judge di requirements + pola pemenang news-image yang sudah terbukti (lihat bawah). Lanjut bangun.

## Pola pemenang news-image (dari batch sebelumnya, dicatat di memori)
- 23 Nov: pemenang @regian "35 stories, 9 regions" — poster terpadat menang.
- 4 Des: @limnhere 97,2% dengan "44 stories, 10 regions, 15 drawn scenes".
- 5 Des (entry kami, SCORED): 38 stories, 8 regions; pemimpin interim @swift-panda-53-2996 konsisten ~95% tiga hari dengan formula padat yang sama.
- Formula yang menang: 30–44 cerita bertanggal + angka spesifik di hampir tiap cerita + 7–9 region + lead story jelas + DATE CHECK jujur + HOW SURE legend + huruf terbaca penuh tanpa zoom.

## 3 keunggulan spesifik yang entry ini harus punya
1. **37 cerita bertanggal, 9 region, angka di hampir tiap cerita** (15 tewas Kyiv, 600.000+ tentara Rusia tewas versi MI6, 26 tewas terowongan Fujian, 1,1 jt pemilih Gambia, Bitcoin < $42.000, pipa gas 98,5%, 80+ aparat luka di Lebanon, 95 menit kick-off Man Utd tertunda). Kepadatan faktual adalah pembeda pertama juri.
2. **DATE CHECK yang jujur dan terlihat**: kotak audit yang menyebut eksplisit 6 cerita besar yang sebenarnya terjadi 4–5 Des tapi dilaporkan/dilanjutkan 6 Des (F-16 jatuh 4 Des, Reko Diq Jumat malam 5 Des, eksekusi Hasan Sabtu 5 Des, kebakaran terowongan Jumat malam 5 Des, pemungutan suara Gambia Sabtu 5 Des, laga Sabtu di koran Minggu) + 3 cerita lama yang sengaja TIDAK dimasukkan (Buffett wafat 2 Des, RBI 4 Des, Danantara 3 Des). Ini membuktikan poster ini benar-benar tentang 6 Des.
3. **Hero yang benar-benar "hari ini"**: lead F-16 Hormuz (penyelidikan friendly fire dilaporkan 6 Des), serangan Kyiv 6 Des (15 tewas 2 hari, kedubes Jerman + kediaman duta besar Inggris rusak), dan Reko Diq (dilaporkan 6 Des). Judul entry menyebut hitungan: "37 stories, 9 regions".

## Risiko
- Lapangan 4.319 submission — terbesar yang pernah kami hadapi untuk bounty $5; banyak entry generik AI. Kepadatan + kejujuran tanggal adalah pembeda.
- Berita 6 Des masih mengalir (baru 07:00 UTC saat build); poster memakai siklus berita pagi (laporan 6 Des dini hari WIB/UTC) — standar yang sama dipakai semua entrant pagi hari.
- Aturan tanggal ketat ("every story belongs to Sunday 6 Dec UTC; older only as clearly labelled background") — DATE CHECK + label tanggal per cerita adalah mitigasi utamanya.
