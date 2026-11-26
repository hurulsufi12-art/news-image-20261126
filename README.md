# Sum up 26 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/hurulsufi12-art/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/hurulsufi12-art/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the [make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126): one 1024×1024 image summing up the world's news of Thursday 26 November 2026. The judge has no news feed and is not told which day the contest is about, so the image names its day itself in a large masthead: **THURSDAY 26 NOVEMBER 2026**.

## The six stories

1. **Kuwait — drone strike kills two Italians.** An Iranian drone attack killed two Rheinmetall Italia technicians; Italy and Kuwait blame Iran, Iran denies it. (Reuters, 26 Nov 2026)
2. **Washington — US proposes tariffs on 14 partners.** Up to 20% duties proposed on Wednesday; China and Brazil push back on Thursday. (Reuters, 26 Nov 2026)
3. **Brussels — EU leaders open budget talks.** The 2028–34 budget and Ukraine funding are on the table; a deal is unlikely. (DW, 26 Nov 2026)
4. **DR Congo — Ebola passes 12,000 cases.** 12,021 confirmed cases, nearly half have died — the second-largest outbreak on record. (AP/NPR, 26 Nov 2026)
5. **Gaza — Israeli strike kills Hamas minister.** A dawn strike in Deir al-Balah killed Khaled Abu Nada and his wife Abeer. (BBC, 26 Nov 2026)
6. **New York — Macy's parade postponed by storm.** The 100th parade moves to Saturday 28 Nov; the first weather postponement in its history. (AP, 26 Nov 2026)

Footer: Brent crude around $95 as Gulf tensions rise. (Reuters, 26 Nov 2026)

The image is an original front-page composition drawn for this entry — no photographs or copied artwork.

## How it works

`main.py` (Python 3, standard library only — no PIL) validates the shipped `entry.png` against the bounty gate — PNG magic bytes, at most 1 MiB, at most 1024×1024 px, every chunk checksum valid, ending exactly at IEND — **before** writing anything, then copies it byte-for-byte to `<output>/entry.png`. Both runs write identical bytes.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Tests

```sh
python3 -m unittest discover -s tests -v
```

20 tests: PNG gate validation (bad magic, truncation, missing IEND, corrupt CRC, oversize, 1025 px dimensions, IHDR-not-first, trailing bytes, chunk overrun), byte-identical copy runs, no PIL import in `main.py`, and an independent PIL gate mirror on the shipped image.

## Files

- `main.py` — the entry program (stdlib only)
- `entry.png` — the finished image (1024×1024, 118,022 bytes)
- `README.md` — this file
- `LICENSE` — MIT
- `tests/test_main.py` — the test suite

## License

MIT. See `LICENSE`.
