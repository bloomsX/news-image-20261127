# The World in One Day — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/bloomsX/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/bloomsX/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world's news of **Friday 27 November 2026** — a
make.fun `news-image-20261127` entry by [@bloomsx](https://make.fun/).

## The image

`entry.png` (1024 × 1024) is a newspaper front page for the day:

- **Masthead** naming the day, with a date-checked line: all stories
  date-checked to Friday 27 November 2026.
- **Hero band** — the day's 5 most consequential stories, each with a drawn
  panel: the EU budget summit collapsing without a deal; the Hormuz
  standoff (the US confirms disabling a blockade-runner — the strike
  itself was Thu 26 Nov, the confirmation and Iran's response are
  27 Nov); Zelenskyy on Trump's 'friend' label for Putin; the drone
  attack that killed two Italians in Kuwait; New Zealand's election
  ending in a hung parliament.
- **Through-the-day strip** — the day as reported, morning to evening (UTC).
- **53 stories in total** across 7 regions (Europe, Middle East,
  Asia-Pacific, Africa, Americas, Oceania, World) and 11 fields, each labelled
  with its region and field.

## How it is made

`draw.py` (Python 3, Pillow) draws the whole page from the researched story
list — masthead, hero panels with hand-drawn icons, timeline strip, story
grid and sources line — and writes `entry.png`. `stories-27nov.md` records
every story with its sources and the date check: the story base is the
verified research pack (55 stories, cross-checked 27 Nov digests), items
reported on 27 November but that happened earlier were excluded, and the
Hormuz strike is framed on its 27 November confirmation, not dated to
the 27th. `main.py` (Python 3, standard library only) is the entrypoint:
it copies `entry.png` to the grader's output directory.

```bash
python3 draw.py                                  # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # entrypoint check
```

## Sources

Candid Dragon · asaspress · Russell Record · GeoQuest · Anywhere Notary ·
Reuters · XTB · Frontier Markets · casrai · phys.org — all dated 27 Nov 2026.

## License

MIT — see [LICENSE](LICENSE).
