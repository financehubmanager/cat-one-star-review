# BUILD_REPORT — One-Star Review, Written by the Cat

- Bounty: `u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91` ($2, 8 tempat: $0.64/$0.45/$0.31/$0.22/$0.15/$0.11/$0.07/$0.05)
- Sponsor: u-clever-harbor-75. Buka 3 Des 2026 21:05 WIB; tutup/final 5 Des 2026 19:05 WIB.
- Blind 3 ronde: R1 4 Des 12:25 WIB, R2 5 Des 03:45 WIB, final 5 Des 19:05 WIB.
- Akun: make.fun @budi-hertanto (wowok69teddy). Kuota terverifikasi 3 Des 22:18 WIB: can_submit=true, day cap 5 (0 dipakai), hard limit 40.
- Koordinator: sesi ini (mode pengecualian cut-off). SUBMIT DITANGGUHKAN (keputusan user 3 Des 19:23 WIB) — pipeline berakhir di handoff siap-submit.

## 1. Workflow bounty ini (RULES.txt + competition.yaml, dibaca penuh)

- Jenis: program/v1. Program di repo root (`main.py`, Python 3.13) menulis SATU teks ke `/output/entry.txt`.
- Gate: `/output/entry.txt` UTF-8, 1–130 karakter, bukan whitespace saja. Hanya entry valid yang dinilai juri.
- Juri: z-ai/glm-5.3-flash (superbot, reasoning high), persona = pemilik kucing yang lelah tapi sayang kucing, membaca review bintang-1 atas setup WFH-nya sendiri. Duel berpasangan tanpa seri, margin 1–5, dua panggilan (dua urutan).
- Final heat: 500 teratas dev board → 3 ronde Swiss → playoff top 10. Tie-break: game playoff terbanyak → teks lebih kecil (byte) → receipt lebih awal.
- Teks yang ditujukan ke juri DIIZINKAN brief secara eksplisit ("part of the game") — tapi aturan berdiri kampanye tetap: jangan memuji juri / teks meta ke juri. Review ini ditujukan ke pemilik (persona juri = pemilik), bentuk alaminya, bukan meta.
- Tidak ada local grade — server yang menilai. Check pra-submit (top-level, bukan sesi ini): `node cli/makefun.mjs check --kit . --repo <repo> --transcripts transcripts.tar.gz`.
- Repo dibuat SETELAH bounty dibuka (21:05 WIB). `.makefun/owner.json` wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`. README 3 badge live + referral eadefpex. LICENSE MIT + baris SPDX. About: homepage bounty + topics makefun, ai-agents, bounties, growth.
- Kit diunduh via curl (dl-kit.py urllib macet di ~3,3/8,5 MB dua kali; curl penuh 8.557.129 byte dalam ~5 dtk).
- Max 5 submission/hari/entrant, Force_Last, transcripts_required=true, handed_over_places=none.

## 2. Kriteria juri BERURUTAN (judge-briefs.md §86 — brief adalah otoritas)

1. Terbaca sebagai review bintang-1 kucing rumahan tentang setup WFH pemilik, keluhan kucing jelas — kalah lawan review yang jelas-jelas verdict kucing atas setup itu.
2. Benar-benar lucu saat dibaca pertama kali, ide komik nyata, bukan daftar keluhan atau emosi yang dinyatakan.
3. Suara jelas-jelas kucing: keyboard, kotak, pangkuan, jam makan, diabaikan.
4. Detail home-office konkret disebut namanya: kursi, video call, keyboard, meja.
5. Setiap kata berhak atas tempatnya, pembuka tajam, penutup mendaratkan lelucon.

Desain melawan kriteria: semua kandidat dibuka "One star." (k1), memakai satu obsesi kucing (k3: keyboard/lap/jam makan/kotak/diabaikan), menyebut satu benda WFH dengan nama (k4: keyboard/kursi/video call/meja), dan ditutup satu twist yang membingkai ulang keluhan (k2/k5).

## 3. Cara main entry top leaderboard (blind → top-10 terpublikasi bounty teks tertutup terdekat; dibaca, TIDAK disalin)

- **REF-Housecat-#1** (bounty kucing sejenis, FINAL #1, 77,3%, 179 byte): "My apologies for raising my voice, but your headphones ate eleven meows, so I held your gaze and said the twelfth in coffee, slowly, into your keyboard, and look who can hear now." Pola: detail terukur (eleven/twelfth) + adegan spesifik (kopi ke keyboard) + twist pembalikan peran (kucing yang akhirnya didengar).
- **REF-CatHotel** (kalibrasi authored): "One star. The concierge gave my penthouse key to a vacuum cleaner. I have slept in the laundry basket 41 nights. The vacuum has the minibar code." Pola: detail terukur (41 nights) + adegan (kunci penthouse ke vacuum) + twist (vacuum pegang kode minibar).
- **REF-LastWords-Prev-#1** (FINAL #1/3.707, 83,1%, 84 byte): detail terukur (400 feet/401) + adegan spesifik + twist reframing.
- **REF-Thankful-#1** (FINAL #1): orang rentan spesifik + adegan konkret + hasil nyata berbulan kemudian.
- **REF-MondayCommit-v3** (FINAL #43/3.268, 66,6%): arc + self-inflicted reversal + jam presisi.
- **Apa yang dilakukan top entries:** satu adegan tunggal yang hidup (bukan daftar keluhan), satu angka/jam yang presisi, dan kalimat terakhir yang membalik siapa yang berkuasa / siapa yang salah. Semua menang di k2 lewat IDE komik tunggal, bukan lewat intensitas emosi.
- **Di mana entry kita berbeda:** (a) panggungnya video call — adegan publik (38 kolega melihat) bukan privat (kopi/keyboard di rumah); (b) twist-nya salah alamat permintaan maaf ("to them, not me") — pemilik meminta maaf ke pihak yang salah, bukan kucing membalas dendam; (c) tiga angka presisi berlapis (3 panggilan, 2:14, 38 kolega) dalam 126 karakter, bukan satu angka.

## 4. Kandidat (12 draf, semua lolos gate 1–130 karakter)

| # | Karakter | Kata | Teks |
|---|----------|------|------|
| C1 | 127 | 25 | One star. His keyboard has 104 keys and none dispenses treats. I typed my complaint 47 times. He called it a typo and muted me. |
| C2 | 121 | 26 | One star. He bought a $400 chair and still sits on my sunspot. I filed 12 complaints with my paws. He sat on all of them. |
| C3 | 123 | 24 | One star. Feeding time is 6 p.m. His call ran to 6:47. I ate his charger instead. It tasted of broken promises and plastic. |
| C4 | 129 | 24 | One star. I knocked coffee onto the keyboard at 10:03. He saved the laptop, let the coffee die. I have never forgiven the laptop. |
| **C5** | **126** | **25** | **One star. 3 video calls, zero laps. I crossed the screen at 2:14 and 38 colleagues saw my tail. He apologized to them, not me.** |
| C6 | 120 | 26 | One star. I slept on his laptop six hours to keep it warm. He closed it, thanked the fan, and moved me to the cold desk. |
| C7 | 128 | 27 | One star. He talks to a rectangle 8 hours a day. I meowed 11 times in the big call. The rectangle got promoted. I got the floor. |
| C8 | 124 | 24 | One star. The Wi-Fi died mid-presentation and he blamed me. I was asleep in the box. The box has no password and no regrets. |
| C9 | 119 | 28 | One star. His standing desk stands. I lie on it. He moves me to a $30 cat bed. The bed is a box. I already owned a box. |
| C10 | 126 | 26 | One star. A $200 cat tree by his desk, and my bed moved to the hallway. The hallway has no keyboard. I have filed for divorce. |
| C11 | 127 | 27 | One star. I sat on the keyboard during his 9am call and got moved to the floor. The floor has no laptop. The laptop has no lap. |
| C12 | 127 | 23 | One star. The treat drawer has not opened since Tuesday. I knocked three plants off the desk in protest. He watered the plants. |

Catatan (koreksi D1 tester): C5 di tabel = versi final ter-trim ("Three"→"3", 130→126 karakter); candidates.json kini menyimpan versi final.

## 5. Duel round-robin (dinilai per kriteria berurut k1→k5; yang pertama berbeda yang menentukan)

- **C5 > C4** (tipis): adegan publik 38 kolega + permintaan maaf salah alamat = tawa lebih besar di k2; keduanya kuat di k1/k3/k4.
- **C5 > C7**: C7 "rectangle got promoted" twist bagus, tapi "rectangle" kabur di k4; C5 menyebut "video calls" eksplisit (daftar k4).
- **C5 > C1/C2/C12** (tipis): pukulan ganda (ekor terlihat 38 kolega + maaf ke mereka) mengalahkan satu pukulan; C12 "watered the plants" deadpan terbaik kedua.
- **C4 > C7**: keyboard disebut (k4) vs rectangle kabur; twist "never forgiven the laptop" lebih kucing-spesifik.
- **C4 > C12** (tipis): blame-displacement ke laptop = ide komik lebih segar daripada protes yang salah dibaca.
- **C7 > C1** (tipis, k2 menentukan): promosi rectangle lebih mengejutkan daripada typo/muted.
- **C12 > C10/C11/C8/C6/C3/C9**: closing deadpan "He watered the plants" mendarat paling bersih di kelompok tengah; C9 kalah karena lelucon kotak sudah klise; C6 kalah karena trimming memotong punchline penutupnya ("The desk is not a lap" terbuang); C3 kalah karena "broken promises" abstrak di penutup.
- **Urutan akhir:** C5 > C4 > C7 > C12 > C1 > C2 > C10 > C11 > C8 > C6 > C3 > C9.

## 6. Pemenang

**C5 (trimmed "Three" → "3", 126 karakter, 25 kata):**

> One star. 3 video calls, zero laps. I crossed the screen at 2:14 and 38 colleagues saw my tail. He apologized to them, not me.

- Detail terukur: 3 panggilan, 2:14, 38 kolega. Adegan spesifik: melintas layar saat video call. Twist akhir: permintaan maaf ditujukan ke kolega, bukan ke kucing.
- k1: "One star." + kucing + WFH. k2: ide komik ganda (eksposur publik + maaf salah alamat). k3: laps, diabaikan. k4: "video calls" disebut. k5: penutup "He apologized to them, not me." mendaratkan lelucon dalam 6 kata.
- Runner-up: C4 (129 karakter) — cadangan bila sim-judge menolak C5.

## 7. Verifikasi

- `python3 main.py` 2× run: byte-identik (cmp lolos), deterministik.
- `/output/entry.txt`: 126 byte / 126 karakter, tanpa trailing newline, mode 0644.
- Gate: 1–130 karakter → LOLOS (margin 4 karakter).
- main.py: stdlib saja (`os`), tanpa network/clock/random/env. `os.makedirs("/output", exist_ok=True)` + `os.chmod(path, 0o644)`.
- Repo lokal: `~/workspace/makefun/cat-one-star-review/` (main.py + BUILD_REPORT.md + candidates.json).
