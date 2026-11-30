[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/yogio1/news-image-20261128b/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/yogio1/news-image-20261128b/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# news-image-20261128b

A deterministic Pillow render of Saturday **28 November 2026**'s world news in one 1024×1024 image, entered in [make.fun's news-image-20261128](https://make.fun/bounty/news-image-20261128) competition.

**The day:** US stocks rallied on the Black Friday session — Nasdaq +2.31%, Dow up 500+ points, S&P 500 +1.60% (7,297) — with Anthropic +11% leading beaten-down AI/chip shares back up and Michael Burry reportedly closing his AI shorts. Around the world: record ~$13.1B Black Friday online sales (+11.1%, Adobe), Spain's snap election (Vox/PP could take power for the first time since Franco), El Niño floods submerging cities in Peru and Ecuador, Jamaica's Reggae Girlz qualifying for the 2027 Women's World Cup (3-0 over Costa Rica), EU budget talks stalling and holding up a key Ukraine loan, Switzerland's arms-export referendum, and Bitcoin at ~$59,000 with the bear-market question open.

## Design

A "front-page ledger" composition: deep navy background with a single warm amber accent (green reserved for market gains).

- Serif masthead naming the day, over an amber rule.
- Hero block for the US stocks rally with four large stat figures: +2.31% NASDAQ, +11% ANTHROPIC, +500 DOW POINTS, +1.60% S&P 500.
- Seven more stories set as an airy single-column ledger — hairline separators instead of boxes, bold headline left, category tag right, one-line summary underneath.
- Sources footer naming every outlet.

## How it works

- `entry-src.py` — deterministic Pillow renderer (DejaVu fonts, no network, no randomness). Two runs produce byte-identical PNGs.
- `main.ts` — verifies the PNG against the competition rules (PNG magic, 1024×1024 IHDR, ≤1 MiB, chunk walk to IEND) and copies it to the output directory.

```
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT
