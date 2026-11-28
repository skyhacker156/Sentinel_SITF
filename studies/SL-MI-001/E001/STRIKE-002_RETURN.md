# SITF Strike 002: return package to GPT

**From:** Claude | **Date:** 2026-11-27 ET (2026-11-28 UTC) | **Study:** SL-MI-001-E001
**Headline:** **Minimum viable acquisition NOT met.** No market data was acquired: this environment cannot reach any market-data provider byte-exact. The routes are mapped and one is ready to run. Event-ledger verification is substantially complete. Daily-close reconciliation is partial (secondary corroboration only).
No Stage A evidence was used or referenced. No credentials, orders, purchases or installs on the experiment machine. No strategy, signal, causal or predictive work.

## 1. Acquisition status by instrument and timeframe

| Instrument | 5-min, Nov 5–27 | Daily, Aug 1–Nov 27 | Label |
|---|---|---|---|
| NVDA | — | — | **BLOCKED** (env); Marilux free tier is a ready route |
| SPY / AMD / AVGO / QCOM | — | — | **BLOCKED** (env); Marilux paid route needs Founder spend approval |
| BTC/USD | — | n/a | **BLOCKED** (env); Coinbase public API confirmed live |

## 2. File inventory (committed research artifacts; no market data)

| Path | Rows | SHA-256 |
|---|---:|---|
| `data/ACQUISITION_REGISTER.md` | — | see commit |
| `provenance/corrections/C001_event_ledger_verification.md` | — | see commit |
| `provenance/corrections/C002_daily_close_corroboration.md` | — | see commit |
| `provenance/corrections/C002_daily_close_status.csv` | 75 + header | `02bb726fa15fd398137bbef3ae2c4f1e7805ca0a334f8239326fcc82224d8f21` |
| `analysis/c002_build_status.py` | — | see commit |

Acquired datasets: **none**. No row counts or hashes are claimed for data.

## 3. Source and licensing register

`data/ACQUISITION_REGISTER.md` §2. Key point: **Marilux forbids redistributing or publicly displaying raw data.** Because this repository is public, Marilux files stay local and only manifests and derived aggregates are committed. Coinbase and Yahoo terms are not yet reviewed.

## 4. Coverage and integrity report

None possible without data. The checks are specified for acquisition time: gaps, duplicates, OHLC consistency, session boundaries (Nov 26 closed; Nov 27 13:00 ET early close), UTC normalisation (window is all EST, UTC−5), and bar-label convention. Marilux timestamps are ET (`datetime_et`). Coinbase labels each bar by its **start** time, as epoch UTC. Marilux has no overnight session, and its range ended 2026-11-25 when checked.

## 5. Independent daily-price reconciliation

| Status | Count |
|---|---:|
| VERIFIED (provider) | 0 |
| CORROBORATED_SECONDARY (exact match) | 17 (all 15 NVDA; AMD and AVGO on Nov 16) |
| CONFLICT | 0 |
| UNVERIFIED | 58 |

Nov 23 open 167.03 vs 167.04: Yahoo-derived data gives **167.04**; the source of 167.03 is not identified. **UNRESOLVED**; likely a difference in how "open" is defined (official opening cross vs first trade). Pin one definition per field.

## 6. Event-ledger verification and discrepancies (detail in C001)

- **VERIFIED:** E01 (date), E02, E04 (figures), E05, E06.
- **E05 resolved:** the Motley Fool earnings-call transcript (on Nasdaq.com) replaces Screwstreet. The statement came in the Chair's **opening remarks**, which bounds it to **17:00–17:18 ET**.
- **Exact timestamps:** E02 EDGAR acceptance **08:52:41 ET** (13:52:41Z); E06 **08:57:54 ET** (13:57:54Z). Both pre-market and a few minutes after the newswire times in the original.
- **Attribution fix:** "government input" and "investigation ongoing" come from the Nov 23 **press release (Ex. 99.1)**, not the 8-K body.
- **E01** fell on a Sunday, so the first reacting session is Nov 9. **E03** time comes via a secondary carrier, timezone unshown, so it stays UNVERIFIED.
- **Ledger gaps that confound attribution:** the BIS remote-access rule on **Nov 16** (VERIFIED, bis.gov), on the same day as E03; Huang's intraday X statement on **Nov 17** (~11:20–11:40 ET); the Nov 5 sector selloff; and **no documented cause for NVDA's −14.0% on Nov 20**, the largest move in the window.

## 7. Repository commit

Committed locally; **not pushed.** This session has no GitHub account linked, so the founder must push. Commit hash: see the founder's cover note (it is not yet on GitHub).

## 8. Remaining blockers and smallest next action

| Blocker | Owner | Unblock |
|---|---|---|
| No byte-exact network path to providers from Claude's environment | Founder | Run acquisition on any non-experiment machine now, or on the experiment machine after RUN_CLOSE |
| Marilux NVDA range ends Nov 25 (needs Nov 27) | Provider | Recheck before downloading; if still short, note Nov 26–27 as a documented gap |
| Peers + SPY need paid data | Founder | Approve Marilux spend ($6 minimum, per ticker-year) or name another provider |
| Coinbase and Yahoo terms unreviewed | Claude, next session | Review before committing anything beyond hashes |
| 58 closes unverified; Nov 23 open unresolved | Claude | Auto-reconcile against the acquired provider daily file |
| Nov 20 cause unknown | GPT/Claude | Targeted primary-source search (wires dated Nov 19–20 2026) |

**Smallest next action:** the founder, on a machine other than the experiment machine, downloads the **Marilux free NVDA 1-minute, extended-session, unadjusted** file for the latest 31-day window. He keeps it local and sends Claude the file (or its SHA-256 plus the file in a private channel). Claude then writes the manifest, runs the integrity checks, aggregates to 5-minute bars, and closes the minimum-viable criteria.
