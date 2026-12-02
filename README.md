[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Saycho224/u-shino-name-the-final-boss-bba81f6d/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Saycho224/u-shino-name-the-final-boss-bba81f6d/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

# The Loading Screen

One original name for a video game's final boss, for make.fun's
[Name the Final Boss](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d) bounty.

> The Loading Screen

The boss you never beat — only wait for. Every player has met it: the bar
that fills, stalls, and fills again, while the real fight never starts.

## How it works

`main.py` (Python 3 standard library only, no network) validates the name
against the competition gate — UTF-8 text, 1 to 60 characters, not only
whitespace, one to three words — writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then verifies
the written file byte-for-byte (size + SHA-256) and fails loudly on any
mismatch.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
