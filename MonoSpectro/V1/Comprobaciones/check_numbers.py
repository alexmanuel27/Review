"""Recompute the internally checkable numbers of the MonoSpectro letter from its .tex.
Usage: python3 -I check_numbers.py FILE.tex   -> exit 1 on any mismatch."""
import math, re, sys
t = open(sys.argv[1], encoding="utf8").read()
fails = []
def check(name, ok):
    print(("OK   " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

# Table II rows: name & Nc & MB & RhB & CR & Mean & R2
rows = {}
for m in re.finditer(r"^(.+?)&\s*(?:\\textbf\{)?(\d+)\}?\s*&(.+)\\\\\s*$", t, re.M):
    vals = re.findall(r"\d\.\d{3}", m.group(3))
    if len(vals) == 5:
        rows[re.sub(r"\\textbf\{|\}|\\cite\{[^}]*\}|Eq\.~\\eqref\{eq:response", "", m.group(1)).strip()] = (int(m.group(2)), [float(v) for v in vals])
check("Table II has 9 rows", len(rows) == 9)
for k, (nc, v) in rows.items():
    check(f"mean RMSE row '{k}'", abs(sum(v[:3]) / 3 - v[3]) <= 0.0011)
nc = {k: n for k, (n, _) in rows.items()}
check("per-wavelength Nc = 2 x 361 (420..780 nm step 1)", nc.get("Per wavelength") == 2 * len(range(420, 781)))
check("degree-1/2/3 gain+offset Nc = 4/6/8", [nc.get("Linear gain + offset"), nc.get("Degree 2"), nc.get("Degree 3")] == [4, 6, 8])
none, eq2 = rows["None"][1], [v for k, (n, v) in rows.items() if n == 3][0]
# Body/abstract quote these
check("body quotes 0.315 -> 0.072", "0.315 to 0.072" in t and abs(none[3]-0.315) < 1e-9 and abs(eq2[3]-0.072) < 1e-9)
check("abstract 0.32 -> 0.07 is rounding of table", round(none[3], 2) == 0.32 and round(eq2[3], 2) == 0.07)
check("R2 0.17 -> 0.96 is rounding of table", round(none[4], 2) == 0.17 and round(eq2[4], 2) == 0.96)
pw = rows["Per wavelength"][1]
check("per-wavelength RMSE 0.182, R2 0.76 quoted", "RMSE 0.182" in t and round(pw[4], 2) == 0.76)
best_mean = min(v[3] for _, v in rows.values()); best_r2 = max(v[4] for _, v in rows.values())
check("Eq.2 has lowest mean RMSE and highest R2", eq2[3] == best_mean and eq2[4] == best_r2)
check("every model with Nc>3 has higher mean RMSE than Eq.2", all(v[3] > eq2[3] for n, v in rows.values() if n > 3))
# g(lambda) endpoints and grating angle
g0, g1 = 2.32, -1.36
check("g(420)=3.68, g(780)=0.96 (fig 3a line ~3.7 -> ~1)", abs(g0 - g1 - 3.68) < 1e-9 and abs(g0 + g1 - 0.96) < 1e-9)
check("first-order angle for 589 nm at 1000 l/mm ~36 deg", round(math.degrees(math.asin(589e-9 / 1e-6))) == 36)
sys.exit(1 if fails else 0)
