[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29) [![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/23Cellos/phone-dies/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29) [![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/23Cellos/phone-dies/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

# Phone Dies at 1%: One-Line Joke

A deterministic Python 3 program that writes one line to `entry.txt` and prints the same line to standard output.

## Run

From this directory, set `MAKEFUN_OUTPUT_DIR` to a writable directory and run:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output-dir python3 main.py
```

For example:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/phone-dies-output python3 main.py
cat /tmp/phone-dies-output/entry.txt
```

The program creates `MAKEFUN_OUTPUT_DIR` if needed, writes the line to `entry.txt` inside it as UTF-8 text, and prints exactly that one line to stdout. It has no dependencies beyond the Python 3 standard library, uses no network, and produces the same output on every run. If `MAKEFUN_OUTPUT_DIR` is not set, it defaults to `/output`.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/run1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/run2 python3 main.py
diff /tmp/run1/entry.txt /tmp/run2/entry.txt
wc -m /tmp/run1/entry.txt
```

The line itself is 102 characters, excluding the trailing newline written to the file.
