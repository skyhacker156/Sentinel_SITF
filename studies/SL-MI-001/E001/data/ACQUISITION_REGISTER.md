# Acquisition register: SL-MI-001-E001 (SITF Strike 002)

**Retrieval session:** 2026-11-28 01:16–02:00 UTC (2026-11-27 evening ET), Claude, cloud workspace. **Not** the SL-PT-001 experiment machine; nothing was run on, installed on, or retrieved through that machine or the founder's browser.
**Result:** no market dataset was ACQUIRED. Every route is recorded below with what was actually observed.

## 1. Environment constraint (root blocker)

| Path | Observed behaviour |
|---|---|
| Workspace shell (curl) | Egress allowlist. Every market-data host refused (HTTP 000): Yahoo query1, Stooq, Marilux, Binance, Coinbase Exchange, Kraken, Alpaca data, Alpha Vantage, Polygon, Stock Analysis. Only package registries (PyPI) reachable. |
| WebFetch (model-mediated page reader) | Reaches some sites, but returns a summarised transcription, not the provider's bytes. Anything taken this way cannot carry a provider-anchored SHA-256 and does not meet "byte-exact acquisition". Used only for verification and reachability tests. |

Consequence: a byte-exact, hash-anchored pull must run from an ordinary internet-connected machine that is not the experiment machine, or from the experiment machine after RUN_CLOSE.

## 2. Route register (dispatch §4 order)

| # | Route | Reachable from here | Coverage observed | Terms observed | Status |
|---|---|---|---|---|---|
| 1 | Yahoo chart API / yfinance | No (shell blocked; WebFetch: robots-disallowed) | n/a | Yahoo terms not reviewed; automated access is the open question for an LLC research use | BLOCKED |
| 1 | Nasdaq.com historical API | No (robots-disallowed) | n/a | n/a | BLOCKED |
| 1 | Stooq | No (robots-disallowed) | daily only | n/a | BLOCKED |
| 1 | MarketWatch, WSJ | No (site blocked) | n/a | n/a | BLOCKED |
| 1 | Investing.com, Google Finance, Macrotrends, Barchart | Pages fetched but stale snapshots (Oct 26 2026 or earlier) or empty | none in window | n/a | BLOCKED (stale) |
| 2 | **Marilux** (marilux.dev, WY Studio LLC) | Product pages yes; data download no (interactive builder, no direct file URL) | NVDA 1/5/15/60-min and daily, 2003-09-10 to **2026-11-25** at time of check; pre-market 04:00–09:30, regular, after-hours 16:00–20:00 ET; no overnight; ET timestamps (`datetime_et`); split+dividend adjusted by default, unadjusted option | Internal research, analysis, backtesting allowed. **Must not redistribute, resell, sublicense or publicly display the raw data.** Charts, derived indicators and aggregates may be shared if raw data can't be reconstructed from them. Free tier: one ticker, 31 days, ≤1-hour bars. Paid: per ticker-year, $6 minimum. | AVAILABLE, not acquired. Best candidate for NVDA. |
| 3 | Coinbase Exchange public candles API (BTC-USD) | WebFetch yes; shell no | Sample: 13 five-minute bars, 2026-11-12 13:00–14:00Z, returned as `[time, low, high, open, close, volume]`, time = bar **start**, epoch UTC. 300 bars max per request → about 23 requests for Nov 5–27. | Coinbase market-data terms not yet reviewed | AVAILABLE, not acquired (sample is a reachability proof only; not stored) |
| 3 | Alpaca market data | n/a | Would need API keys from the founder's brokerage (paper) account | Excluded by dispatch §2 (no brokerage credentials) | EXCLUDED |
| 3 | Polygon/Massive, Alpha Vantage, Tiingo, Twelve Data | Shell blocked; all need keys | n/a | n/a | BLOCKED |
| 4 | yfinance | Package installable from PyPI, but its upstream (Yahoo) is blocked | n/a | Use only if Yahoo terms permit | BLOCKED |
| 5 | Market History (getmarkethistory.com) | Not tested | n/a | Paid; needs separate Founder approval for expenditure | NOT PURSUED |

## 3. Acquisition status by instrument

| Instrument | 5-min Nov 5–27 | Daily Aug 1–Nov 27 | Status |
|---|---|---|---|
| NVDA | not acquired | not acquired | BLOCKED (env). Marilux free tier can cover it (see §4). |
| SPY | not acquired | not acquired | BLOCKED (env); Marilux paid or another provider |
| AMD | not acquired | not acquired | BLOCKED (env) |
| AVGO | not acquired | not acquired | BLOCKED (env) |
| QCOM | not acquired | not acquired | BLOCKED (env) |
| BTC/USD | not acquired | n/a | BLOCKED (env). Coinbase public API confirmed live. |

No files acquired, so there are no data row counts or SHA-256 values to report. None were fabricated.

## 4. Smallest acquisition procedure (to run off the experiment machine, or after RUN_CLOSE)

1. **NVDA (minimum viable):** Marilux free download, `t=NVDA, f=1min, sess=ext, tz=et, adj=none` (also take `adj=qfq` if the free tier allows both). Window: the latest 31 days ending on or after 2026-11-27. 1-minute bars aggregate deterministically to 5-minute; Oct 28 onward gives far more than the 50 completed bars SMA-50 needs before Nov 5. Check first that Marilux has extended its range past 2026-11-25. Record: URL with parameters, UTC retrieval time, zip SHA-256, CSV SHA-256, row count.
2. **Store raw files locally only** (Marilux terms forbid public display). Commit only the manifest: hashes, row counts, coverage, gap list, methodology.
3. **SPY, AMD, AVGO, QCOM:** Marilux paid ($6 minimum, per ticker-year). **Needs Founder approval for the expenditure.**
4. **BTC/USD:** Coinbase Exchange `GET /products/BTC-USD/candles?granularity=300&start=…&end=…`, 24-hour slices, Nov 5 00:00Z to Nov 28 00:00Z. Save each raw JSON response unmodified and hash it. Review Coinbase's market-data terms before committing anything beyond hashes.
5. **Daily baseline (Aug 1–Nov 27):** Marilux daily is included in the same purchase, or derive it from the 1-minute regular session. Note that a derived close is not the official closing-cross price.

## 5. Session calendar to enforce (not yet verified against an exchange calendar)

- Nov 26 2026 (Thursday): US equity markets closed (Thanksgiving). The original CSV correctly has no Nov 26 row.
- Nov 27 2026 (Friday): early close, regular session ends 13:00 ET (18:00Z). Extended-hours end time to be confirmed from the exchange calendar.
- DST ended Sunday Nov 1 2026, so the whole window is EST (UTC−5). Nov 8 2026 is a Sunday.
