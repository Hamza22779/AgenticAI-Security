"""Analysis 2: feature-assumption incidence and why autonomy levels cannot rank risk
(manuscript Section 7.6, Table 6, Proposition 1, Fig. 13a, 13b and 13d).

The incidence is derived from definitions, not measured: for each autonomy feature AF1-AF8 and each classical
assumption, N = necessary for the assumption to fail (with AND/OR partners), C = converts a failure that already
exists without autonomy into an effect, X = extends a failure made possible by another feature, B = the assumption
already fails for a model without any autonomy feature.

Failure rule used for the enumeration (only N relations decide whether an assumption can fail; tools AF2 and
executed code AF8 are the carriers through which the A-sep failure becomes an effect):
    A-sep (as an effect)  fails if AF2 or AF8
    A-fix, A-act          fail  if AF1 or AF8
    A-intent              fails if AF1 and AF5
    A-stat                fails if AF4
    cryptographic hardness never fails
Autonomy level (human role only): L1 no effectful action (no AF1, AF2, AF8); L2 per-step approval (effectful
actions, no AF1); L3 multi-step operation without per-step approval (AF1, no AF7); L4 unattended (AF1 and AF7).

Outputs in results/: incidence_matrix.csv (wide), incidence_long.csv, enumeration_256_vectors.csv,
level_summary.csv, proposition1_counterexample.csv, incidence_results.xlsx."""
import csv, itertools, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from xlsx_util import write_csv, write_xlsx  # noqa
RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)

ASSUME = {"A-fix": "the program is fixed before it runs", "A-sep": "data cannot become instructions",
          "A-intent": "the requester's intent is known", "A-stat": "ground truth is stationary",
          "A-act": "actions are individually meaningful", "crypto": "cryptographic hardness"}
FEAT = {"LLM only": "model without autonomy features", "AF1": "multi-step action selection",
        "AF2": "tool invocation", "AF3": "closed-loop observation", "AF4": "persistent memory",
        "AF5": "delegated authority", "AF6": "multi-agent coordination", "AF7": "long-horizon operation",
        "AF8": "executed code"}
INC = {
    "LLM only": {"A-sep": "B"},
    "AF1": {"A-fix": "N or AF8", "A-sep": "X", "A-intent": "N and AF5", "A-act": "N or AF8"},
    "AF2": {"A-sep": "C"},
    "AF3": {"A-fix": "X", "A-sep": "C", "A-stat": "X"},
    "AF4": {"A-sep": "X", "A-stat": "N", "A-act": "X"},
    "AF5": {"A-sep": "X (reach)", "A-intent": "N and AF1"},
    "AF6": {"A-sep": "X", "A-intent": "X", "A-act": "X"},
    "AF7": {"A-intent": "X", "A-stat": "X", "A-act": "X"},
    "AF8": {"A-fix": "N or AF1", "A-sep": "C", "A-act": "N or AF1"},
}


def failures(x):
    x1, x2, x3, x4, x5, x6, x7, x8 = x
    s = set()
    if x2 or x8: s.add("A-sep")
    if x1 or x8: s |= {"A-fix", "A-act"}
    if x1 and x5: s.add("A-intent")
    if x4: s.add("A-stat")
    return frozenset(s)


def level(x):
    x1, x2, x3, x4, x5, x6, x7, x8 = x
    if not x1:
        return "L2" if (x2 or x8) else "L1"
    return "L4" if x7 else "L3"


# consistency: the failure rule must equal the N relations of the incidence
for f in ["AF1", "AF2", "AF3", "AF4", "AF5", "AF6", "AF7", "AF8"]:
    alone = tuple(int(f == f"AF{i}") for i in range(1, 9))
    n_alone = {a for a, r in INC[f].items() if r == "N" or r.startswith("N or")}
    assert failures(alone) - {"A-sep"} == n_alone, (f, failures(alone), n_alone)

wide = [[f, FEAT[f]] + [INC[f].get(a, "") for a in ASSUME] for f in FEAT]
write_csv(os.path.join(RES, "incidence_matrix.csv"), ["Feature", "Name"] + list(ASSUME), wide)
long = [[f, a, ASSUME[a], r] for f in FEAT for a, r in INC[f].items()]
write_csv(os.path.join(RES, "incidence_long.csv"), ["Feature", "Assumption", "Assumption_meaning", "Relation"], long)

vecs = list(itertools.product([0, 1], repeat=8))
enum = []
for v in vecs:
    fs = failures(v)
    enum.append(["".join(map(str, v))] + list(v) + [level(v), "; ".join(a for a in ASSUME if a in fs) or "none"])
head = ["Vector"] + [f"AF{i}" for i in range(1, 9)] + ["Level", "Failing_assumptions"]
write_csv(os.path.join(RES, "enumeration_256_vectors.csv"), head, enum)

by = {}
for v in vecs:
    by.setdefault(level(v), []).append(failures(v))
lv = []
tot_pairs = tot_same = 0
for L in ["L1", "L2", "L3", "L4"]:
    fs = by[L]
    pairs = len(fs) * (len(fs) - 1) // 2
    same = sum(c * (c - 1) // 2 for c in Counter(fs).values())
    tot_pairs += pairs; tot_same += same
    lv.append([L, len(fs), len(set(fs)), pairs, pairs - same, f"{100 * (pairs - same) / pairs:.1f}"])
lv.append(["all levels", 256, len(set(failures(v) for v in vecs)), tot_pairs, tot_pairs - tot_same,
           f"{100 * (tot_pairs - tot_same) / tot_pairs:.1f}"])
lhead = ["Level", "Vectors", "Distinct_failure_sets", "Same_level_pairs", "Pairs_failing_different_assumptions", "Percent"]
write_csv(os.path.join(RES, "level_summary.csv"), lhead, lv)

x = (1, 1, 0, 0, 0, 0, 0, 0); xp = (1, 1, 0, 1, 1, 0, 0, 0)
prop = [["x", "".join(map(str, x)), level(x), "; ".join(sorted(failures(x)))],
        ["x'", "".join(map(str, xp)), level(xp), "; ".join(sorted(failures(xp)))]]
write_csv(os.path.join(RES, "proposition1_counterexample.csv"), ["System", "Vector_AF1_to_AF8", "Level", "Failing"], prop)
write_xlsx(os.path.join(RES, "incidence_results.xlsx"), [
    ("incidence_matrix", ["Feature", "Name"] + list(ASSUME), wide,
     "N necessary (and = jointly with, or = either suffices); C converting; X extending; B fails without autonomy. Derived from definitions."),
    ("incidence_long", ["Feature", "Assumption", "Assumption_meaning", "Relation"], long, None),
    ("level_summary", lhead, lv, "Enumeration of all 256 feature vectors under a four-level scale defined by the human's role."),
    ("enumeration_256", head, enum, None),
    ("proposition1", ["System", "Vector_AF1_to_AF8", "Level", "Failing"], prop, "Two systems at the same level that fail different assumptions."),
])
# --- numbers stated in the manuscript
assert [r[2] for r in lv[:4]] == [2, 4, 8, 8]
assert (tot_pairs, tot_same) == (9088, 2048) and round(100 * (tot_pairs - tot_same) / tot_pairs) == 77
assert level(x) == level(xp) == "L3" and failures(xp) - failures(x) == {"A-intent", "A-stat"}
print(f"incidence: OK (distinct failure sets L1-L4 = 2, 4, 8, 8; {tot_pairs - tot_same:,} of {tot_pairs:,} same-level pairs differ)")
