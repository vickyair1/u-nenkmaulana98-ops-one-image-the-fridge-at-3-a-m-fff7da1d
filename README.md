# One Image: The Fridge at 3 A.M. — Take the Pickle

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/vickyair1/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/vickyair1/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the make.fun bounty **One Image: The Fridge at 3 A.M.**:
https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d

3 a.m. A giant hand reaches into the fridge, and the milk-carton night
guard and the cake slice make the same instant decision: shove the
terrified pickle toward it. Take him, not us. The clock says 3.

## The entry

- `entry.png` — the picture, 1024×1024
- `main.py` — the program: validates `entry.png` against the gate limits
  (whole PNG or JPEG, ≤1 MiB, ≤1024×1024) and writes it to
  `/output/entry.png` (Python standard library only, byte-identical
  every run)
- `make_entry.py` — the deterministic finishing step that produced
  `entry.png` from the source render (downscale + JPEG encode)

Run it locally: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
