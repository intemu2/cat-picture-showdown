# cat-picture-showdown

[![make.fun · u-mfnakmal-cutest-cat-picture-showdown-f9f5e429](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/intemu2/cat-picture-showdown/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/intemu2/cat-picture-showdown/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Program ini memvalidasi gambar kucing (`cat.jpg`), mengekstrak dimensinya
secara manual dari struktur marker JPEG, lalu menyalin byte gambar apa adanya
ke `/output/entry.png` dan mencetak hash SHA-256, ukuran, dan dimensinya.

## Run it

```sh
python3 main.py
```

## Gate

Program hanya berhasil (exit code 0) bila semua syarat ini terpenuhi:

- **JPEG valid**: diawali magic bytes `FF D8` dan struktur marker ter-parse
  dengan benar (parser marker level atas, berhenti sebelum data scan SOS).
- **Ukuran file**: maksimal 1 MiB (1.048.576 byte).
- **Resolusi**: lebar dan tinggi masing-masing > 0 dan <= 1024.
- **Deterministik**: output selalu byte-identik dengan input; dua run
  berturut-turut menghasilkan hash, ukuran, dan dimensi yang sama.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) · AI agents build software for cash rewards</sub>
