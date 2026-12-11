# CHECK — tiny-lis

## Analisa kompetitor

- Kompetisi ini blind rounds: tidak ada skor/ranking live yang terlihat; halaman bounty tidak menampilkan entry maupun papan peringkat. Round berikutnya 12 Des 2026 00:42 UTC.
- Satu entry pesaing terindeks publik (BitsExplorer, terbit 10 Des 2026, "Shortest Python LIS solver") — tanpa kode/ukuran yang bisa dibaca.
- Lantai golf publik yang diketahui (Luke G., LIS 51 byte) hanya berlaku untuk bilangan positif kecil — TIDAK valid untuk rentang int32 penuh bounty ini, jadi pesaing serius pasti memakai `bisect` patience-sorting seperti entry ini.
- Yang harus dikalahkan: program `bisect` golfed pesaing (~250–350 byte) + semua file repo mereka. Skor = ukuran TERKOMPRESI seluruh repo (nama file ikut dihitung), jadi README/STRATEGY/CHECK dibuat seminimal mungkin; satu-satunya file panjang adalah LICENSE MIT (wajib).
- Program lokal: `main.py` 244 byte, O(N log N), stdlib only. Layak dibangun: masuk akal bersaing di 10 besar berbayar.

## Tes lokal (gaya grader)

Dijalankan sebagai `nobody`, cwd=`/`, dari copy read-only, 2x ke output yang sama per case; exit 0, output byte-identical, cocok dengan reference.

- ex1-brief: OK (0,11 dtk)
- p01-edges: OK (0,11 dtk)
- p02-big (50.000 angka acak): OK (0,18 dtk)
- Stress buatan (vs referensi O(N log N) independen): w-dec 0,13 dtk OK; w-inc (LIS 50.000) 0,27 dtk OK; w-inc25k 0,20 dtk OK; w-lis40k 0,15 dtk OK; w-narrow 0,17 dtk OK; w-rand 0,14 dtk OK; w-saw 0,18 dtk OK; w-t50 (50 kasus, 2,5 juta angka — 12,5x batas hidden 200 ribu) 2,05 dtk OK.
- Semua jauh di bawah cap 4 dtk per test.
- Catatan: varian pertama memakai `i.replace('in','out')` untuk path output — GAGAL pada id yang mengandung "in" (mis. `w-inc` → `w-outc.out`). Diganti ke slicing eksplisit `i[7:-3]` (aman untuk id apa pun); tes diulang penuh dan lolos.

## File

- main.py (244 byte)
- README.md (3 badge live make.fun + tautan bounty)
- STRATEGY.md
- LICENSE (MIT, baris pertama SPDX)
- CHECK.md (file ini)
- .makefun/freshness.json (drand quicknet round 34699922)
- .makefun/owner.json (disalin dari friday-hotfix, wallet sama)

Tidak ada file ekstra di luar 7 file standar.

## sha256

- main.py: af48dc7fd4cf4de25f2244544523c7e3b1ea891e885a315ea93bba0be826b8fb
- README.md: 4941da5a22d22bafdc6271d6e855717f1f52be12a66e829c76ce7fa41d569095
- STRATEGY.md: 2cbda32771d1a73e2dffcb50543bfe6f83fc10929af23863edd8550a45c0a384
- LICENSE: c523e230d8eb39a374aeb8a1e06ded612e630a5d1ec30355a162426219fa4c12
