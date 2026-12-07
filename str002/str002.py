"""SITF-STR-002: long-only survival screen. Offline, one run. See STR002_PROTOCOL.md. Not authorized to run."""
import argparse
import io
import json
import math
import re
import sys
import zipfile
from hashlib import sha256
from pathlib import Path

LIMIT, LAG, Z = 1.0, 12, 1.6448536269514722             # % a year; months; two-sided 90% normal
MECHANISMS = {                                          # first and last month, primary cost, sensitivities (% a month)
    "momentum": (199304, 202512, 0.18, (0.05, 0.33)),
    "spillover": (200809, 202412, 0.50, (0.25, 0.75))}
FILES = {"factors": "F-F_Research_Data_Factors_CSV.zip", "momentum": "6_Portfolios_ME_Prior_12_2_CSV.zip",
         "spillover": "PredictorAltPorts_QuintilesVW.parquet"}
PROTOCOL = Path(__file__).resolve().parent.parent / "STR002_PROTOCOL.md"
OUTPUT, PYARROW = Path.home() / "STR002_RESULT.json", "26.0.1"      # fixed, so one release cannot be run to two places


class Refused(Exception):
    """Release problem (no run) or, inside a mechanism, an input problem (NOT TESTABLE)."""


def need(ok, reason):
    if not ok:
        raise Refused(reason)


def digest(path):
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def months(first, last):
    return [y * 100 + m for y in range(first // 100, last // 100 + 1) for m in range(1, 13) if first <= y * 100 + m <= last]


def french(body, title, names):
    """One monthly table from a French CSV zip: {yyyymm: [values]}. Percent; -99.99 and -999 mean missing."""
    with zipfile.ZipFile(io.BytesIO(body)) as z:
        need(len(z.namelist()) == 1, "zip must hold one file")
        lines = [[c.strip() for c in s.split(",")] for s in z.read(z.namelist()[0]).decode("latin-1").splitlines()]
    starts = [i for i, c in enumerate(lines) if c[0] == title] if title else [-1]
    need(len(starts) == 1, "table title missing or repeated")
    rows = iter(lines[starts[0] + 1:])
    header = next((c for c in rows if len(c) > 1 and not c[0]), [])
    need(all(header.count(n) == 1 for n in names), "column missing or repeated")
    out = {}
    for c in rows:
        if not re.fullmatch(r"\d{6}", c[0]):
            break                                       # the first block of monthly rows only
        need(len(c) == len(header) and int(c[0]) not in out, "malformed or repeated month")
        out[int(c[0])] = [float(c[header.index(n)]) for n in names]
    return out


def links(body):
    """Buy side of customer momentum: top quintile by OSAP source code, with LS = 05 - 01 as an arithmetic check."""
    import pyarrow.parquet as pq
    out = {}
    for r in pq.read_table(io.BytesIO(body), columns=["signalname", "port", "date", "ret"],
                           filters=[("signalname", "=", "CustomerMomentum")]).to_pylist():
        row = out.setdefault(int(str(r["date"])[:7].replace("-", "")), {})
        need(r["port"] not in row, "repeated portfolio month")
        row[r["port"]] = r["ret"]
    for m in months(*MECHANISMS["spillover"][:2]):
        row = out.get(m, {})
        need(row.keys() == {"01", "02", "03", "04", "05", "LS"} and None not in row.values(), "portfolio missing")
        need(abs(row["LS"] - (row["05"] - row["01"])) <= 0.001, "portfolio orientation check failed")
    return {m: [row.get("05")] for m, row in out.items()}


def alpha(y, x):
    """Intercept of y on x and its Newey-West (Bartlett, LAG) standard error with n/(n-2) scaling."""
    n, mx, my = len(y), sum(x) / len(x), sum(y) / len(y)
    sxx = sum((v - mx) ** 2 for v in x)
    b = sum((v - mx) * (w - my) for v, w in zip(x, y)) / sxx
    a = my - b * mx
    u = [(w - a - b * v) * (1 / n - mx * (v - mx) / sxx) for v, w in zip(x, y)]     # influence on the intercept
    var = sum(v * v for v in u) + 2 * sum((1 - k / (LAG + 1)) * sum(p * q for p, q in zip(u[k:], u)) for k in range(1, LAG + 1))
    return a, b, math.sqrt(var * n / (n - 2))


def screen(name, returns, factors):
    first, last, cost, others = MECHANISMS[name]
    span = months(first, last)
    need(all(m in returns and m in factors for m in span), "month missing")
    r, f = [returns[m][0] for m in span], [factors[m] for m in span]
    need(all(math.isfinite(v) and v > -99 for v in r + [w for p in f for w in p]), "missing value")
    a, b, se = alpha([v - p[1] for v, p in zip(r, f)], [p[0] for p in f])
    net = {c: 12 * (a - c) for c in (cost, *others)}
    low, high = net[cost] - 12 * Z * se, net[cost] + 12 * Z * se
    return {"verdict": "SURVIVES" if low >= LIMIT else "FAILS" if high < LIMIT else "UNRESOLVED", "months": len(span),
            "net_alpha": net[cost], "interval_90": [low, high], "interval_above_zero": low > 0, "market_beta": b,
            "sensitivity_net_alpha": {str(c): net[c] for c in others}}


def main(argv=None):
    ap = argparse.ArgumentParser(description="SITF-STR-002 survival screen")
    for flag in ("--data", "--release", "--release-sha256"):
        ap.add_argument(flag, required=True)
    args = ap.parse_args(argv)
    try:
        need(digest(Path(args.release)) == args.release_sha256, "release is not the authorized text")
        rel = json.loads(Path(args.release).read_text(encoding="utf-8"))
        need((rel["protocol"], rel["script"]) == (digest(PROTOCOL), digest(Path(__file__))), "wrong protocol or script")
        need(rel["files"].keys() == FILES.keys(), "release must name every input; null means unavailable")
        data = {k: (Path(args.data) / FILES[k]).read_bytes() for k, pin in rel["files"].items() if pin is not None}
        need(all(sha256(b).hexdigest() == rel["files"][k] for k, b in data.items()), "input hash mismatch")
        if "spillover" in data:
            import pyarrow
            need(pyarrow.__version__ == PYARROW, "wrong pyarrow version")
        result = {"experiment": "SITF-STR-002", "release": args.release_sha256, "mechanisms": {}}
        with OUTPUT.open("x", encoding="utf-8") as stream:                    # the one run is used from here
            for name in MECHANISMS:
                try:
                    need("factors" in data and name in data, "input not lawfully available")
                    returns = links(data[name]) if name == "spillover" else french(
                        data[name], "Average Value Weighted Returns -- Monthly", ["BIG HiPRIOR"])
                    out = screen(name, returns, french(data["factors"], None, ["Mkt-RF", "RF"]))
                except Refused as exc:
                    out = {"verdict": "NOT TESTABLE", "reason": str(exc)}
                except Exception as exc:                # a defect or unreadable file, never a research verdict
                    out = {"verdict": None, "error": type(exc).__name__}
                result["mechanisms"][name] = out
            stream.write(json.dumps(result, indent=1) + "\n")
        print(json.dumps(result, indent=1))
        return 3 if any(m["verdict"] is None for m in result["mechanisms"].values()) else 0
    except Exception as exc:
        print("REFUSED:", str(exc) if isinstance(exc, Refused) else type(exc).__name__)
        return 2


if __name__ == "__main__":
    sys.exit(main())
