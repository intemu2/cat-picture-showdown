# Cat Picture Showdown — Entry

Program ini memvalidasi gambar kucing (`cat.jpg`), mengekstrak dimensinya
secara manual dari struktur marker JPEG, lalu menyalin byte gambar apa adanya
ke `/output/entry.png` dan mencetak hash SHA-256, ukuran, dan dimensinya.

## Perintah jalan

```bash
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
