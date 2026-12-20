"""Consistency checks on the deliverables. Exit code 1 if anything is wrong.

    python3 tools/validate.py
"""
import csv
import pathlib
import re
import sys
import zipfile

sys.dont_write_bytecode = True
from bugs import BUGS, FEATURE_REQUESTS, IMPROVEMENTS, OBSERVATIONS
from cases import CASES
from results import RESULTS

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".sandbox", ".venv", ".git", "node_modules"}
problems = []


def check(ok, message):
    if not ok:
        problems.append(message)


ids = [c["id"] for c in CASES]
check(len(ids) == len(set(ids)), "duplicate test case ids")
check(len(ids) >= 25, "fewer than 25 test cases")
for c in CASES:
    for field in ("scenario", "preconditions", "steps", "expected"):
        check(c[field], f"{c['id']}: empty {field}")
    r = RESULTS.get(c["id"])
    if not r:
        problems.append(f"{c['id']}: no result")
        continue
    check(r["status"] in ("Pass", "Fail", "Blocked"), f"{c['id']}: bad status {r['status']}")
    check(r["actual"], f"{c['id']}: empty actual result")
    check(r["status"] == "Blocked" or r["evidence"], f"{c['id']}: {r['status']} without evidence")
    check(r["status"] != "Fail" or r["refs"], f"{c['id']}: Fail without a bug or improvement")
    for e in r["evidence"]:
        check((ROOT / "evidence" / e).is_file(), f"{c['id']}: missing evidence {e}")

known = {b["id"] for b in BUGS} | {i[0] for i in IMPROVEMENTS} | {f[0] for f in FEATURE_REQUESTS} | {o[0] for o in OBSERVATIONS}
for cid, r in RESULTS.items():
    for ref in r["refs"]:
        check(ref in known, f"{cid}: unknown reference {ref}")

for b in BUGS:
    for field in ("title", "description", "steps", "expected", "actual", "severity", "priority", "reproducibility"):
        check(b[field], f"{b['id']}: empty {field}")
    check(b["evidence"], f"{b['id']}: no evidence")
    for e in b["evidence"]:
        check((ROOT / "evidence" / e).is_file(), f"{b['id']}: missing evidence {e}")
    for cid in b["cases"]:
        check(cid in ids, f"{b['id']}: unknown case {cid}")
    check(any(b["id"] in RESULTS[c]["refs"] for c in b["cases"] if c in RESULTS),
          f"{b['id']}: none of its cases links back")

used = {e for r in RESULTS.values() for e in r["evidence"]} | {e for b in BUGS for e in b["evidence"]}
used |= {m for d in (ROOT / "docs").glob("*.md") for m in re.findall(r"\]\(\.\./evidence/([^)]+)\)", d.read_text(encoding="utf-8"))}
for f in sorted((ROOT / "evidence").rglob("*")):
    if f.is_file() and f.relative_to(ROOT / "evidence").as_posix() not in used:
        print("note: evidence not referenced:", f.relative_to(ROOT))

with open(ROOT / "test-cases" / "test-cases.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
check({(x["Test Case ID"], x["Status"]) for x in rows} == {(i, RESULTS[i]["status"]) for i in ids},
      "test-cases.csv is stale: run tools/build.py")

private = re.compile(r"/Users/(?!<)|[\w.+-]+@(gmail|somaiya)\.|sk-or-v1-[A-Za-z0-9]{20}|state=(?!<)[\w-]{10}")
for f in ROOT.rglob("*"):
    if f.is_file() and f.suffix in {".md", ".csv", ".txt", ".log", ".js", ".sh", ".json"} and not SKIP & set(f.parts):
        m = private.search(f.read_text(encoding="utf-8", errors="ignore"))
        check(not m, f"private data in {f.relative_to(ROOT)}: {m.group(0) if m else ''}")

for f in ROOT.rglob("*.md"):
    if SKIP & set(f.parts):
        continue
    text = f.read_text(encoding="utf-8")
    check("PENDING" not in text, f"placeholder left in {f.relative_to(ROOT)}")
    for target in re.findall(r"\]\((?!https?:|#)([^)]+)\)", text):
        check((f.parent / target).exists(), f"broken link in {f.relative_to(ROOT)}: {target}")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
counts = [sum(1 for r in RESULTS.values() if r["status"] == s) for s in ("Pass", "Fail", "Blocked")]
check(f"{len(ids)} test cases: {counts[0]} Pass, {counts[1]} Fail, {counts[2]} Blocked. {len(BUGS)} defects, {len(IMPROVEMENTS)} usability" in readme,
      "README result counts are stale")

# the office files are binary, so look inside them too
pdf = ROOT / "submission" / "Code0_QA_Report.pdf"
if pdf.is_file():
    check(b"file://" not in pdf.read_bytes(), "PDF links to a local file")
xlsx = ROOT / "submission" / "Code0_QA_TestCases_Bugs.xlsx"
if xlsx.is_file():
    with zipfile.ZipFile(xlsx) as z:
        for name in z.namelist():
            m = private.search(z.read(name).decode("utf-8", "ignore"))
            check(not m, f"private data in the spreadsheet: {m.group(0) if m else ''}")

print("\n".join(problems) if problems else f"OK: {len(ids)} cases, {len(BUGS)} defects, all links and evidence resolve")
sys.exit(1 if problems else 0)
