# Verify — Cutest Dog Picture Showdown

Entry image: `dog.png` (own generation, draft b2 — white puppy in a red
knitted bobble hat in snow), resized with ffmpeg from 1600×1600 to
896×896 (1024×1024 source PNG exceeded the 1 MiB gate at that size).

## Entry file

- sha256: `1989f47b35fbf33def81511625225b5f92b4201a83b3827ee67eede505b3df4c`
- size: 974,459 bytes (gate: ≤ 1,048,576) ✓
- dimensions: 896 × 896 px (gate: ≤ 1024 × 1024) ✓
- format: PNG (valid signature) ✓

## Program runs (stdlib only, `main.py`)

`main.py` copies `dog.png` → `$MAKEFUN_OUTPUT_DIR/entry.png`,
falling back to `$OUT_DIR`. It checks the source exists and verifies the
copied size matches the source.

| Run | Env | Output sha256 |
|-----|-----|---------------|
| 1 | only `MAKEFUN_OUTPUT_DIR=/tmp/v1` | `1989f47b…3df4c` ✓ |
| 2 | only `MAKEFUN_OUTPUT_DIR=/tmp/v1` (repeat) | `1989f47b…3df4c` ✓ |
| 3 | only `OUT_DIR=/tmp/v2` | `1989f47b…3df4c` ✓ |

All three runs produce `entry.png` byte-identical to `dog.png`
(same sha256, 974,459 bytes, 896×896).

## Visual check at 480px

Viewed the actual output (`/tmp/v1/entry.png` scaled to 480×480):
dog centred, face fills the frame, huge dark eyes and joyful open-mouth
smile read clearly, red hat pops against white fur and snow, clean
background, no distracting detail, no text in the image.
