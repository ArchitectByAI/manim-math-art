# ArchitectByAI — AI Visual Lab — Batch 03 Video 10

**Title:** Can Two Waves Draw a Flower? **Production date:** December 1, 2026.

An original, deterministic 18s vertical Python animation visualizing a Lissajous curve. The entire trace comes from the real parametric equations

```text
x(t) = sin(3t + π/3)
y(t) = sin(4t)
0 ≤ t ≤ 2π
```

The frequency ratio 3:4 creates a closed curve with no sampled inputs or image-generation model. The video shows the curve being traced over the first ~10 seconds; mathematical insight appears at 14–16s and one featured offer, **Data Intelligence & Analytics**, at 16–18s. The first frame asks the curiosity question and displays Follow @architectbyai / Tools in bio, reflecting the December 1 audit.

**Build:** Python 3.10+, NumPy, Pillow, ffmpeg on PATH.

```bash
python -m pip install numpy Pillow
python animation.py
```

Renders original Pillow frames at 480×854 and Lanczos-upscales the H.264 delivery MP4 to 1080×1920, 20 fps, 360 frames, 18 seconds. The MP4 and QA snapshots are for private posting; GitHub contains reproducible source and posting package, not the video asset. No audio is included (silent-by-design). No third-party footage, quotes, or proprietary media is used.

**QA:** ffprobe dimensions/duration/frame count; full ffmpeg decode; inspect first-frame hook/early follow text, evolving Lissajous trace, save card, and single-offer end frame. Handset playback is reserved for the founder. Do not claim engagement or posting without evidence.