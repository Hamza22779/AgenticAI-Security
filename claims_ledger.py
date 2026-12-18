"""Analysis 4: claims ledger (manuscript Section 10, Tables 13a and 13b).

Each widely repeated claim about agent security is set against its strongest support and the qualifying or contrary
evidence, and reduced to the strongest statement the evidence licenses, with the design that would settle it and
the residual claim (RC1-RC5, Table 14) it feeds. Citation keys [@R....] are corpus records (metadata in
data/cited_and_coded_studies.csv); other keys are external references (data/references.csv).
Input : claims_ledger_input.csv
Output: results/claims_ledger_resolved.csv (citations replaced by manuscript reference numbers and Record IDs),
        results/claims_ledger_results.xlsx"""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from xlsx_util import write_csv, write_xlsx  # noqa
DATA = os.path.join(HERE, "..", "..", "data")
RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)

rows = list(csv.DictReader(open(os.path.join(HERE, "claims_ledger_input.csv"), encoding="utf-8")))
refs = {r["Key"]: r["Number"] for r in csv.DictReader(open(os.path.join(DATA, "references.csv"), encoding="utf-8"))}
rc = {r["claim"]: r for r in csv.DictReader(open(os.path.join(DATA, "residual_claims.csv"), encoding="utf-8"))}


def resolve(s):
    def rep(m):
        keys = re.findall(r"@([A-Za-z0-9_]+)", m.group(0))
        return "[" + ", ".join(f"{refs[k]}: {k}" for k in keys) + "]"
    return re.sub(r"\[@[^\]]+\]", rep, s)


out = []
for r in rows:
    for k in re.findall(r"@([A-Za-z0-9_]+)", " ".join(r.values())):
        assert k in refs, f"citation {k} not in the reference list"
    assert all(r[c].strip() for c in r), f"empty field in claim: {r['Circulating_claim']}"
    links = re.findall(r"RC\d", r["Residual_claim"])
    assert links and all(l in rc for l in links), r["Residual_claim"]
    out.append([resolve(v) for v in r.values()] + ["; ".join(f"{l} {rc[l]['name']} ({rc[l]['certainty']} certainty)" for l in links)])
head = list(rows[0].keys()) + ["Residual_claim_status"]
write_csv(os.path.join(RES, "claims_ledger_resolved.csv"), head, out)
write_xlsx(os.path.join(RES, "claims_ledger_results.xlsx"), [
    ("claims_ledger", head, out, "Values are quoted as reported in the cited studies and are comparable only within each row. [n: key] = reference n of the manuscript."),
    ("residual_claims", list(next(iter(rc.values())).keys()), [list(v.values()) for v in rc.values()], None),
])
assert len(out) == 6
print(f"claims ledger: OK ({len(out)} claims, every citation resolved, every claim linked to a residual claim)")
