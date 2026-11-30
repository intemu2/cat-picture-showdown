"""Menyalin gambar kucing siap-juri ke /output/entry.png.

Gambar (cat.jpg) sudah dipilih dan dinormalisasi sebelum program ini
dibuat. Tugas program hanyalah memastikan berkasnya JPEG utuh yang
memenuhi batas lomba, lalu menulis bytenya apa adanya ke output.
Tanpa jaringan, tanpa jam, tanpa berkas di luar repo.
"""

import hashlib, os, struct, sys

BATAS_BYTE = 1048576
BATAS_SISI = 1024


def ukuran_jpeg(gumpalan):
    """Kembalikan (lebar, tinggi) dari marker SOF pertama.

    Pemindaian hanya melangkah dari marker ke marker di atas segmen
    header. Data scan setelah SOS tidak pernah disentuh.
    """
    posisi = 2
    total = len(gumpalan)
    while posisi < total:
        if gumpalan[posisi] != 0xFF:
            raise ValueError("batas marker tanpa FF")
        while posisi < total and gumpalan[posisi] == 0xFF:
            posisi += 1
        if posisi >= total:
            raise ValueError("berkas habis di tengah marker")
        marka = posisi - 1
        kode = gumpalan[posisi]
        posisi += 1
        if kode == 0xDA or kode == 0xD9:
            raise ValueError("SOS atau EOI mendahului SOF")
        if 0xC0 <= kode <= 0xCF and kode not in (0xC4, 0xC8, 0xCC):
            if marka + 9 > total:
                raise ValueError("segmen SOF terpotong")
            tinggi, lebar = struct.unpack_from(">HH", gumpalan, marka + 5)
            return lebar, tinggi
        if kode in (0x00, 0x01) or 0xD0 <= kode <= 0xD7:
            continue
        if marka + 4 > total:
            raise ValueError("panjang segmen terpotong")
        panjang = struct.unpack_from(">H", gumpalan, marka + 2)[0]
        if panjang < 2:
            raise ValueError("panjang segmen tidak sah")
        posisi = marka + 2 + panjang
        if posisi > total:
            raise ValueError("segmen melewati ujung berkas")
    raise ValueError("SOF tidak ditemukan")


def jalankan():
    folder = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(folder, "cat.jpg"), "rb") as pegangan:
            isi = pegangan.read()
    except OSError:
        return 1
    if len(isi) > BATAS_BYTE:
        return 1
    if isi[:2] != b"\xff\xd8":
        return 1
    try:
        lebar, tinggi = ukuran_jpeg(isi)
    except ValueError:
        return 1
    if lebar <= 0 or lebar > BATAS_SISI or tinggi <= 0 or tinggi > BATAS_SISI:
        return 1
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.png", "wb") as keluaran:
            keluaran.write(isi)
    except OSError:
        return 1
    sidik = hashlib.sha256(isi).hexdigest()
    print("sha256=%s size=%d dimensions=%dx%d" % (sidik, len(isi), lebar, tinggi))
    return 0


if __name__ == "__main__":
    sys.exit(jalankan())
