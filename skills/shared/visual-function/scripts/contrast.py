#!/usr/bin/env python3
"""WCAG contrast ratio between two colors.

Usage:
  python contrast.py "#777777" "#ffffff"
  python contrast.py 119,119,119 255,255,255
Accepts #rgb, #rrggbb, or r,g,b (0-255).
"""
import sys


def parse(c: str):
    c = c.strip()
    if "," in c:
        r, g, b = [int(x) for x in c.split(",")]
        return r, g, b
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    if len(c) != 6:
        raise ValueError(f"Cannot parse color: {c!r}")
    return int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)


def lum(rgb):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    fg, bg = parse(sys.argv[1]), parse(sys.argv[2])
    r = ratio(fg, bg)
    print(f"Contrast ratio: {r:.2f}:1")
    print(f"  Body text (>=4.5):        {'PASS' if r >= 4.5 else 'FAIL'}")
    print(f"  Large text / UI (>=3.0):  {'PASS' if r >= 3 else 'FAIL'}")
    print(f"  Enhanced body (>=7.0):    {'PASS' if r >= 7 else 'fail'}")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:  # e.g. piped into `head`
        pass
