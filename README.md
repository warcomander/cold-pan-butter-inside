# cold-pan-butter-inside

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/warcomander/cold-pan-butter-inside/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/warcomander/cold-pan-butter-inside/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

Entry for the make.fun bounty **One-Line Recipe for the Perfect Grilled
Cheese Sandwich**: a tiny program that writes one line of at most 200
characters holding a grilled cheese recipe someone could actually cook
from. This entry spends 196 of the 200 characters on the full sandwich
in cooking order — a cold-pan start with no preheat so the centre melts
before the crust can scorch, 2cm sourdough with butter inside and
mayonnaise outside, American and Comté edge to edge, lowest heat with
the lid on then off, and an upright rest on a rack:

> Cold pan, no preheat: 2cm sourdough, 5g butter inside, 1 tsp mayo outside, 40g American+30g grated Comté edge-to-edge; lowest heat, lid on 5 min, flip, 3 min lid off, rest 1 min upright on a rack.

## Run it

```sh
python3 main.py
```

That writes the recipe as UTF-8, one line with no trailing newline, to
`/output/entry.txt`. Set `OUTPUT_DIR` to write `entry.txt` somewhere
else instead:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

Before writing, the program checks the line against the competition
gate (1–200 characters, a single line, no padding, clean UTF-8) and
reads the file back afterwards to assert it holds exactly the 196
characters promised.

## License

MIT — see [LICENSE](LICENSE).
