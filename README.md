# Thursday 3 December 2026, summed up in one picture

![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/vivivexa/news-image-20261203-v4/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/vivivexa/news-image-20261203-v4/reward.svg)

This repository holds an entry for the
[make.fun bounty news-image-20261203](https://make.fun/bounty/news-image-20261203):
a single 1024×1024 front page that sums up the world news of
**Thursday 3 December 2026**.

## Inside the picture

- Thirty-one stories that happened or first broke on that Thursday (any time
  zone), spread over twelve regions.
- Three leads carry large drawn scenes plus a "why it matters" line; ten
  further stories get pictured cards; eighteen more run as sourced briefs.
- A numbers band across the top ties its six figures to the matching cards.
- A pin map (pins 1–13) places every pictured story on the globe.
- Each story names its source and carries a status label: OFFICIAL for
  authority or data releases, CONFIRMED for two or more outlets, REPORTED
  for attributed claims, CLAIM for unverified ones.
- A NOT-THURSDAY strip lists the near-miss stories deliberately excluded —
  the Mauritania boat sinking of 1 December among them — so the one-day
  discipline is shown, not merely asserted.
- All scenes are drawn editorial artwork in full colour, never photographs.
  Times are UTC. A footer restates the rule every story above the
  NOT-THURSDAY strip obeys: it happened, or first broke, on Thursday
  3 December 2026.

## Running it

`main.py` needs only Python 3.13's standard library. It checks `entry.png`
chunk by chunk (signature, CRCs, dimensions, the 1 MiB and 1024×1024 caps)
and then copies the file unchanged to `/output/entry.png` — or to
`$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set. The committed
image weighs 218,814 bytes; keeping it full-colour is what lets the scenes
stay rich and readable at thumbnail size.

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see `LICENSE`.
