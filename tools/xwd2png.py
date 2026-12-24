#!/usr/bin/env python3
"""Convert an X window dump (xwd) to PNG.

PIL and ImageMagick can't read XWD, and we don't want to pull in a heavy
dependency just to screenshot, so parse the XWD v7 header directly. Reads the
TrueColor visual that `Xvfb -screen 0 WxHx24` has, which comes with four bytes for
a pixel when one window fills the screen, and with three when it does not. Anything
else is refused.

Usage: xwd2png.py <in.xwd> <out.png>
       xwd2png.py --check               does it read both kinds of dump?
"""
import struct
import sys


def pixels(data: bytes) -> tuple:
    """Width, height and the RGB bytes of a dump."""
    # XWDFileHeader: 25 big-endian uint32s, then the window-name string padded
    # out to header_size, then ncolors colormap entries (12 bytes each), then
    # the pixmap (height * bytes_per_line).
    h = struct.unpack(">25I", data[:100])
    header_size, _ver, _fmt, _depth, w, ht = h[0], h[1], h[2], h[3], h[4], h[5]
    endian = "big" if h[7] == 1 else "little"
    bits, bytes_per_line = h[11], h[12]
    masks = h[14], h[15], h[16]
    ncolors = h[19]

    off = header_size + ncolors * 12
    pix = data[off:off + ht * bytes_per_line]
    size = bits // 8
    if bits not in (24, 32) or bytes_per_line < w * size or len(pix) < ht * bytes_per_line or 0 in masks:
        sys.exit(f"xwd2png: not a picture this can read ({bits} bits a pixel, {w}x{ht})")
    # how far down a colour's bits have to be moved
    colours = [(m, (m & -m).bit_length() - 1) for m in masks]
    rgb = bytearray()
    for y in range(ht):
        row = pix[y * bytes_per_line:(y + 1) * bytes_per_line]
        for x in range(w):
            v = int.from_bytes(row[x * size:(x + 1) * size], endian)
            rgb += bytes((v & m) >> s for m, s in colours)
    return w, ht, bytes(rgb)


def check() -> None:
    """Three pixels by two, with padding at the end of each line, in every form."""
    wanted = bytes([200, 40, 41, 1, 2, 3, 255, 0, 9, 7, 8, 250, 0, 0, 0, 30, 160, 90])
    for size in (3, 4):
        for order in (0, 1):
            lines = b""
            for i in range(6):
                r, g, b = wanted[i * 3:i * 3 + 3]
                lines += (r << 16 | g << 8 | b).to_bytes(size, "big" if order else "little")
                if i % 3 == 2:
                    lines += b"\xee" * 5
            head = [104, 7, 2, 24, 3, 2, 0, order, 32, 0, 32, size * 8, size * 3 + 5, 4,
                    0xFF0000, 0xFF00, 0xFF, 8, 256, 2, 3, 2, 0, 0, 0]
            dump = struct.pack(">25I", *head) + b"win\0" + b"\xcc" * 24 + lines
            assert pixels(dump) == (3, 2, wanted), f"{size} bytes a pixel, byte order {order}"
    print("xwd2png: reads every form of dump")


def main(src: str, dst: str) -> None:
    from PIL import Image
    with open(src, "rb") as f:
        w, h, rgb = pixels(f.read())
    Image.frombytes("RGB", (w, h), rgb).save(dst)


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    else:
        main(sys.argv[1], sys.argv[2])
