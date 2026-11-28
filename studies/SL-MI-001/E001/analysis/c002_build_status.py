"""Build C002 daily-close corroboration status table from the immutable original CSV.
Reads values from the original file (never retyped); corroboration entries are keyed by (date, ticker)."""
import csv, hashlib, sys
src, out = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
assert hashlib.sha256(raw).hexdigest() == "1961be859340385c22e0ed9357e4b0011bede8f1383a1fae9f53ad90791e25ee", "original hash mismatch"
G = "heygotrade.com session table (states Yahoo Finance cross-checked vs Nasdaq.com)"
F = "fourweekmba.com (states Nasdaq daily/quote data)"
corr = {
 ("2026-11-06","NVDA"): (186.64, G+"; "+F),
 ("2026-11-09","NVDA"): (178.67, F),
 ("2026-11-10","NVDA"): (168.89, F+"; trefis.com"),
 ("2026-11-11","NVDA"): (173.73, F+"; sfstandard.com"),
 ("2026-11-12","NVDA"): (166.19, "coincentral.com"),
 ("2026-11-13","NVDA"): (162.85, F),
 ("2026-11-16","NVDA"): (156.14, F+"; stockstory.org"),
 ("2026-11-17","NVDA"): (155.46, G),
 ("2026-11-18","NVDA"): (150.96, G),
 ("2026-11-19","NVDA"): (145.98, G),
 ("2026-11-20","NVDA"): (125.53, G+" (as previous close on 2026-11-23 table)"),
 ("2026-11-23","NVDA"): (165.05, G),
 ("2026-11-24","NVDA"): (155.38, G),
 ("2026-11-25","NVDA"): (149.30, "heygotrade.com session table (states 'Data: Massive')"),
 ("2026-11-27","NVDA"): (150.49, "digrin.com monthly/current price (weak: not labelled as a dated daily close)"),
 ("2026-11-16","AMD"):  (504.28, F),
 ("2026-11-16","AVGO"): (333.40, F),
}
rows = list(csv.DictReader(open(src, newline='')))
w = csv.writer(open(out, 'w', newline=''), lineterminator='\n')
w.writerow(["date","ticker","original_close","status","corroborating_value","match","corroborating_source"])
n = {"CORROBORATED_SECONDARY":0, "UNVERIFIED":0, "CONFLICT":0}
for r in rows:
    for t in ["NVDA","SPY","AMD","AVGO","QCOM"]:
        v = float(r[t]); k = (r["date"], t)
        if k in corr:
            cv, s = corr[k]; m = abs(cv - v) < 1e-9
            st = "CORROBORATED_SECONDARY" if m else "CONFLICT"
            w.writerow([r["date"], t, r[t], st, f"{cv:.2f}", "yes" if m else "NO", s])
        else:
            st = "UNVERIFIED"; w.writerow([r["date"], t, r[t], st, "", "", "no independent source obtained"])
        n[st] += 1
print("observations:", sum(n.values()), n)
