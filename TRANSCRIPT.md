# TRANSCRIPT — Build entry round 1

Bounty: Scene-Locked: The Milo Animation Formula
Slug: u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
Builder: Muse subagent (session 79639b4f-2fe8-4496-a458-f07f67772d4e)
Date: 8 Des 2026, ~12:33–12:40 WIB
Prize: $2 total (1st $0,91 / 2nd $0,64 / 3rd $0,45)
Deadline: 9 Des 2026 12:25 WIB; blind round 1 cutoff: 8 Des 2026 20:23 WIB

## Langkah build
1. Baca skill ~/workspace/custom-skills/makefun_iteration_rounds/SKILL.md.
2. Baca kit di ~/workspace/makefun/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d-kit/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d-kit/ — RULES.txt, competition.yaml, kit.json.
   - Gate: /output/entry.txt UTF-8, 1–1000 karakter, bukan whitespace saja.
   - Tidak ada grade-local di kit ini (server yang menilai); kriteria judge: (1) formula prompt scene-by-scene, (2) character lock, (3) sound lock, (4) workflow/tool chain/settings konkret, (5) kualitas visual.
3. Susun teks entry: draft pertama 1009 karakter (9 lewat batas) → pangkas "small" dan "warm" → 998 karakter.
4. Tulis main.py (Python stdlib-only, tanpa network, tanpa baca file, deterministik; menulis ENTRY ke /output/entry.txt, OUTPUT_DIR hanya override untuk tes lokal).
5. Verifikasi lokal: jalankan 2x dengan `python3 -P -s main.py` ke dua direktori output berbeda — hasil byte-identik (sha256 b8fe3e06da3b47292042a233e48992522ee5bc43c0aa4d2e7d91ab092ce0f381), 998 karakter / 1000 byte, gate LOLOS.
6. Tulis TRANSCRIPT.md ini.

## Status
- SIAP SUBMIT. Belum di-submit, belum di-push, belum dibuat repo — menunggu Andi membuat repo Public dan memberi perintah submit.
- Yang dibutuhkan dari Andi: (a) buat repo GitHub Public baru, (b) beri tahu nama repo + izinkan push main.py + TRANSCRIPT.md (+ LICENSE), (c) submit dilakukan parent agent dengan bundle transcript sesi ini.

## Catatan
- Teks entry 998 karakter — sangat dekat ke batas 1000; jangan tambah kata tanpa menghitung ulang.
- Entry ini round 1; iterasi berikutnya bisa memperdalam satu area (mis. detail workflow atau variasi kamera) berdasarkan hasil round 1.
