"""Synthetic tests only; no market data. Run: python3 -B -m unittest discover -s str002"""
import contextlib
import io
import json
import math
import sys
import tempfile
import unittest
import zipfile
from hashlib import sha256
from pathlib import Path
from unittest import mock

import pyarrow as pa
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import str002 as s

ALL = s.months(192607, 202609)
MOM, LINK = (s.months(*s.MECHANISMS[k][:2]) for k in ("momentum", "spillover"))


def wave(i, k):
    return 4 * math.sin(k * i) + 2 * math.cos(1.7 * k * i + 1)      # deterministic, dependent, mean near zero


FACTORS = {m: [round(wave(i, 0.9), 2), 0.25] for i, m in enumerate(ALL)}


def portfolio(annual, noise=0.5, beta=1.2):
    """Gross returns whose market-adjusted intercept is about `annual` percent a year."""
    return {m: [0.25 + annual / 12 + beta * FACTORS[m][0] + noise * wave(i, 2.3)] for i, m in enumerate(ALL)}


def csv_zip(path, header, rows, title=None, extra=True):
    lines = ["This file was created from synthetic data, not CRSP", "Missing data are indicated by -99.99 or -999.", ""]
    lines += ["  " + title] if title else []
    lines += ["," + ",".join(header)] + [f"{m}," + ",".join(f"{v:9.4f}" for v in r) for m, r in rows.items()]
    if extra:                                                       # later blocks must never be read
        lines += ["", "  Average Equal Weighted Returns -- Monthly" if title else " Annual Factors: January-December ",
                  "," + ",".join(header)] + [f"{m}," + ",".join("77.0" for _ in r) for m, r in rows.items()]
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("x.csv", "\r\n".join(lines))


def rows_for(returns):
    out = []
    for m in LINK:
        ret = {"01": 1.0, "02": 2.0, "03": 3.0, "04": 4.0, "05": returns[m][0], "LS": returns[m][0] - 1.0}
        out += [{"signalname": "CustomerMomentum", "port": p, "date": f"{m // 100}-{m % 100:02}-28", "ret": v} for p, v in ret.items()]
    return out


class Estimator(unittest.TestCase):
    def test_matches_statsmodels_oracle(self):
        # Constants from statsmodels 0.15.0 OLS, cov_type HAC, maxlags 12, use_correction True.
        x = [wave(i, 0.9) for i in range(200)]
        y = [0.3 + 1.2 * v + 0.5 * wave(i, 2.3) + (0.4 if i % 40 < 20 else -0.4) for i, v in enumerate(x)]
        for got, want in zip(s.alpha(y, x), ORACLE):
            self.assertAlmostEqual(got, want, places=9)

    def test_exact_line(self):
        a, b, se = s.alpha([2 + 3 * v for v in range(50)], list(range(50)))
        self.assertAlmostEqual(a, 2), self.assertAlmostEqual(b, 3), self.assertAlmostEqual(se, 0)

    def test_month_counts(self):
        self.assertEqual((len(MOM), MOM[0], MOM[-1], len(LINK), LINK[0], LINK[-1]), (393, 199304, 202512, 196, 200809, 202412))


class Verdicts(unittest.TestCase):
    def verdict(self, a, se):
        with mock.patch.object(s, "alpha", lambda y, x: (a, 1.0, se)):
            return s.screen("momentum", portfolio(0), FACTORS)

    def test_boundaries_are_exclusive(self):
        cost = s.MECHANISMS["momentum"][2]
        one = cost + 1 / 12
        for a, se, want in ((one + 0.5, 0.01, "SURVIVES"), (one - 0.5, 0.01, "FAILS"), (one, 0.2, "UNRESOLVED"),
                            (one + 1e-9, 0, "SURVIVES"), (one - 1e-9, 0, "FAILS")):
            self.assertEqual(self.verdict(a, se)["verdict"], want)

    def test_equality_rules(self):
        with mock.patch.dict(s.MECHANISMS, momentum=(199304, 202512, 0.0, ())), mock.patch.object(s, "Z", 1.0):
            self.assertEqual(self.verdict(1 / 4, 1 / 6)["verdict"], "SURVIVES")         # lower bound exactly 1
            self.assertEqual(self.verdict(1 / 4, 1 / 6)["interval_90"], [1.0, 5.0])
            self.assertEqual(self.verdict(-1 / 12, 1 / 6)["verdict"], "UNRESOLVED")     # upper bound exactly 1

    def test_bounds_are_reported_unrounded(self):
        r = self.verdict(s.MECHANISMS["momentum"][2] + (1 - 1e-5) / 12, 0)
        self.assertEqual(r["verdict"], "FAILS")
        self.assertLess(r["interval_90"][1], 1)

    def test_positive_but_small_is_fails_and_is_flagged(self):
        r = self.verdict(s.MECHANISMS["momentum"][2] + 0.5 / 12, 0.001)
        self.assertEqual((r["verdict"], r["interval_above_zero"]), ("FAILS", True))

    def test_cash_market_cost_and_annualization(self):
        r = s.screen("momentum", portfolio(6, noise=0), FACTORS)
        self.assertAlmostEqual(r["net_alpha"], 6 - 12 * 0.18, places=3)
        self.assertAlmostEqual(r["market_beta"], 1.2, places=3)
        self.assertAlmostEqual(r["sensitivity_net_alpha"]["0.33"], 6 - 12 * 0.33, places=3)

    def test_only_the_frozen_months_count(self):
        p = portfolio(6, noise=0)
        p.update({m: [500.0] for m in ALL if not 199304 <= m <= 202512})
        self.assertEqual(s.screen("momentum", p, FACTORS), s.screen("momentum", portfolio(6, noise=0), FACTORS))

    def test_missing_month_or_value(self):
        for bad in ({}, {m: v for m, v in portfolio(1).items() if m != 200001}, {**portfolio(1), 200001: [-99.99]},
                    {**portfolio(1), 200001: [-999.0]}, {**portfolio(1), 200001: [float("nan")]}):
            with self.assertRaisesRegex(s.Refused, "missing"):
                s.screen("momentum", bad, FACTORS)


class Run(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.rows = rows_for(portfolio(20))
        protocol = self.dir / "p.md"
        protocol.write_text("synthetic")
        self.out = self.dir / "out.json"
        for p in (mock.patch.object(s, "PROTOCOL", protocol), mock.patch.object(s, "OUTPUT", self.out)):
            p.start()
            self.addCleanup(p.stop)
        names = ["SMALL LoPRIOR", "ME1 PRIOR2", "SMALL HiPRIOR", "BIG LoPRIOR", "ME2 PRIOR2", "BIG HiPRIOR"]
        self.names, self.title = names, "Average Value Weighted Returns -- Monthly"
        csv_zip(self.dir / s.FILES["factors"], ["Mkt-RF", "SMB", "HML", "RF"], {m: [f[0], 9, 9, f[1]] for m, f in FACTORS.items()})
        self.momentum()

    def parquet(self):
        """A real Parquet file in which other signals must be ignored."""
        rows = self.rows + [dict(x, signalname="Mom12m", ret=500.0) for x in rows_for(portfolio(1))]
        pq.write_table(pa.Table.from_pylist(rows), self.dir / s.FILES["spillover"])

    def momentum(self, rows=None, **kw):
        rows = rows or {m: [9, 9, 9, 9, 9, v[0]] for m, v in portfolio(-9).items()}
        csv_zip(self.dir / s.FILES["momentum"], kw.pop("names", self.names), rows, kw.pop("title", self.title), **kw)

    def go(self, sha=None, **change):
        if not change.pop("keep", False):
            self.parquet()
        rel = {"protocol": s.digest(s.PROTOCOL), "script": s.digest(Path(s.__file__)),
               "files": {k: sha256((self.dir / f).read_bytes()).hexdigest() for k, f in s.FILES.items()}}
        files = change.pop("files", {})
        rel.update(change)
        rel["files"].update(files)
        path = self.dir / "release.json"
        path.write_text(json.dumps(rel))
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            code = s.main(["--data", str(self.dir), "--release", str(path), "--release-sha256",
                           sha or s.digest(path)])
        return code, said.getvalue()

    def verdicts(self, **kw):
        code, said = self.go(**kw)
        self.assertEqual(code, 0, said)
        return {k: (v["verdict"], v.get("reason")) for k, v in json.loads(self.out.read_text())["mechanisms"].items()}

    def test_end_to_end_and_one_use(self):
        self.assertEqual(self.verdicts(), {"momentum": ("FAILS", None), "spillover": ("SURVIVES", None)})
        before = self.out.read_bytes()
        code, said = self.go()
        self.assertEqual((code, self.out.read_bytes()), (2, before))
        self.assertIn("FileExistsError", said)

    def test_unavailable_inputs_are_not_testable_without_substitution(self):
        v = self.verdicts(files={"spillover": None})
        self.assertEqual((v["momentum"][0], v["spillover"]), ("FAILS", ("NOT TESTABLE", "input not lawfully available")))

    def test_no_factors_means_nothing_is_testable(self):
        self.assertEqual({x[0] for x in self.verdicts(files={"factors": None}).values()}, {"NOT TESTABLE"})

    def test_release_refusals_do_not_use_the_run(self):
        for kw, why in (({"sha": "0" * 64}, "authorized text"), ({"protocol": "x"}, "wrong protocol"), ({"script": "x"}, "wrong protocol"),
                        ({"files": {"momentum": "0" * 64}}, "hash mismatch"), ({"files": {"other": None}}, "name every input")):
            code, said = self.go(**kw)
            self.assertEqual((code, self.out.exists()), (2, False))
            self.assertIn(why, said)

    def test_output_is_fixed_and_cannot_be_redirected(self):
        self.assertEqual(Path(s.OUTPUT).name, "out.json")           # patched here
        source = Path(s.__file__).read_text()
        self.assertIn('Path.home() / "STR002_RESULT.json"', source)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            s.main(["--data", "x", "--release", "x", "--release-sha256", "x", "--output", "elsewhere"])

    def test_inputs_are_parsed_from_the_hashed_bytes(self):
        real = s.french

        def swap(body, *a):                                         # replace every file once hashing is done
            for f in s.FILES.values():
                (self.dir / f).write_bytes(b"swapped")
            return real(body, *a)
        with mock.patch.object(s, "french", swap):
            self.assertEqual(self.verdicts(), {"momentum": ("FAILS", None), "spillover": ("SURVIVES", None)})

    def test_wrong_pyarrow_refuses_before_the_run(self):
        with mock.patch.object(pa, "__version__", "0"):
            code, said = self.go()
        self.assertEqual((code, self.out.exists()), (2, False))
        self.assertIn("wrong pyarrow version", said)

    def test_errors_are_not_verdicts(self):
        (self.dir / s.FILES["spillover"]).write_bytes(b"not parquet")
        code, _ = self.go(keep=True)
        m = json.loads(self.out.read_text())["mechanisms"]
        self.assertEqual((code, m["momentum"]["verdict"], m["spillover"]["verdict"]), (3, "FAILS", None))
        self.assertIn("error", m["spillover"])

    def test_internal_defect_is_not_a_verdict(self):
        with mock.patch.object(s, "alpha", side_effect=ZeroDivisionError):
            code, _ = self.go()
        m = json.loads(self.out.read_text())["mechanisms"]
        self.assertEqual((code, {v["verdict"] for v in m.values()}, m["momentum"]["error"]), (3, {None}, "ZeroDivisionError"))

    def spill(self, why):
        self.assertEqual(self.verdicts()["spillover"], ("NOT TESTABLE", why))

    def test_orientation_check(self):
        for r in self.rows:
            if r["port"] == "LS":
                r["ret"] = -r["ret"]
        self.spill("portfolio orientation check failed")

    def test_the_buy_side_is_the_top_quintile(self):
        self.parquet()
        self.assertEqual(s.links((self.dir / s.FILES["spillover"]).read_bytes())[200809], portfolio(20)[200809])

    def test_missing_portfolio(self):
        self.rows = [r for r in self.rows if r["port"] != "03"]
        self.spill("portfolio missing")

    def test_missing_signal(self):
        self.rows = []
        self.spill("portfolio missing")

    def test_decile_file_is_not_accepted(self):
        self.rows += [dict(r, port="10") for r in self.rows if r["port"] == "05"]
        self.spill("portfolio missing")

    def test_repeated_portfolio(self):
        self.rows.append(dict(self.rows[0]))
        self.spill("repeated portfolio month")

    def french_fails(self, why, **kw):
        self.momentum(**kw)
        self.assertEqual(self.verdicts()["momentum"], ("NOT TESTABLE", why))

    def test_wrong_title(self):
        self.french_fails("table title missing or repeated", title="Average Equal Weighted Returns -- Annual")

    def test_repeated_month(self):
        rows = {m: [9] * 5 + [v[0]] for m, v in portfolio(1).items()}
        rows["192607 "] = [9] * 6
        self.french_fails("malformed or repeated month", rows=rows)

    def test_wrong_column(self):
        self.french_fails("column missing or repeated", names=self.names[:5] + ["BIG Hi"])

    def test_missing_month_in_file(self):
        self.french_fails("month missing", rows={m: [9] * 5 + [v[0]] for m, v in portfolio(1).items() if m != 200006})


ORACLE = (0.3015214116008198, 1.2015558482993718, 0.08304113881396288)


if __name__ == "__main__":
    unittest.main()
