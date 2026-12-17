"""JSON Cleanup Sprint entry: emit a Node.js 22 program as text.

The grader runs this file and reads /output/entry.txt (UTF-8, 1-1000
characters). The text it must hold is a Node.js 22 program that reads a
JSON array of objects from stdin, keeps the first record per id, sorts
the survivors by ascending numeric id, and writes the JSON array to
stdout with every field preserved.
"""

import os

JS_PROGRAM = """// Keep the first record per id, sort by ascending numeric id.
const fs = require("fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map(); // one pass: id -> first record seen
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
const unique = [...firstById.values()];
// BigInt compare: numeric order for negatives and large safe integers.
unique.sort((a, b) => {
  const x = BigInt(a.id), y = BigInt(b.id);
  return x < y ? -1 : x > y ? 1 : 0;
});
process.stdout.write(JSON.stringify(unique));
"""


def main():
    # The emitted text is the entry itself: plain JS source, no extra
    # logging, so the judge weighs exactly this program.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JS_PROGRAM)


if __name__ == "__main__":
    main()
