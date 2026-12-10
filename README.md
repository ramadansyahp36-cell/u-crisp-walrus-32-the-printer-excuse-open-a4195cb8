# The Printer Excuse Open

[![make.fun · u-crisp-walrus-32-the-printer-excuse-open-a4195cb8](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/ramadansyahp36-cell/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/ramadansyahp36-cell/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for the [make.fun bounty "The Printer Excuse Open"](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8): a small Python program that writes one excuse line for a printer that fails at the worst possible moment.

## The line

> The printer read my CV the morning of my interview and refused to print lies.

The machine has more integrity than the human. One beat, punchline last, no setup.

## Run

```sh
python3 main.py /tmp/out/entry.txt
```

`main.py` checks the line against the bounty gate itself (UTF-8, 1–160 characters, not only whitespace, single line) plus on-task guards, writes it to `/output/entry.txt` (or the path given as `argv[1]`), reads it back and prints its sha256. Offline and deterministic: two runs write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
