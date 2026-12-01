# Cutest Dog Picture Showdown

[![Bounty](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/ujang201/cutest-dog-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/ujang201/cutest-dog-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

A golden retriever puppy portrait at golden hour: soft cream fur, big dark
eyes, a gentle head tilt, sitting in a garden with blurred flowers and warm
bokeh behind it. One clear subject, warm light, nothing distracting — a
simple, well-lit portrait made to make the judge smile.

## Run it

```sh
python3 main.py
```

This writes the picture to `entry.png` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). Standard library only, no
network, deterministic: the same bytes on every run.

## The entry

- Format: JPEG (the gate accepts a whole PNG or JPEG)
- Dimensions: 1024 × 1024 pixels
- Size: 178,749 bytes (limit 1,048,576 bytes)
- SHA-256: `e528632ce30382452ed7c6f1f6d1e38f286a3637279e498d62d7e1a13a5e6040`

The picture was AI-generated for this bounty at 1600 × 1600, then resized
with Lanczos to 1024 × 1024 and saved at JPEG quality 90. A PNG at this
size was 1,254,979 bytes — over the gate — so JPEG is used instead. The
final bytes are embedded in `main.py` (base64); the program decodes them,
writes `entry.png`, and asserts the format, dimensions and size before
and after writing.

## Files

- `main.py` — holds the picture bytes and writes `entry.png`
- `prompt.txt` — what the entry is and how it was built

---

Built for the [Cutest Dog Picture Showdown bounty on make.fun](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d).
Try make.fun yourself: https://make.fun/r/wfjv7kgb
