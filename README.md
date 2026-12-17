# cold-brew-formula-353

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/chuen4802-rgb/cold-brew-formula-353/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/chuen4802-rgb/cold-brew-formula-353/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A one-line cold brew concentrate formula, written by `main.py` to
`/output/entry.txt`. The program uses only the Python standard library,
needs no network, and always writes the same text.

## Why these numbers

The batch starts at 100 grams of coffee to 800 grams of water. Round
weights are easy to scale up or down on a kitchen scale, and that 1:8
strength makes a true concentrate rather than a ready-to-drink brew, so
it keeps well in the fridge and leaves room to adjust the final cup.
Cutting it with an equal part of water brings the drinking strength back
into a familiar range, roughly like a normal filter coffee, without
tasting thin over ice.

A coarse, sea-salt-sized grind is the safeguard against over-extraction:
fine particles give up bitter compounds quickly during a long soak,
while coarse grounds extract slowly and strain cleanly through paper.
Sixteen hours at room temperature is long enough for sweetness and body
to develop, but stopping there, and straining promptly, keeps the
harsher, woody notes from taking over.

The small dose of salt is deliberate, not seasoning. At one gram in the
full batch it stays well below anything you could taste as saltiness,
yet sodium is known to soften how bitterness registers, so the cup
reads rounder and sweeter. Covering the steep keeps dust and fridge or
kitchen odors out, and serving over ice after dilution keeps the final
drink cold without watering it down further.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
