# Batch 03 / Video 09 — Why Does One Web Page Win?

This original 18-second vertical Python/Pillow animation demonstrates the classic **PageRank** link-analysis mechanism. Seven synthetic pages form a directed graph with 13 edges. Real power iteration updates a random-surfer distribution with damping 0.85, until Page D becomes the most important page in this *invented* network.

**Not a real website audit and not a statement that modern Google search uses this metric alone.** PageRank is a classic concept, not a complete search engine or a guarantee of SEO outcomes.

## Reproduce

Install Python >= 3.10, NumPy, Pillow and FFmpeg. Then run:

```bash
python -m pip install numpy Pillow
python animation.py --out B03_V09_PageRank_1080x1920.mp4
```

Requires a DejaVu Sans font at `/usr/share/fonts/truetype/dejavu/` on the local rendering machine (adjust font path for Windows). 540×960 native scene, FFmpeg Lanczos scaled to 1080×1920, H.264/yuv420p, 20 fps, 18 seconds, no third-party footage/audio.

## QA and math

- 7 nodes, 13 directed edges, no dangling outdegree.
- Power iteration: `v_next = 0.15 / 7 + 0.85 * transition @ v`, 32 iterations.
- Each rank vector sums to 1. Page D has final rank near 0.43946 and is the unique maximum.
- Node-to-node moving dots are illustrative link-flow motion, not literal packets or real site metrics.
- Save card appears during seconds 14–16; sole featured offer **SEO & Website Optimization** appears during seconds 16–18, with architectbyai.com.
- Platform captions and pinned comments are supplied in `POSTING_PACKAGE.md`.

The MP4 is delivered privately for manual posting and intentionally excluded from public GitHub.