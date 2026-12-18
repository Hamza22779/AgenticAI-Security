"""Run every analysis of the companion repository and check its numbers against the manuscript.
Usage: python run_all.py            (analyses only, a few seconds)
       python run_all.py --figures  (also rebuild all 17 figures into figures/output and run the geometry checker)"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
steps = ["analyses/01_feature_isolation/feature_isolation.py",
         "analyses/02_feature_assumption_incidence/incidence.py",
         "analyses/03_benchmark_audit/benchmark_audit.py",
         "analyses/04_claims_ledger/claims_ledger.py",
         "analyses/05_openalex_validation/openalex_validation.py"]
ok = True
for s in steps:
    r = subprocess.run([sys.executable, os.path.join(ROOT, s)], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    ok &= r.returncode == 0
if "--figures" in sys.argv:
    r = subprocess.run([sys.executable, os.path.join(ROOT, "figures", "src", "build_all.py"),
                        os.path.join(ROOT, "figures", "output")], text=True)
    ok &= r.returncode == 0
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
