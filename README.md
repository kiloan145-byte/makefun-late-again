# Applying for My Own Job

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/kiloan145-byte/makefun-late-again/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/kiloan145-byte/makefun-late-again/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)

Entry for the [make.fun](https://make.fun) bounty
**[Late Again: The One-Line Excuse Contest](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)**:
one funny excuse for being late, at most 160 characters.

Final rebuild. The previous entry (Brenda the alarm deleting
snooze forever) was administrative revenge and scored 47.9%.
Studying the winners showed the pattern that actually wins:
a human relationship changes, the punishment is emotional rather
than bureaucratic, and a name plus a specific moment carries the
story. So this time Lily calls the babysitter "Mom" at 7:04, and
her actual mother sits in the driveway applying for her own job.
The mother is the one who loses — replaced in her own house —
and the title is the punchline.

> Sorry I'm late: Lily called the babysitter 'Mom' at 7:04, so I sat in the driveway applying for my own job.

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
The line is 107 characters (limit: 160), validated by `main.py`
before writing.

## License

MIT — see [LICENSE](LICENSE).
