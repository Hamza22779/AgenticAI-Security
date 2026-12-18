"""Analysis 5: validation of the machine-learning-assisted screening of the supplementary OpenAlex search
(manuscript Sections 2 and 3, Supplementary Data S3).

A simple random sample of 300 of the 4,203 new OpenAlex records was screened individually by the AI-assisted screener
with the review's codebook, blind to the classifier. This script recomputes, from that sample, the eligible share and
the estimated number of eligible records, the sensitivity and specificity of the classifier with Wilson intervals,
and the share of eligible records that signal a comparator.
Input : supplementary/Table_S3_openalex_validation_sample.csv, data/openalex_flow.json
Output: results/openalex_validation_summary.csv"""
import csv, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from xlsx_util import write_csv  # noqa
D = os.path.join(HERE, "..", "..", "supplementary")
RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)


def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h


V = list(csv.DictReader(open(os.path.join(D, "Table_S3_openalex_validation_sample.csv"), encoding="utf-8")))
N = json.load(open(os.path.join(HERE, "..", "..", "data", "openalex_flow.json"), encoding="utf-8"))["screened"]
elig = [r for r in V if r["Reference_label"] in ("RETAIN_PRIMARY", "RETAIN_SECONDARY")]
pos = lambda r: r["Classifier_decision"] == "RETAIN_CANDIDATE"
tp = sum(1 for r in elig if pos(r)); fn = len(elig) - tp
neg = [r for r in V if r not in elig]; tn = sum(1 for r in neg if not pos(r)); fp = len(neg) - tn
pe, lo, hi = wilson(len(elig), len(V)); se = wilson(tp, tp + fn); sp = wilson(tn, tn + fp)
cy = sum(1 for r in elig if r["Comparator_signal"] == "Y")
rows = [["Records screened by the classifier", N], ["Validation sample", len(V)],
        ["Eligible in sample (primary + secondary)", len(elig)],
        ["Eligible share (95% Wilson CI)", f"{pe:.4f} ({lo:.3f}-{hi:.3f})"],
        ["Estimated eligible records (95% CI)", f"{round(pe * N)} ({round(lo * N)}-{round(hi * N)})"],
        ["TP / FN / FP / TN", f"{tp} / {fn} / {fp} / {tn}"],
        ["Sensitivity (95% CI)", f"{se[0]:.4f} ({se[1]:.3f}-{se[2]:.3f})"],
        ["Specificity (95% CI)", f"{sp[0]:.4f} ({sp[1]:.3f}-{sp[2]:.3f})"],
        ["Eligible records signalling a comparator", f"{cy} of {len(elig)} ({100 * cy / len(elig):.1f}%)"]]
po = (tp + tn) / len(V)
pexp = ((tp + fp) / len(V)) * (len(elig) / len(V)) + ((fn + tn) / len(V)) * (len(neg) / len(V))
kappa = (po - pexp) / (1 - pexp)
prim = [r for r in elig if r["Reference_label"] == "RETAIN_PRIMARY"]
cyp = sum(1 for r in prim if r["Comparator_signal"] == "Y")
pp = wilson(cyp, len(prim)); ps = wilson(51, 478)   # Scopus: 51 of 478 primary studies signal a comparator
missed = [r["Reference_label"] for r in elig if not pos(r)]
rows += [["Reference label", "AI-assisted screener (the same screener that labelled the Scopus training data)"],
         ["Cohen's kappa, classifier versus reference label", f"{kappa:.2f}"],
         ["Eligible records missed by the classifier, by type", "; ".join(missed)],
         ["Primary studies signalling a comparator, OpenAlex sample (95% CI)", f"{cyp} of {len(prim)} ({100 * pp[0]:.1f}%, {100 * pp[1]:.1f}-{100 * pp[2]:.1f})"],
         ["Primary studies signalling a comparator, Scopus (95% CI)", f"51 of 478 ({100 * ps[0]:.1f}%, {100 * ps[1]:.1f}-{100 * ps[2]:.1f})"],
         ["Implied comparator-signalling primary records among the new records (95% CI)",
          "{} ({}-{})".format(*[round(N * x) for x in wilson(cyp, len(V))])]]
imp = [round(N * x) for x in wilson(cyp, len(V))]
write_csv(os.path.join(RES, "openalex_validation_summary.csv"), ["Quantity", "Value"], rows)
assert (N, len(V), len(elig), tp, fn, fp, tn) == (4203, 300, 140, 137, 3, 101, 59), (N, len(V), len(elig), tp, fn, fp, tn)
assert round(pe * N) == 1961 and round(100 * se[0], 1) == 97.9 and round(100 * sp[0], 1) == 36.9
assert round(100 * cy / len(elig), 1) == 7.9
assert round(kappa, 2) == 0.33 and (cyp, len(prim)) == (11, 83) and round(100 * pp[0], 1) == 13.3 and round(100 * ps[0], 1) == 10.7
assert imp == [154, 87, 271], imp
assert missed == ["RETAIN_SECONDARY"] * 3, missed
print(f"openalex validation: OK (sensitivity {se[0]:.3f}, specificity {sp[0]:.3f}, estimated eligible {round(pe * N)})")
