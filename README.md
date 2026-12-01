# Black Channel Extractor

Extract the black (K) ink channel from aligned card images.

## Input → Output

- **Input:** 1200×1200 aligned image (from [kanji-align](https://github.com/axiemaid/kanji-align))
- **Output:** Grayscale black ink density PNG

## Method

LAB color space separation. Invert the L (lightness) channel = ink density. Contrast stretch to 0–255.

That's the entire pipeline. No CMYK separation, no dot detection, no phase correlation.

## Usage

```python
from black import extract_black
black = extract_black(aligned_bgr_image)  # → (H, W) uint8
```

```bash
python3 black.py aligned.png -o black.png
```

## Web Demo

```bash
npm install && node server.cjs
# → http://localhost:3064
```

Drop an aligned image, get the black channel back.

## Dependencies

- Python 3, OpenCV, NumPy
- Node.js + Express (for web demo only)

## License

MIT
