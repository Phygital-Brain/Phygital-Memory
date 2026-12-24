"""Paste a web table: a | or \\| inside a cell stays in that cell. Needs node and the frontend's libraries
(cd core/frontend && npm ci). Uses the editor's own Markdown reader to count the cells.

Run: uv run python test_paste_table.py
"""
import json
import subprocess
import tempfile
from pathlib import Path

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"
ok = []


def check(cond, what):
    ok.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + what)


# A tiny stand-in for the browser's page: only what the table code reads.
ENTRY = r"""
import { htmlToMarkdown } from "./src/ed/paste.js";
import { parser, Table } from "@lezer/markdown";
const text = (s) => ({ nodeType: 3, nodeValue: s });
const el = (tagName, ...kids) => {
  const e = { nodeType: 1, tagName, childNodes: kids, children: kids.filter((k) => k.nodeType === 1), getAttribute: () => null };
  kids.forEach((k) => { k.parent = e; });
  e.closest = () => { let n = e; while (n.tagName !== "TABLE") n = n.parent; return n; };
  e.querySelectorAll = () => e.children;
  return e;
};
const reader = parser.configure([Table]);
const cells = JSON.parse(process.argv[2]);
console.log(JSON.stringify(cells.map((c) => {
  const row = (tag, a, b) => el("TR", el(tag, text(a)), el(tag, text(b)));
  const body = el("BODY", el("TABLE", row("TH", "one", "two"), row("TD", c, "x")));
  const md = htmlToMarkdown("", { parseFromString: () => ({ body }) });
  let count = 0;
  reader.parse(md).iterate({ enter: (n) => { if (n.name === "TableCell") count++; } });
  return [md.split("\n")[2], count];
})));
"""
CASES = {
    "a|b": r"| a\|b | x |",
    r"a\|b": r"| a\\\|b | x |",
    r"a\\|b": r"| a\\\\\|b | x |",
    r"C:\notes": r"| C:\notes | x |",
    "plain": "| plain | x |",
}

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "check.mjs"
    build = "import * as e from 'esbuild'; await e.build({ stdin: { contents: process.argv[1], resolveDir: '.' }, " \
            "bundle: true, platform: 'node', format: 'esm', outfile: process.argv[2] });"
    subprocess.run(["node", "--input-type=module", "-e", build, ENTRY, str(out)], cwd=FRONTEND, check=True, timeout=60)
    r = subprocess.run(["node", str(out), json.dumps(list(CASES))], capture_output=True, text=True, check=True, timeout=60)

for (cell, want), (line, count) in zip(CASES.items(), json.loads(r.stdout)):
    check(line == want, f"{cell} is written as {want}")
    check(count == 4, f"{cell}: 2 rows of 2 cells")

print(f"\n{sum(ok)} of {len(ok)} passed")
raise SystemExit(0 if all(ok) else 1)
