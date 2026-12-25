"""Deterministic validation of the original fictional fixture and folder format."""
from pathlib import Path
import csv
import re
from datetime import date
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
folders = sorted(d for d in SKILLS.iterdir() if d.is_dir())
assert len(folders) == 6
for folder in folders:
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: "([^"\n]+)"\n---\n', text)
    assert match and match.group(1) == folder.name, folder.name
    assert 1 <= len(folder.name) <= 64 and len(match.group(2)) <= 1024
    assert not folder.name.startswith("-") and not folder.name.endswith("-") and "--" not in folder.name
    assert "Exit condition" in text and "Inputs" in text
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for path in re.findall(r'\]\((?!https?://)([^)]+)\)', readme):
    assert (ROOT / path).is_file(), path
with (ROOT / "examples/library-procurement/transactions.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
amt = lambda r: Decimal(r["line_value"])
assert len(rows) == 9 and sum(map(amt, rows)) == 3510
keys = {}
excluded = {"duplicate": [], "superseded": [], "cancelled": []}
for row in rows:
    assert Decimal(row["qty"]) * Decimal(row["unit_price"]) == amt(row)
    assert row["currency"] == "DEMO"
    if row["status"] != "current":
        excluded[row["status"]].append(row)
        continue
    k = tuple(row[c] for c in ("order_id", "line", "revision"))
    if k in keys:
        assert {c:v for c,v in keys[k].items() if c!="row_id"} == {c:v for c,v in row.items() if c!="row_id"}
        excluded["duplicate"].append(row)
    else:
        keys[k] = row
assert len(keys) == 6 and sum(map(amt, keys.values())) == 1950
assert {k:sum(map(amt,v)) for k,v in excluded.items()} == {"duplicate":960,"superseded":200,"cancelled":400}
def elapsed(start, end):
    return (date.fromisoformat(end) - date.fromisoformat(start)).days
r = keys[("L101","1","0")]
assert elapsed(r["site_delivery_date"], r["recorded_approval_date"]) == 1
assert elapsed(r["site_delivery_date"], r["erp_grn_date"]) == 2
r = keys[("L102","1","1")]
prior = next(x for x in rows if x["row_id"]=="R04")
assert elapsed(r["site_delivery_date"],r["recorded_approval_date"]) == 1
assert (Decimal(r["qty"])-Decimal(prior["qty"]))*Decimal(r["unit_price"]) == 100
def best(offers):
    valid = [o for o in offers if o[2] is not None and o[2] <= 5 and o[3]]
    return min(valid,key=lambda x:x[1])[0] if valid else None
offers=[("A",880,8,True),("B",960,4,True),("C",990,None,True)]
assert best(offers) == "B"
assert best([("A",880,8,True),("B",960,None,True),("C",990,None,True)]) is None
assert keys[("L105","1","0")]["recorded_approval_date"] == ""
assert keys[("L105","1","0")]["site_delivery_date"] == ""
print("PASS: 6 skill metadata files, local README links, 9 raw/6 active rows, amounts, dates, revision delta, award and missing-evidence fixture.")
print("No model/client run performed. Manual evaluation and release approval remain pending.")
