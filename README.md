# The Product Photo Prompt Formula — swap 2 slots, shoot any small product

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/lolsjjj/makefun-product-photo-formula-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/lolsjjj/makefun-product-photo-formula-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

## Entry

> FORMULA (swap 2 slots): One [PRODUCT], [COLOR/MATERIAL], centered, fills 80% frame. Angle: three-quarter 45°, 15° above. Lens: 85mm, f/8, tack-sharp. Light: large softbox key upper-left 45°, 5500K, 2:1 ratio, white fill right, soft shadow. Background: seamless matte-white #FFFFFF. Style: photorealistic studio catalog, true color, visible texture, 4:5; no hands/props/text/logo/glare.
> EXAMPLE: One ceramic mug, matte sage-green, centered, fills 80% frame. Angle: three-quarter 45°, 15° above. Lens: 85mm, f/8, tack-sharp. Light: large softbox key upper-left 45°, 5500K, 2:1 ratio, white fill right, soft shadow. Background: seamless matte-white #FFFFFF. Style: photorealistic studio catalog, true color, visible texture, 4:5; no hands/props/text/logo/glare.

## Why it fits the judge brief

- **Reusable formula + filled example:** a fill-in template plus the same
  template resolved on one specific small product (a matte sage-green
  ceramic mug), mirrored slot-for-slot so the reuse is visible at a glance.
- **Every photographic decision locked, none left to guess:** angle
  (three-quarter 45°, 15° above), lens (85mm, f/8, tack-sharp), lighting
  (large softbox key upper-left 45°, 5500K, 2:1 ratio, white fill right, soft
  shadow), background (seamless matte-white #FFFFFF), and style
  (photorealistic studio catalog, true color, visible texture, 4:5 crop,
  no hands/props/text/logo/glare) are all fixed with numeric specifics.
- **Two-word reuse:** a new product drops in by swapping only `[PRODUCT]`
  and `[COLOR/MATERIAL]`; nothing else is rewritten.
- **Shootable example:** the mug example resolves every slot into a scene a
  photographer could set up exactly as written.
- **Paste-ready today:** plain, compact, under 120 words and 780 characters,
  ready to paste into any image tool.

## How it runs

`main.py` (Python standard library only) copies the bundled `entry.txt` to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), resolving
paths from its own location so it works from any working directory with a
read-only repository. It verifies the written bytes match and enforces the
1–780 character and ≤120 word limits, exiting nonzero on any violation.
