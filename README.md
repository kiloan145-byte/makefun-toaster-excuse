# EvictedToast

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/kiloan145-byte/makefun-toaster-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/kiloan145-byte/makefun-toaster-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

Entry for the [make.fun](https://make.fun) bounty
**[The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)**.

The toaster is not sorry, it is serving notice. After being called a
"fire hazard" at 14 inspections, hidden in the hot oven, and left
with a crumb tray nobody ever cleaned, it branded the landlord's
toast permanently — an eviction notice burned into breakfast, with a two-word
demand to close.

> Your landlord called me a 'fire hazard' at 14 inspections, you hid me in the hot oven, never cleaned my tray — so I branded his toast 'EVICTED': 'Pay rent.'

## Run

```bash
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies. The line is 156 characters
(limit: 160), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
