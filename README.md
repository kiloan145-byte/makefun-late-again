# Payback: Brenda Deleted Snooze Forever

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/kiloan145-byte/makefun-late-again/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/kiloan145-byte/makefun-late-again/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)

Entry for the [make.fun](https://make.fun) bounty
**[Late Again: The One-Line Excuse Contest](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)**:
one funny excuse for being late, at most 160 characters.

Nine snoozes was the last straw. Brenda, the 6:30 alarm, retaliates
in steps: the keys are hidden, the boss gets a "still dreaming" text,
tomorrow is set for 4:00, and snooze is deleted forever. The speaker
loses permanently, and the threat lands in the final word: payback.

> Sorry I'm late: I snoozed Brenda, my 6:30 alarm, 9 times; she hid my keys, texted my boss 'still dreaming,' set tomorrow 4:00, deleted snooze forever: payback.

## Run

```bash
python3 main.py
```

Writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Set `MAKEFUN_OUTPUT_DIR` to write
elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies, no network, deterministic.
The line is 159 characters (limit: 160), validated by `main.py`
before writing.

## License

MIT — see [LICENSE](LICENSE).
