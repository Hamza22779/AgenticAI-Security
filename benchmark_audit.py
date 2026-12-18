"""Analysis 3: can current agent-security benchmarks run feature-isolating designs? (manuscript Section 9.4, Tables 12a and 12b)

Input : benchmark_audit_input.csv  (hand-curated; every entry checked against the benchmark's own paper or official
        repository; what those sources do not state is "n.s.", never "absent"). Symbols: ✓ documented and used;
        (✓) partly, or only in an ablation; – not provided; n.s. not stated in the sources read.
Output: results/benchmark_summary.csv and results/benchmark_audit_results.xlsx (input + summary).
Checks the three conclusions stated in the manuscript."""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from xlsx_util import write_csv, write_xlsx  # noqa
RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
rows = list(csv.DictReader(open(os.path.join(HERE, "benchmark_audit_input.csv"), encoding="utf-8")))
assert len(rows) == 9


def mark(v):
    v = v.strip()
    if v.startswith("(✓)"): return "partial"
    if v.startswith("✓"): return "yes"
    if v.startswith("n.s."): return "not stated"
    return "no"


summary = []
for col in ["Utility", "Overhead", "Repetition", "Adaptive_attack"]:
    m = [mark(r[col]) for r in rows]
    summary.append([col, m.count("yes"), m.count("partial"), m.count("no"), m.count("not stated")])
switch = [r["Benchmark"] for r in rows if r["Switchable_feature"].startswith("AF")]
non_agentic = [r["Benchmark"] for r in rows if r["Non_agentic_arm"] == "Yes"]
summary.append(["Switchable autonomy feature", len(switch), 0, len(rows) - len(switch), 0])
summary.append(["Non-agentic arm", len(non_agentic), 0, len(rows) - len(non_agentic), 0])
head = ["Requirement", "Yes", "Partly", "No", "Not stated"]
write_csv(os.path.join(RES, "benchmark_summary.csv"), head, summary)
write_xlsx(os.path.join(RES, "benchmark_audit_results.xlsx"), [
    ("summary", head, summary, "Analysis 3: nine agent-security benchmarks, as documented by their authors."),
    ("benchmarks", list(rows[0].keys()), [list(r.values()) for r in rows],
     "✓ documented and used; (✓) partly or only in an ablation; – not provided; n.s. not stated in the sources read."),
])
# --- conclusions stated in the manuscript
assert non_agentic == []                                        # 1. no non-agentic arm
assert switch == ["ASB", "WASP"]                                # 2. feature switches are rare
assert summary[0][1] == 5 and summary[1][1] == 1 and summary[2][1] == 0   # 3. utility 5/9, full cost 1, variance 0
print("benchmark audit: OK (no non-agentic arm; switches only in ASB and WASP; utility 5 of 9, full cost 1, run-to-run variance 0)")
