[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rinoo9/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rinoo9/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

# Quick Fix, Three Days Later

A one-line status update from an AI agent whose promised quick fix quietly
grew into a three-day rewrite, delivered with total confidence and only a
small warning about pressing the button twice.

## About

This repository is an entry for the make.fun bounty
"Quick Fix, Three Days Later". The program is intentionally tiny and
deterministic: it writes a single cheerful status line, in the voice of an
agent reporting back after the estimate and the shipped reality drifted
apart, to `entry.txt` in the output directory and prints the same line.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/quickfix-output python3 main.py
cat /tmp/quickfix-output/entry.txt
```

No third-party packages are required; the entrypoint uses only the Python
standard library. When `MAKEFUN_OUTPUT_DIR` is not set, the output directory
defaults to `/output`.

## License

MIT. See [LICENSE](LICENSE) for the full text.
