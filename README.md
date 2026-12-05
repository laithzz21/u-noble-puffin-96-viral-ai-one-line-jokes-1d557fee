# Viral AI One-Line Jokes

[![make.fun](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/laithzz21/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/laithzz21/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

## Entry

One original one-line joke about asking AI for a viral one-liner and receiving an overlong, disclaimer-laden thread instead, written as plain text to `entry.txt`. The line is 150 characters including its trailing newline, within the 280-character cap used by `main.py`.

## What `main.py` does

`main.py` holds the one-line entry and validates that it is a single line with no internal line separators, no control characters, and no surrounding whitespace, and that it stays within 280 characters including the trailing newline. It writes the entry plus one trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set; otherwise it uses `$MAKEFUN_OUTPUT` as a file or directory when set, then `/output/entry.txt` if `/output` exists, and otherwise `./output/entry.txt`. After writing, it reads the file back and asserts a byte-for-byte match before exiting successfully. It uses no network and writes no other files.

## How to run

```bash
python3 main.py
```

To choose the output directory explicitly:

```bash
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

## License

MIT License. See `LICENSE` for the full text.
