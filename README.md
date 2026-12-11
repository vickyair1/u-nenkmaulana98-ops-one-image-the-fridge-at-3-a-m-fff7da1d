# One Image: The Fridge at 3 A.M. — Hide-and-Seek Night

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/vickyair1/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/vickyair1/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the make.fun bounty **One Image: The Fridge at 3 A.M.**:
https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d

At 3 a.m. the food plays hide-and-seek. The cheese counts with its hands
over its eyes. The pickle hides properly behind the jam jar, the egg
hides properly under a lettuce leaf — and the watermelon, the biggest
food in the fridge, hides behind a milk carton a quarter of its size,
eyes squeezed shut, giving a thumbs-up. Nobody can see it. Obviously.

## The entry

- `entry.png` — the picture, 1024×1024, drawn entirely in code
- `main.py` — the program: validates `entry.png` against the gate limits
  and copies it to `/output/entry.png` (Python standard library only)
- `draw.py` — the generator that draws the picture with Pillow at 2× and
  downscales it; deterministic, no randomness, no network

Run it locally: `python3 draw.py entry.png`, then
`mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
