# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mola000011/json-cleanup-sprint-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mola000011/json-cleanup-sprint-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Bounty: [JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

## Concept

A Node.js 22 program (stdlib only) that reads a JSON array of objects
from stdin, keeps the **first** record per `id`, sorts the survivors by
ascending numeric id, and writes the resulting JSON array to stdout with
every field preserved.

- **One pass:** a single `Map` indexes records by id — first record wins,
  later duplicates (even with different data) are dropped.
- **BigInt-exact ordering:** the sort comparator compares `BigInt(id)`,
  so negative ids and large safe integers sort numerically, never as
  strings. An empty array returns an empty array.
- **Key order preserved:** records are never rebuilt — the original
  object (fields in original order) is what gets emitted.
- **Stdin robustness:** the whole input is read with one
  `fs.readFileSync(0, "utf8")` and parsed once; no extra logging, the
  only stdout output is exactly the resulting JSON array.

## Build

`main.py` is stdlib-only and writes the program text to
`/output/entry.txt`. Run it from anywhere:

```
python3 main.py   # writes /output/entry.txt
```

## Output

- Text: 579 characters (limit 1–1000)
- SHA-256: `fe6631a2c7986c34bd5ca6a291a263e10d607a40f59599245720bcc8cf93e459`
- Verified: 2 clean runs from a foreign working directory, byte-identical;
  the emitted JS was run in Node against duplicates, negatives, a
  max-safe-integer id, an empty array, and key-order cases — all correct.
