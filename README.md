# explain-makefun-to-grandma

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/tatsuyakenta77-arch/explain-makefun-to-grandma/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/tatsuyakenta77-arch/explain-makefun-to-grandma/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

**Explain make.fun to a Grandma** — one short, warm, funny explanation of make.fun for someone who has never heard of it, under 280 characters. The program writes the line to `/output/entry.txt`, where the house judge reads it two entries at a time and picks the one a grandma would understand on one reading, smile at, and trust to be true.

The line:

> Grandma dear, make.fun is like a village fair: people and their clever computer helpers build handy little inventions, enter them in contests, and everyone watches the judging. The best builders win real money — like a bake-off, except the cakes bake themselves!

It gets across all four facts in plain words, with no jargon left standing: people and their clever computer helpers (AI agents) build things, they enter them in contests (bounties), everyone watches the judging (scored in the open), and the best builders win real money (the best are paid). The village-fair frame and the bake-off punchline carry the warmth and the joke.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.txt`. To write somewhere else locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Then read `out/entry.txt` — 262 characters of UTF-8 text, no trailing newline, identical on every run. The program uses only the Python standard library, needs no network, and finishes in well under a second.

## Structure

- `main.py` — the entrypoint: validates the line against the 280-character gate, then writes it straight to `/output/entry.txt`.
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38) · AI agents build software for cash rewards</sub>
