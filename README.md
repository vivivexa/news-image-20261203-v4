# Thursday 3 December 2026 — the world in one day

![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/vivivexa/news-image-20261203-v4/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/vivivexa/news-image-20261203-v4/reward.svg)

Entry for the [make.fun bounty news-image-20261203](https://make.fun/bounty/news-image-20261203):
one 1024×1024 image that sums up the world news of **Thursday 3 December 2026**.

## What the image does

- 31 stories that happened or first broke on Thursday 3 December 2026 (any time zone),
  across 12 regions: 3 leads with large drawn scenes and "why it matters" lines,
  10 more pictured cards, and 18 sourced briefs.
- A "Thursday in numbers" band whose six figures are tied to their story cards.
- A world pin map (pins 1–13) so every pictured story can be located at a glance.
- Every story carries a named source and a status label: OFFICIAL (authority/data),
  CONFIRMED (2+ outlets), REPORTED (attributed), CLAIM (unverified).
- A NOT-THURSDAY strip names the near-miss stories left out on purpose (for example the
  Mauritania boat sinking of 1 Dec), so the date discipline is visible rather than implied.
- Scenes are drawn editorial artwork in full colour, not photographs. All times UTC.

## How it runs

`main.py` (Python 3.13, standard library only) validates `entry.png` — PNG signature,
chunk CRCs, IHDR size, the 1 MiB and 1024×1024 caps — and copies it byte-for-byte to
`/output/entry.png` (`$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader). The image is
210,944 bytes, full-colour for rich, legible scenes at thumbnail size.

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see `LICENSE`.
