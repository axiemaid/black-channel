"""
Black Channel Extractor — extract the black (K) ink channel from aligned card images.

Input: 1200×1200 aligned image (from kanji-align)
Output: black channel PNG (grayscale, ink density)

The black channel is extracted via LAB color space:
- L (lightness) inverted = ink density
- Contrast stretched to full 0–255 range

That's it. No color separation, no CMYK pipeline, no dot detection.
"""

import numpy as np
import cv2


def extract_black(aligned_bgr):
    """
    Extract black ink density from an aligned BGR image.

    Args:
        aligned_bgr: (H, W, 3) BGR uint8 — aligned card image

    Returns:
        (H, W) uint8 — black ink density (0=no ink, 255=max ink)
    """
    rgb = cv2.cvtColor(aligned_bgr, cv2.COLOR_BGR2RGB).astype(np.float64)
    lab = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float64)
    black = 255.0 - lab[:, :, 0]  # invert lightness = ink density
    lo, hi = np.percentile(black, [1, 99])
    if hi - lo > 1:
        black = np.clip((black - lo) / (hi - lo) * 255.0, 0, 255)
    return black.astype(np.uint8)


if __name__ == '__main__':
    import sys
    import os

    if len(sys.argv) < 2:
        print("Usage: python3 black.py <aligned_image.png> [--output black.png]")
        sys.exit(1)

    inp = sys.argv[1]
    img = cv2.imread(inp)
    if img is None:
        print(f"Error: cannot read {inp}")
        sys.exit(1)

    black = extract_black(img)

    out = None
    for i, a in enumerate(sys.argv):
        if a == '--output' and i + 1 < len(sys.argv):
            out = sys.argv[i + 1]
    if not out:
        base = os.path.splitext(inp)[0]
        out = base + '-black.png'

    cv2.imwrite(out, black)
    print(f"Input:  {inp} ({img.shape[1]}x{img.shape[0]})")
    print(f"Output: {out} ({black.shape[1]}x{black.shape[0]})")
    print(f"Stats:  mean={black.mean():.1f} std={black.std():.1f}")
