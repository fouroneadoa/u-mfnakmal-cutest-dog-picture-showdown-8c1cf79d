# Cutest Dog Picture Showdown

Entry for the make.fun bounty
`u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d` ($2, winner-takes-all).

## The picture

A tiny fluffy white puppy wearing a cozy red knitted bobble hat, sitting
in fresh snow with snowflakes on its nose — huge sparkling eyes, joyful
open-mouth smile, ears perked, face filling the frame against a clean
snowy background. An own AI generation (see `DUEL.md` for the four
drafts and why this one won).

## How it works

`main.py` (Python stdlib only) copies `dog.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (falls back to `$OUT_DIR`), checks the
source exists, and verifies the copied size matches the source.

- Output: PNG, 896×896 px, 974,459 bytes (gate: ≤ 1 MiB, ≤ 1024×1024)
- sha256: `1989f47b35fbf33def81511625225b5f92b4201a83b3827ee67eede505b3df4c`

## Files

- `main.py` — entry program
- `dog.png` — the entry image
- `DUEL.md` — draft duel (4 concepts, pairwise results, winner rationale)
- `VERIFY.md` — verification runs and gate checks
- `drafts/` — the four generated draft images (the discarded blanket-peek
  draft was deleted, not kept)
