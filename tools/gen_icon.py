#!/usr/bin/env python3
"""Generate launcher icons (PNG) without any imaging library."""
import os, zlib, struct, math

SS = 4  # supersampling factor


def lerp(a, b, t):
    return a + (b - a) * t


def write_png(path, w, h, rows):
    raw = bytearray()
    for row in rows:
        raw.append(0)
        for px in row:
            raw.extend(px)
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def rounded_rect_mask(x, y, x0, y0, x1, y1, r):
    if x < x0 or x > x1 or y < y0 or y > y1:
        return False
    cx = min(max(x, x0 + r), x1 - r)
    cy = min(max(y, y0 + r), y1 - r)
    dx, dy = x - cx, y - cy
    return dx * dx + dy * dy <= r * r


def render(size):
    n = size * SS
    pad = n * 0.06
    radius = n * 0.23
    # bars: (x_center_frac, width_frac, height_frac)
    bars = [(0.30, 0.135, 0.30), (0.50, 0.135, 0.47), (0.70, 0.135, 0.64)]
    bottom = n - pad - n * 0.05
    # base alpha grid
    acc = [[0.0] * size for _ in range(size)]
    rgb = [[(0, 0, 0)] * size for _ in range(size)]

    for py in range(n):
        for px in range(n):
            inside_bg = rounded_rect_mask(px, py, pad, pad, n - pad, n - pad, radius)
            r = g = b = 0
            a = 0.0
            if inside_bg:
                t = (px + py) / (2.0 * n)
                r = int(lerp(0x0F, 0x14, t))
                g = int(lerp(0x76, 0xB8, t))
                b = int(lerp(0x6E, 0xA6, t))
                a = 1.0
                # white bars
                for (cf, wf, hf) in bars:
                    bw = n * wf
                    bh = n * hf
                    x0 = n * cf - bw / 2
                    x1 = n * cf + bw / 2
                    y0 = bottom - bh
                    y1 = bottom
                    if rounded_rect_mask(px, py, x0, y0, x1, y1, bw * 0.45):
                        r = g = b = 255
                        a = 1.0
            # accumulate into downsampled grid
            sx, sy = px // SS, py // SS
            acc[sy][sx] += a
            if a > 0:
                cur = rgb[sy][sx]
                rgb[sy][sx] = (cur[0] + r, cur[1] + g, cur[2] + b)

    rows = []
    total = SS * SS
    for y in range(size):
        row = []
        for x in range(size):
            a = acc[y][x] / total
            if a <= 0.004:
                row.append((0, 0, 0, 0))
                continue
            cnt = max(1, int(round(acc[y][x])))
            r, g, b = rgb[y][x]
            row.append((int(r / cnt), int(g / cnt), int(b / cnt), int(round(a * 255))))
        rows.append(row)
    return rows


def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "res")
    for folder, size in [("mipmap-mdpi", 48), ("mipmap-hdpi", 72),
                         ("mipmap-xhdpi", 96), ("mipmap-xxhdpi", 144),
                         ("mipmap-xxxhdpi", 192)]:
        d = os.path.join(base, folder)
        os.makedirs(d, exist_ok=True)
        write_png(os.path.join(d, "ic_launcher.png"), size, size, render(size))
        print("wrote", os.path.join(folder, "ic_launcher.png"), size)


if __name__ == "__main__":
    main()
