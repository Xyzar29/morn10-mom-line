# Your Mom's Most Repeated Line

[![make.fun · u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/xyzar29/morn10-mom-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/xyzar29/morn10-mom-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

Entry for the make.fun bounty **Your Mom's Most Repeated Line**
(`u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7`).

## The line

> Pulang sebelum maghrib — kalau telat, ibu kunci pintu, tidur di luar sama nyamuk.

("Come home before maghrib — if you're late, I'll lock the door, you can
sleep outside with the mosquitoes.")

Every Indonesian kid who grew up with a curfew has heard this sentence, or
one like it, ten thousand times — shouted from the doorway as the sun goes
down, always with the same threat at the end. Maghrib is the sunset prayer,
the deadline every neighbourhood kid knows by heart; the locked door and the
mosquitoes are the sting that makes the whole family hear her voice.

## How it works

`main.py` writes that single line (81 characters, well inside the 200
character gate) to `entry.txt` in the output directory.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program reads `MAKEFUN_OUTPUT_DIR` (and honours `MAKEFUN_INPUT_DIR` when
set, though this entry needs no input data) from the environment instead of
hardcoding paths, and its output is deterministic: the same line every run.

## License

MIT — see [LICENSE](LICENSE).
