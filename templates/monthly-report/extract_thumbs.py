#!/usr/bin/env python3
"""
Crop post thumbnails from a Meta Business Suite "Top content by views" screenshot.

Uses brightness column-analysis to find thumbnail boundaries automatically
(thumbs are colorful, gaps are pure white).

Usage:
    python3 extract_thumbs.py <screenshot.jpg> <out_dir> [--max N]

Outputs:
    <out_dir>/post_1.jpg .. post_N.jpg  (cropped square thumbnails)
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WHITE_THRESHOLD = 245
MIN_THUMB_WIDTH = 100   # ignore noise columns
MIN_GAP_WIDTH = 4


def find_thumb_bands(img: Image.Image, probe_y_ratio: float = 0.5):
    """Return list of (x_start, x_end) tuples for thumbnail columns."""
    arr = np.array(img.convert("L"))
    h, w = arr.shape
    probe_y = int(h * probe_y_ratio)
    row = arr[probe_y, :]
    is_white = row >= WHITE_THRESHOLD

    bands = []
    in_band = False
    start = 0
    for x, white in enumerate(is_white):
        if not white and not in_band:
            in_band = True
            start = x
        elif white and in_band:
            in_band = False
            if x - start >= MIN_THUMB_WIDTH:
                bands.append((start, x))
    if in_band and (w - start) >= MIN_THUMB_WIDTH:
        bands.append((start, w))
    return bands


def find_vertical_extent(img: Image.Image, x_start: int, x_end: int):
    """Return (y_top, y_bot) — the vertical range of the thumb between these x coords."""
    arr = np.array(img.convert("L"))
    h, _ = arr.shape
    mid_x = (x_start + x_end) // 2
    col = arr[:, mid_x]
    is_white = col >= WHITE_THRESHOLD

    y_top = 0
    for y, white in enumerate(is_white):
        if not white:
            y_top = y
            break
    y_bot = h
    for y in range(h - 1, -1, -1):
        if not is_white[y]:
            y_bot = y + 1
            break
    return y_top, y_bot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("screenshot", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--max", type=int, default=5, help="max thumbnails to extract")
    args = ap.parse_args()

    img = Image.open(args.screenshot)
    bands = find_thumb_bands(img)
    if not bands:
        sys.exit("no thumbnails detected — adjust WHITE_THRESHOLD or check input")

    args.out_dir.mkdir(parents=True, exist_ok=True)

    n = min(len(bands), args.max)
    for i in range(n):
        x0, x1 = bands[i]
        y0, y1 = find_vertical_extent(img, x0, x1)
        # Make square-ish: clamp to actual aspect
        crop = img.crop((x0, y0, x1, y1))
        crop.save(args.out_dir / f"post_{i + 1}.jpg", quality=92)
    print(f"extracted {n} thumbnails to {args.out_dir}")


if __name__ == "__main__":
    main()
