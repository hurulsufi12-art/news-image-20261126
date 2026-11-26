"""News image copier — sums up Thursday 26 November 2026 in one image.

The finished image is shipped beside this file as entry.png (pre-rendered
from the day's news; this program runs with no network). This program only
validates it against the bounty gate and copies it to
<output>/entry.png (output dir from MAKEFUN_OUTPUT_DIR, default /output).

Gate (RULES.txt): PNG or JPEG by magic bytes, name entry.png, at most
1 MiB (1,048,576 bytes), at most 1024x1024 px, whole image (every PNG
chunk with a valid checksum, ending exactly at IEND).

Stdlib only — no PIL, no Pillow. Deterministic: a byte-identical copy,
no randomness, no network, no file reads besides entry.png itself.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIMENSION = 1024


def validate_png(data):
    """Check PNG bytes against the gate; return (width, height).

    Raises ValueError with a specific message on any failure. Checks run
    in this order: size, magic, chunk walk (IHDR first, each chunk's data
    and CRC inside the file, CRC valid), dimensions, no trailing bytes
    after IEND.
    """
    if not isinstance(data, (bytes, bytearray)):
        raise ValueError("entry must be bytes, got %s" % type(data).__name__)
    data = bytes(data)
    if len(data) > MAX_BYTES:
        raise ValueError("entry is %d bytes, over the 1,048,576 limit"
                         % len(data))
    if len(data) < len(PNG_MAGIC) or data[:8] != PNG_MAGIC:
        raise ValueError("entry is not a PNG (bad magic bytes)")
    pos = 8
    first = True
    width = height = None
    while True:
        if pos + 8 > len(data):
            raise ValueError("truncated PNG: chunk header past end of file")
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            raise ValueError("truncated PNG: %r chunk overruns the file"
                             % ctype.decode("latin-1", "replace"))
        body = data[pos + 4:pos + 8 + length]
        (stored_crc,) = struct.unpack(">I", data[pos + 8 + length:end])
        if zlib.crc32(body) & 0xFFFFFFFF != stored_crc:
            raise ValueError("PNG chunk %r has a bad CRC"
                             % ctype.decode("latin-1", "replace"))
        if first:
            if ctype != b"IHDR":
                raise ValueError("first PNG chunk must be IHDR, got %r"
                                 % ctype.decode("latin-1", "replace"))
            first = False
            if length != 13:
                raise ValueError("IHDR chunk must be 13 bytes")
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
            if width < 1 or height < 1:
                raise ValueError("PNG dimensions must be at least 1x1")
            if width > MAX_DIMENSION or height > MAX_DIMENSION:
                raise ValueError("PNG is %dx%d, over the 1024x1024 limit"
                                 % (width, height))
        if ctype == b"IEND":
            if end != len(data):
                raise ValueError("trailing bytes after IEND chunk")
            return width, height
        pos = end


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    try:
        data = source.read_bytes()
        width, height = validate_png(data)
    except (OSError, ValueError) as exc:
        print("gate check failed: %s" % exc, file=sys.stderr)
        return 2
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    if target.read_bytes() != data:
        print("gate check failed: copied file differs from entry.png",
              file=sys.stderr)
        return 2
    print("wrote %s (%d bytes, %dx%d)" % (target, len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
