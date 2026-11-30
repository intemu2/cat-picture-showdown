import sys
import hashlib
from pathlib import Path


def parse_jpeg_dimensions(data: bytes) -> tuple[int, int]:
    offset = 2
    while offset < len(data):
        if data[offset] != 0xFF:
            raise ValueError("Expected 0xFF at marker boundary")

        while offset < len(data) and data[offset] == 0xFF:
            offset += 1

        if offset >= len(data):
            raise ValueError("Data exhausted")

        marker_pos = offset - 1
        marker_byte = data[offset]
        offset += 1

        if marker_byte == 0xDA or marker_byte == 0xD9:
            raise ValueError("Reached SOS or EOI before SOF")

        if 0xC0 <= marker_byte <= 0xCF and marker_byte not in (0xC4, 0xC8, 0xCC):
            if marker_pos + 9 > len(data):
                raise ValueError("Data exhausted in SOF")
            height = (data[marker_pos + 5] << 8) | data[marker_pos + 6]
            width = (data[marker_pos + 7] << 8) | data[marker_pos + 8]
            return (width, height)

        if marker_byte == 0x00 or marker_byte == 0x01 or (0xD0 <= marker_byte <= 0xD7):
            continue

        if marker_pos + 4 > len(data):
            raise ValueError("Data exhausted reading segment length")

        seg_len = (data[marker_pos + 2] << 8) | data[marker_pos + 3]
        if seg_len < 2:
            raise ValueError("Invalid segment length")

        offset = marker_pos + 2 + seg_len
        if offset > len(data):
            raise ValueError("Segment length exceeds data")

    raise ValueError("Data exhausted before SOF")


def main() -> int:
    try:
        input_path = Path(__file__).resolve().parent / 'cat.jpg'
        data = input_path.read_bytes()
    except OSError:
        return 1

    if len(data) > 1048576:
        return 1

    if not data.startswith(b'\xff\xd8'):
        return 1

    try:
        width, height = parse_jpeg_dimensions(data)
    except ValueError:
        return 1

    if not (0 < width <= 1024 and 0 < height <= 1024):
        return 1

    try:
        out_dir = Path('/output')
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / 'entry.png').write_bytes(data)
    except OSError:
        return 1

    sha = hashlib.sha256(data).hexdigest()
    print(f"sha256={sha} size={len(data)} dimensions={width}x{height}")

    return 0


if __name__ == '__main__':
    sys.exit(main())
