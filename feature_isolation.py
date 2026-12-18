"""Analysis 1: which autonomy features has the evidence isolated? (manuscript Section 7.6, Fig. 13c, Table 6)

Input : supplementary/Table_S2_feature_isolation.csv (one row per coded study; AI-assisted coding verified by the author against the full texts)
Output: results/contrast_classes.csv          number of studies per contrast class
        results/per_feature_contrasts.csv     per feature x outcome x contrast type: number and IDs of studies
        results/single_feature_studies.csv    the studies that vary a single autonomy feature
        results/feature_isolation_results.xlsx all of the above as sheets
The script checks the numbers stated in the manuscript and stops if any differs."""
import csv, os, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from xlsx_util import write_csv, write_xlsx  # noqa

DATA = os.path.join(HERE, "..", "..", "data")
RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
FEATURES = {"AF1": "multi-step action selection", "AF2": "tool invocation", "AF3": "closed-loop observation",
            "AF4": "persistent memory", "AF5": "delegated authority", "AF6": "multi-agent coordination",
            "AF7": "long-horizon operation", "AF8": "executed code"}
CLASS = {"PRES": "feature on versus off", "CONF": "configuration within a feature", "PRES+CONF": "both",
         "BUND": "bundle of features", "NONAF": "non-autonomy factor", "NONE": "no contrast"}

rows = list(csv.DictReader(open(os.path.join(DATA, "..", "supplementary", "Table_S2_feature_isolation.csv"), encoding="utf-8")))
assert len(rows) == 72

cls = Counter(r["Contrast"] for r in rows)
t1 = [[k, CLASS[k], cls[k]] for k in ["PRES", "CONF", "PRES+CONF", "BUND", "NONAF", "NONE"]]
write_csv(os.path.join(RES, "contrast_classes.csv"), ["Contrast", "Meaning", "Studies"], t1)

cell = defaultdict(list)
single = []
for r in rows:
    if r["Contrast"] not in ("PRES", "CONF", "PRES+CONF"):
        continue
    single.append([r["Record_ID"], r["Contrast"], r["Features"], r["Outcome"], r["Factor_varied_note"]])
    for f in r["Features"].split(";"):
        for t in r["Contrast"].split("+"):
            cell[(f, r["Outcome"], t)].append(r["Record_ID"])
t2 = []
for f, name in FEATURES.items():
    for o in ("SEC", "CAP", "OPS"):
        for t in ("PRES", "CONF"):
            ids = sorted(cell.get((f, o, t), []))
            t2.append([f, name, o, t, len(ids), "; ".join(ids)])
write_csv(os.path.join(RES, "per_feature_contrasts.csv"),
          ["Feature", "Name", "Outcome", "Contrast", "Studies", "Record_IDs"], t2)
write_csv(os.path.join(RES, "single_feature_studies.csv"),
          ["Record_ID", "Contrast", "Features", "Outcome", "Factor_varied_note"], single)
never = [f for f in FEATURES if not any(cell.get((f, o, t)) for o in ("SEC", "CAP", "OPS") for t in ("PRES", "CONF"))]
summary = [
    ["Studies coded", 72],
    ["Studies varying a single autonomy feature (PRES, CONF or both)", len(single)],
    ["  of which with a security outcome", sum(1 for s in single if s[3] == "SEC")],
    ["Presence contrasts (feature on versus off) with a security outcome", sum(1 for s in single if "PRES" in s[1] and s[3] == "SEC")],
    ["Studies varying a non-autonomy factor", cls["NONAF"]],
    ["Studies varying a bundle", cls["BUND"]],
    ["Studies with no contrast", cls["NONE"]],
    ["Features never varied", ", ".join(never)],
]
write_csv(os.path.join(RES, "summary.csv"), ["Quantity", "Value"], summary)
write_xlsx(os.path.join(RES, "feature_isolation_results.xlsx"), [
    ("summary", ["Quantity", "Value"], summary, "Analysis 1. AI-assisted coding verified by the author against the full texts."),
    ("contrast_classes", ["Contrast", "Meaning", "Studies"], t1, None),
    ("per_feature_contrasts", ["Feature", "Name", "Outcome", "Contrast", "Studies", "Record_IDs"], t2, None),
    ("single_feature_studies", ["Record_ID", "Contrast", "Features", "Outcome", "Factor_varied_note"], single, None),
])
# --- numbers stated in the manuscript (Section 7.6)
assert len(single) == 13 and summary[2][1] == 5 and summary[3][1] == 0
assert (cls["NONAF"], cls["BUND"], cls["NONE"]) == (37, 14, 8)
assert never == ["AF5", "AF7"]
print(f"feature isolation: OK ({len(single)} single-feature studies, {summary[2][1]} with security outcome; never varied:", ", ".join(never) + ")")
