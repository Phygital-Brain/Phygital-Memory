"""Date search: a time phrase in the question ("last week", "in September") lifts notes dated inside that time.
The first checks use a fixed day. The search checks use two made-up notes in a throwaway memory.

Run: uv run python test_date_search.py
"""
import datetime as dt
import shutil
import tempfile
from pathlib import Path

from phygital_memory.engram_lib.search import date_range
from phygital_memory.memory import Memory

ok = []
D = dt.date
TODAY = D(2026, 11, 23)  # a Monday


def check(cond, what):
    ok.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + what)


def days(q, today=TODAY):
    rng, rest = date_range(q, today)
    if rng is None:
        return None, rest
    a, b = (dt.datetime.fromtimestamp(x).date() for x in rng)
    return (a, b - dt.timedelta(days=1)), rest


for q, today, want in (
    ("notes from today", TODAY, (TODAY, TODAY)),
    ("what happened yesterday", TODAY, (D(2026, 11, 22), D(2026, 11, 22))),
    ("this week", TODAY, (TODAY, TODAY)),
    ("last week", TODAY, (D(2026, 11, 16), D(2026, 11, 22))),
    ("this month", TODAY, (D(2026, 11, 1), TODAY)),
    ("last month", D(2027, 1, 10), (D(2026, 12, 1), D(2026, 12, 31))),
    ("last 10 days", TODAY, (D(2026, 11, 13), TODAY)),
    ("past 2 weeks", TODAY, (D(2026, 11, 9), TODAY)),
    ("pitch in September", TODAY, (D(2026, 9, 1), D(2026, 9, 30))),
    ("in December", TODAY, (D(2025, 12, 1), D(2025, 12, 31))),
    ("May 2026 invoices", TODAY, (D(2026, 5, 1), D(2026, 5, 31))),
    ("in February 2028", TODAY, (D(2028, 2, 1), D(2028, 2, 29))),
):
    check(days(q, today)[0] == want, f"'{q}' on {today} gives the right days")
for q in ("I may need a march", "cover drafts"):
    check(days(q) == (None, q), f"'{q}' is not read as a date")
check(days("pitch drafts last week")[1] == "pitch drafts", "the time words leave the question")
for q in ("in May 0000", "in December 9999"):
    try:
        date_range(q, TODAY)
        check(True, f"'{q}' does not stop the search")
    except Exception as e:
        check(False, f"'{q}' does not stop the search ({type(e).__name__}: {e})")

tmp = Path(tempfile.mkdtemp(prefix="pm-date-"))
try:
    Memory.create(tmp / "m", "test password 1")
    m = Memory(tmp / "m")
    m.unlock("test password 1")
    today = D.today()
    last_month = (today.replace(day=1) - dt.timedelta(days=1)).replace(day=10)
    for name, when in (("old-plan", last_month), ("new-plan", today)):
        m.save(f"Projects/{name}.md", f"---\ndate: {when.isoformat()}\n---\n\n## Garden plan\n\nWhere the tomato beds go.\n")
    first = lambda q: m.search(q)[0]["path"]
    check(first("tomato beds") == "Projects/new-plan.md", "no time words: the newer note comes first")
    check(first("tomato beds last month") == "Projects/old-plan.md", "'last month': the note from last month comes first")
    check(len(m.search("tomato beds last month")) == 2, "the other note is still found")
    check(isinstance(m.search("last month"), list), "a question with only time words does not stop the search")
    m.cfg["date_search"]["enabled"] = False
    check(first("tomato beds last month") == "Projects/new-plan.md", "switched off: the newer note comes first again")
    m.lock()
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{sum(ok)} of {len(ok)} passed")
raise SystemExit(not all(ok))
