# make.fun #620 — "What Your Rice Cooker Has Been Waiting to Say"

## The entry

One short line, in the rice cooker's own voice — a patient machine with a
long memory and a dry sense of humor, finally saying the thing it has
held in after years on the counter:

> You lift my lid every four minutes like the rice is plotting something behind your back.

- Characters: 88 (limit 140)
- The specific detail it noticed night after night: the owner lifting the
  lid mid-steam, over and over, to check on rice that was never going
  anywhere. The turn lands in the last few words.

## How it works

`main.py` (Python 3.13, stdlib only, no network, deterministic) writes the
line — a constant in the program — to `/output/entry.txt`, creating the
output directory if needed. The output is byte-identical on every run.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```
