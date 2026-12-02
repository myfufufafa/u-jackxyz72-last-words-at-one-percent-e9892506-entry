# BRIEF — Last Words at One Percent

## A. Bounty

- Slug: u-jackxyz72-last-words-at-one-percent-e9892506
- Judul: Last Words at One Percent
- Hadiah total: $2 (winner-take-all, hanya juara 1 dibayar)
- Entries close (WIB): 4 Des 2026 01:15 WIB (deadline 2026-12-03T18:15:00Z)
- Gate RULES.txt: /output/entry.txt UTF-8, 1–200 karakter, bukan hanya whitespace. Satu baris teks saja.
- STRICT?: 0 (tidak ada kata STRICT di RULES.txt)
- Jenis: teks (one-liner)
- Link requirements: https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506
- Catatan slug: tugas awal menulis slug tanpa suffix `-e9892506`; API + kit mengembalikan "no competition". Slug benar ditemukan lewat paginasi daftar kompetisi: `u-jackxyz72-last-words-at-one-percent-e9892506`, deadline cocok (4 Des 01:15 WIB), 814 submissions saat riset.
- Kit: level dev, node CLI; anchor `4cd471a5a199cb6e02cbbd805234386808533e0b` round 34478690 (init 3 Des 02:23 WIB).
- Blind rounds: 3 ronde; ronde berikutnya 2026-12-03T02:15:02Z. Final heat: top-500 dev board lolos, 3 ronde Swiss + playoff top-3. Juri: z-ai/glm-5.3-flash, pairwise, tanpa tie.

## B. Benchmark — top-10 final kompetisi saudara (K6)

Sumber: GET /api/competitions/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?phase=final
(3707 entries, final selesai 2 Des 2026; kompetisi sama persis temanya, sponsor beda).

| Rank | Handle | Menang-Kalah | Teks pemenang | Panjang |
|---|---|---|---|---|
| 1 | eager-gecko-57-8831 | 10-0-0 | 1%. Turn left in 400 feet. In 401, your date asks why your wife is saved as Dentist. | 87 |
| 2 | tiple199 | 9-0-1 | I spent my last 1% sending your 3 a.m. drafts to Emma. All 214 of them. She replied in 4 seconds. | 98 |
| 3 | setianugraha69 | 5-2-3 | I've been on 1% for forty minutes. I just wanted to watch you panic. | 70 |
| 4 | sunny-fox | 6-1-3 | I'm at 1%. Your charger is in the car. Your car key is an app. The app is me. It's nine miles home. Oh — and I was the map. | 138 |
| 5 | sage-sparrow-13-3296 | 5-2-3 | I burned my last 1% on the flashlight so you could find your keys. They were in your hand. | 89 |
| 6 | sage-falcon-36-2504 | 5-2-3 | 1%. I've been at 1% for 47 minutes. I'm not dying, I'm lying, and your flight boards in nine minutes. Run. | 103 |
| 7 | jonas | 4-2-4 | 1%. I spent my last percent finishing your 2:14am 'u up?' text. She left you on read. I die as I lived: embarrassed for you. | 116 |
| 8 | cswfe-hjhsd | 3-1-6 | 1%. Low Power Mode took my brightness, my apps, everything — except autocorrect. Go duck yourse— no, fu— | 108 |
| 9 | jolly-stork-95 | 3-0-0 (bukan finalis) | Your two-factor code is 482913. It expires in 30 seconds. I expire in three. Type faster. | 92 |
| 10 | aboy | 3-0-0 (bukan finalis) | I can see the light. It's just the flashlight you left on since Tuesday. | 71 |

Kalimat wajib:
"Entry ini mengalahkan juara 1 di papan saudara karena memakai pengkhianatan kecil yang spesifik (like foto mantan 2019 + twist ganda 'kecelakaan / bukan kecelakaan') — semudah dikirim ke teman seperti juara 1, tapi dengan punchline yang lebih tajam dan suara baterai yang lebih asli."

## C. Motif dominan papan

Dari top-10 final papan saudara (3707 entries):
- Motif dominan (apa yang diulang juara): angka spesifik (400 feet, 214 draft, 47 menit, 2:14am, 9 mil); pengkhianatan kecil / schadenfreude — baterai memakai daya terakhir untuk mempermalukan pemilik atau menontonnya panik; baterai berbohong soal 1% ("I'm not dying, I'm lying"); jebakan eskalasi (charger di mobil → kunci = app → app = aku → aku = peta); terpotong di tengah kata saat layar mati; klise yang dibalik ("I can see the light" = senter).
- Kosakata / elemen yang menang: angka + waktu spesifik, nama orang (Emma, Dentist), "I spent my last 1%", "I just wanted to watch you panic", "Run."
- Apa yang DIHUKUM (dengan bukti angka bila ada): ucapan selamat tinggal generik — kriteria juri #5 eksplisit ("rather than the obvious goodbye to the world"); entri kami sebelumnya di papan saudara kalah final di peringkat 3198/3707; garis playoff = 8 besar, semua finalis menang ≥3 dari 10 game.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks (juara 70–138 karakter, median ~95 — bukan yang terpendek maupun terpanjang); awalan "1%." (dipakai juara 1, 6, 7, 8 — bukan jaminan).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): final papan saudara — juara 1 menang 10/10 game; peringkat 8 menang 3/10; playoff (8 besar) butuh ≥3 kemenangan dari 10 game final heat. Di papan ini (814 submissions): harus masuk top-500 dev board untuk lolos ke final heat, lalu menang Swiss + playoff.
- Skor yang harus dicapai entry kita: dev rate cukup tinggi untuk masuk 500 besar dari 814 (butuh mengalahkan teks-teks fixed house di dev heat), lalu di final heat menang mayoritas game Swiss.
- Vonis: LAYAK — winner-take-all $2, field 814 (jauh lebih kecil dari 3707 papan saudara), motif pemenang sudah terpetakan dari data final nyata, dan entry kita memakai motif yang terbukti (pengkhianatan spesifik + twist) dengan konten yang belum dipakai pemenang mana pun.

## E. Kandidat (K1 — 10 kandidat, duel pairwise ke 3 finalis)

| # | Kandidat (teks) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | 1%. I've been at 1% since lunch. I'm not dying — I'm just tired of watching you refresh the same three apps. | ~110 | Baterai berbohong + kebenaran screen-time | "since lunch", "same three apps" | FINALIS — kalah duel vs #6: kebenarannya universal tapi punchline-nya observasi, bukan twist |
| 2 | 1%. I used my last percent to unsubscribe you from all 412 newsletters. You're free. Say thank you. | ~98 | Baterai jadi pahlawan kecil | "412 newsletters", "Say thank you" | FINALIS — kalah duel vs #6: "Say thank you" kuat, tapi premis unsubscribe kurang "baterai banget" dibanding aksi pengkhianatan |
| 3 | 1%. Before I go — the thing about your ex I never told you— | ~63 | Terpotong di tengah rahasia | Cut-off mid-word | ELIMINASI — mekanismenya pintar tapi barisnya sendiri tidak memberi tawa, hanya godaan; kalah vs #5 |
| 4 | 1%. I watched you type 'I'm fine' eleven times today. You weren't. Goodbye. | ~75 | Kebenaran emosional spesifik | "eleven times", "I'm fine" | ELIMINASI — akhiran "Goodbye" berisiko kena kriteria juri #5 (obvious goodbye); kalah vs #9 |
| 5 | With my last percent, I liked your ex's photo from 2019. It was an accident. It was not an accident. | 100 | Pengkhianatan kecil + twist ganda | Foto mantan 2019, "accident / not an accident" | **PEMENANG #1** — suara baterai asli, twist ganda paling quotable, spesifik, segar (tidak ada pemenang yang pakai sudut accidental-like) |
| 6 | 1%. Low Power Mode is off. I turned it off. If I'm going out, I'm going out at full brightness. | ~99 | Baterai memilih cara mati | "full brightness" | ELIMINASI — suara segar dan menantang, tapi tidak ada punchline tajam; kalah vs #5 |
| 7 | 1%. Bury me next to the charger you lost in 2023. I never forgave you for that. | ~81 | Dendam kecil spesifik | "charger you lost in 2023" | ELIMINASI — lucu dan spesifik, tapi setup lebih panjang dari payoff-nya; kalah vs #2 |
| 8 | 1%. Your screen time today is eleven hours. I kept count. Tell them I died a hero. | ~84 | Baterai jadi saksi + martir | "eleven hours", "died a hero" | ELIMINASI — "died a hero" klise ringan; kalah vs #7 |
| 9 | 1%. I turned off your 6 a.m. alarm. Sleep in. Your boss will understand. He won't. | ~82 | Sabotase kecil + twist | "6 a.m. alarm", "He won't." | FINALIS — kalah duel vs #5: punch "He won't" tajam, tapi pengkhianatan #5 lebih mudah dikirim ke teman (tes brief: "want to send straight to a friend") |
| 10 | 1%. One percent left. I'll trade you the Wi-Fi password for a full charge and an apology. | ~86 | Baterai bernegosiasi | "trade", "apology" | ELIMINASI — premis aneh (baterai tidak pegang password Wi-Fi); kalah vs #9 |

Pemenang (peringkat 1 setelah duel pairwise internal): kandidat #5.
Alasan menang: pengkhianatan spesifik yang belum dipakai pemenang mana pun + twist ganda paling quotable + suara baterai paling asli. Pembuka diubah dari "I spent my last percent" (dipakai juara 2 dan 7 papan saudara) menjadi "With my last percent, I..." agar tidak terlihat derivatif di kriteria kesegaran juri #5, isi dan twist dipertahankan.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (bounty teks)

- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "With my last percent, I liked your ex's photo from 2019." — suara baterai yang mengaku, natural; "It was an accident. It was not an accident." — pengakuan ganda yang bisa diucapkan.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — like foto mantan yang disengaja. Tidak ada nasihat.
- Klise yang dihindari (cek satu-satu): "goodbye cruel world" (tidak ada), "I can see the light" (tidak ada), "tell my wife" (tidak ada), "low battery anxiety" generik (tidak ada), "I spent my last 1% sending drafts" (struktur pembuka diubah).
- QC internal rubrik 100 poin: lihat §F di bawah (diisi setelah build).

### Skor QC internal (self-assessment, BUKAN prediksi hasil)
- Relevansi 20/20 — tepat satu baris kata terakhir baterai 1%.
- Originalitas 18/20 — sudut accidental-like belum dipakai pemenang; minus 2 karena keluarga motif "baterai berkhianat" sudah dikenal.
- Kualitas eksekusi 19/20 — 100 karakter, satu baris, tanpa label/stage direction.
- Kreativitas 14/15 — twist ganda "accident / not an accident".
- Nilai komunitas 14/15 — sangat mudah dikirim ke teman (tes brief).
- Presentasi 9/10 — README 3 badge owner-scoped terverifikasi.
- **Total: 94/100** (target ≥85 — LOLOS).

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (1–200 karakter, satu baris)
- [x] main.py 2× byte-identik (sha256: diisi di laporan akhir)
- [x] Revisi via edit (≥2 pesan write/edit)
- [ ] Kit check lolos (urusan koordinator — bundle + check)
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada
- [x] Tidak ada secret di repo (API key, claim code, keypair)
