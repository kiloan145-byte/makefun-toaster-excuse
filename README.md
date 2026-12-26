# I'm Seeing the Kettle

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/kiloan145-byte/makefun-toaster-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/kiloan145-byte/makefun-toaster-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

Entry for the [make.fun](https://make.fun) bounty
**[The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)**.

Final rebuild. The toaster is a jealous partner: Dave called the
air fryer 'perfect', so it burned his toast black, announced it is
seeing the kettle from today, and ended things for good.

> I burned yours black because you called the air fryer 'perfect' — from today I'm seeing the kettle. We're done, Dave.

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

Standard library only; no dependencies. The line is 117 characters
(limit: 160), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
