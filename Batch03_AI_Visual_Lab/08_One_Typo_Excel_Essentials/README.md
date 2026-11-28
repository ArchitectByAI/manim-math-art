# ArchitectByAI — Batch 03 · Video 08: Can One Typo Break the Total?

An original, reproducible 18-second, 9:16 Python/Pillow motion graphic about spreadsheet input errors. The synthetic example shows item A: 120 × $25 = $3,000, and item B: 80 × $40 = $3,200, totaling $6,200. Mistyping quantity B as 800 changes that line to $32,000 and the total to $35,000—a difference of $28,800. This is illustrative, not real client financial data.

## Reproduction

Install Python 3 and Pillow (`pip install -r requirements.txt`) and FFmpeg on PATH, then run:

```bash
python animation.py --output result.mp4
```

The renderer creates 360 procedural frames at 540×960, 20 FPS, upscaling to 1080×1920 using FFmpeg's Lanczos filter. Output is an 18-second H.264 silent MP4. The source also saves cover, typo, total, save and end reference frames locally.

## Creative and sales rules

First-second question, visual cause and effect, saveable verification reminder, one offer only on the final card: **Excel Essentials** at architectbyai.com. No prices in the video. Captions and comments are supplied in `POSTING_PACKAGE.md`. No MP4 is committed to GitHub.