"""Rocket ("raket") research: stocks that jump on heavy volume after news
or earnings, bought at the next open and held while they keep going.

A rocket day is a session where the stock
  - closed at least `min_jump` above the previous close,
  - on at least VOLUME_MULT x its average volume of the previous 20 sessions,
  - closed in the top quarter of the day's range (buyers held on),
  - trades at >= MIN_PRICE with >= MIN_DOLLAR_VOLUME average daily turnover
    (keeps out the penny stocks where pump-and-dumps live).
Documented background: post-earnings-announcement drift — large positive
surprises tend to keep drifting up for weeks.

Every rule decides at a close and trades at the next open, like the rest
of the bot: buy at the open after the rocket day; sell at the open after a
close more than `trail` below the highest close since entry (the fill
counts as the first high), or after MAX_HOLD sessions.

The fair test is against RANDOM entries in the SAME stocks with the SAME
exit rule: free data lacks delisted small caps, so the stock list itself is
too flattering, but that bias hits the random entries just as hard — only
the rocket timing is what's measured.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import pandas as pd

VOLUME_MULT = 3.0
MIN_CLOSE_LOCATION = 0.75
MIN_PRICE = 5.0
MIN_DOLLAR_VOLUME = 5e6
MAX_HOLD = 40            # sessions (~2 months)
BASELINE_EVERY = 5
MAX_OPEN = 10
MAX_NEW_PER_DAY = 3
WEIGHT = 0.10            # each position = 1/10 of the rocket pot


@dataclass(frozen=True)
class RocketParams:
    min_jump: float = 0.08
    trail: float = 0.25

    @property
    def name(self) -> str:
        return f"jump>={self.min_jump * 100:g}%, trail {self.trail * 100:g}%"


GRID = [RocketParams(j, t) for j in (0.08, 0.15) for t in (0.15, 0.25)]


def event_features(df: pd.DataFrame) -> pd.DataFrame:
    """Per-session rocket features, each using data up to that session only."""
    close, volume = df["close"].astype(float), df["volume"].astype(float)
    high, low = df["high"].astype(float), df["low"].astype(float)
    prev_avg_vol = volume.rolling(20, min_periods=20).mean().shift(1)
    rng = (high - low).replace(0, np.nan)
    return pd.DataFrame({
        "jump": close / close.shift(1) - 1,
        "volume_ratio": volume / prev_avg_vol,
        "close_location": (close - low) / rng,
        "dollar_volume": (close * volume).rolling(20, min_periods=20).mean().shift(1),
        "close": close,
    }, index=df.index)


def is_rocket(f: pd.DataFrame, min_jump: float) -> pd.Series:
    return ((f["jump"] >= min_jump) & (f["volume_ratio"] >= VOLUME_MULT) & (f["close_location"] >= MIN_CLOSE_LOCATION)
            & (f["close"] >= MIN_PRICE) & (f["dollar_volume"] >= MIN_DOLLAR_VOLUME)).fillna(False)


def eligible(f: pd.DataFrame) -> pd.Series:
    """Liquidity filter alone — what random baseline entries must also pass."""
    return ((f["close"] >= MIN_PRICE) & (f["dollar_volume"] >= MIN_DOLLAR_VOLUME)).fillna(False)


def trailing_exit(opens: np.ndarray, closes: np.ndarray, signal_i: int, trail: float,
                  max_hold: int = MAX_HOLD, take_profit: float = 0.0) -> tuple[int, float, str] | None:
    """Buy at the open after `signal_i`; returns (exit index, exit price,
    reason) or None if the exit isn't known yet (data ends first).
    `take_profit` > 0 also sells after a close at least that far above the fill."""
    entry = signal_i + 1
    if entry >= len(opens) or not math.isfinite(opens[entry]):
        return None
    fill = peak = opens[entry]
    for k in range(entry, len(closes)):
        c = closes[k]
        if not math.isfinite(c):
            continue
        peak = max(peak, c)
        held = k - entry + 1
        reason = ("trail" if c <= peak * (1 - trail)
                  else "target" if take_profit > 0 and c >= fill * (1 + take_profit)
                  else "time" if held >= max_hold else None)
        if reason:
            if k + 1 >= len(opens) or not math.isfinite(opens[k + 1]):
                return None
            return k + 1, float(opens[k + 1]), reason
    return None


def symbol_rows(symbol: str, df: pd.DataFrame, dates: np.ndarray, params: RocketParams, baseline: bool) -> list[dict]:
    """Rocket trades (or, with `baseline`, random-date trades under the same
    liquidity filter and exit) for one stock."""
    f = event_features(df)
    opens, closes = df["open"].to_numpy(float), df["close"].to_numpy(float)
    if baseline:
        ok = eligible(f).to_numpy()
        idx = [i for i in range(21, len(df) - 1, BASELINE_EVERY) if ok[i]]
    else:
        idx = np.flatnonzero(is_rocket(f, params.min_jump).to_numpy()).tolist()
    rows = []
    for i in idx:
        ex = trailing_exit(opens, closes, i, params.trail)
        if ex is None:
            continue
        k, price, reason = ex
        fill = float(opens[i + 1])
        rows.append({
            "symbol": symbol, "date": dates[i], "entry_date": dates[i + 1], "exit_date": dates[k], "i": i, "exit_i": k,
            "fill": fill, "exit_raw": price, "reason": reason, "hold_bars": k - i - 1,
            "jump": float(f["jump"].iloc[i]), "volume_ratio": float(f["volume_ratio"].iloc[i]),
            # Research's portfolio simulator sizes by stop distance; rockets are
            # equal weight, expressed through `weight` there instead.
            "stop_dist_pct": params.trail * 100,
        })
    return rows


def with_costs(rows: pd.DataFrame, cost_bps: float) -> pd.DataFrame:
    c = cost_bps / 10000.0
    ret = (rows["exit_raw"] * (1 - c) / (rows["fill"] * (1 + c)) - 1) * 100
    return rows.assign(ret_pct=ret, r_multiple=ret / (rows["stop_dist_pct"]))


def monthly_excess(trades: pd.DataFrame, baseline: pd.DataFrame) -> dict:
    """Month-by-month mean net return of rocket trades minus random entries
    in the same stocks; t-statistic over months."""
    if trades.empty or baseline.empty:
        return {"months": 0}
    a = trades.groupby(trades["date"].str[:7])["ret_pct"].mean()
    b = baseline.groupby(baseline["date"].str[:7])["ret_pct"].mean()
    diff = (a - b).dropna()
    if len(diff) < 6 or diff.std(ddof=1) == 0:
        return {"months": int(len(diff))}
    return {"months": int(len(diff)), "avg_excess_pct": round(float(diff.mean()), 3),
            "t_month": round(float(diff.mean() / diff.std(ddof=1) * math.sqrt(len(diff))), 2)}


def trade_summary(t: pd.DataFrame) -> dict:
    if t.empty:
        return {"n": 0}
    r = t["ret_pct"]
    return {"n": int(len(t)), "win_rate": round(float((r > 0).mean()), 3), "avg_ret_pct": round(float(r.mean()), 2),
            "median_ret_pct": round(float(r.median()), 2), "big_winners_pct": round(float((r >= 50).mean()), 4),
            "worst_pct": round(float(r.min()), 1), "best_pct": round(float(r.max()), 1),
            "avg_hold": round(float(t["hold_bars"].mean()), 1)}


# Pre-registered gates (fixed before any rocket result was seen). Stricter
# than the rotation's because free small-cap data flatters every test.
GATE_MIN_T = 2.0
GATE_MAX_DRAWDOWN = -50.0


def rocket_gates(entry: dict, spy_tv: dict, spy_full: dict) -> dict:
    tv, full = entry["portfolio_train_val"], entry["portfolio"]
    checks = {
        "beats_random_entries_same_stocks": (entry["excess_train_val"].get("t_month") or 0) >= GATE_MIN_T,
        "beats_spy_train_val": ((tv.get("cagr_pct") or -99) > (spy_tv.get("cagr_pct") or 0)
                                and (tv.get("sharpe") or -9) > (spy_tv.get("sharpe") or 0)),
        "holds_in_2015_largecaps": (entry["excess_largecap"].get("avg_excess_pct") or -1) > 0,
        "without_top3_beats_spy": (entry.get("without_top3", {}).get("cagr_pct") or -99) >= spy_full["cagr_pct"],
        "drawdown_tolerable": (full.get("max_drawdown_pct") or -100) >= GATE_MAX_DRAWDOWN,
    }
    return {"passes": all(checks.values()), "checks": checks}


# ---------------------------------------------------------------------------
# Earnings rockets (post-earnings-announcement drift, PEAD)
# ---------------------------------------------------------------------------
# The documented version of the rocket idea: a company beats analysts'
# EPS estimate AND the stock jumps on it. The reaction is measured over the
# two sessions after the announcement (close before -> close of the second
# session), so it doesn't matter whether the report came before the open or
# after the close; the buy is at the next open after that. Fixed before any
# result was seen.

EARNINGS_MAX_HOLD = 60   # the drift is documented over roughly a quarter
EARNINGS_TRAIL = 0.25


@dataclass(frozen=True)
class EarningsParams:
    min_surprise_pct: float = 0.0   # EPS surprise in percent (> this)
    min_reaction: float = 0.05      # 2-session price reaction
    min_volume_ratio: float = 0.0   # 0 = no extra volume requirement beyond `eligible()`
    min_rs: float = 0.0             # 0 = no requirement; else 6-month RS percentile (0-1) at entry
    trail: float = EARNINGS_TRAIL   # exit: close this far below the highest close
    take_profit: float = 0.0        # exit: close this far above the fill (0 = none)
    max_hold: int = EARNINGS_MAX_HOLD   # exit: after this many sessions at the latest

    @property
    def name(self) -> str:
        parts = [f"EPS surprise>{self.min_surprise_pct:g}%", f"reaction>={self.min_reaction * 100:g}%"]
        if self.min_volume_ratio > 0:
            parts.append(f"volume>={self.min_volume_ratio:g}x")
        if self.min_rs > 0:
            parts.append(f"RS>={self.min_rs:g}")
        if self.trail != EARNINGS_TRAIL:
            parts.append(f"trail {self.trail * 100:g}%")
        if self.take_profit > 0:
            parts.append(f"take-profit +{self.take_profit * 100:g}%")
        if self.max_hold != EARNINGS_MAX_HOLD:
            parts.append(f"max {self.max_hold} days")
        return ", ".join(parts)


EARNINGS_GRID = [EarningsParams(s, r) for s in (0.0, 10.0) for r in (0.05, 0.10)] + [
    # Stricter, "clearer" rockets: a bigger beat, a bigger reaction confirmed
    # by heavy volume (not just the price move), in a stock that was already
    # a relative-strength leader going in. Fewer signals, each one meant to
    # be more trustworthy — still paper-only until this clears the gates.
    EarningsParams(min_surprise_pct=20.0, min_reaction=0.10, min_volume_ratio=2.0, min_rs=0.8),
    EarningsParams(min_surprise_pct=20.0, min_reaction=0.15, min_volume_ratio=2.0, min_rs=0.8),
] + [
    # Owner's question (2026-11-09): would a tighter stop or a take-profit do
    # better? Same entries as the live paper rule (app.live_rockets
    # PAPER_PARAMS), only the exit changes. Fixed before the run.
    EarningsParams(min_surprise_pct=20.0, min_reaction=0.10, min_volume_ratio=2.0, min_rs=0.8, **exit_)
    for exit_ in ({"trail": 0.10}, {"trail": 0.15}, {"take_profit": 0.30}, {"take_profit": 0.50},
                  {"trail": 0.15, "take_profit": 0.30})
] + [
    # Owner's question (2026-11-17): more buys and sells — the live broad rule
    # (beat + >=10 % reaction) with shorter maximum holds. Fixed before the run.
    EarningsParams(min_surprise_pct=0.0, min_reaction=0.10, max_hold=days) for days in (5, 10, 20)
]


def fetch_earnings(symbols: list[str], sleep: float = 0.3) -> tuple[dict[str, pd.DataFrame], dict[str, str]]:
    """Historical earnings dates with EPS estimate / reported / surprise from
    Yahoo. Failures are reported, never filled in."""
    import time

    import yfinance as yf

    out, failed = {}, {}
    for symbol in symbols:
        try:
            df = yf.Ticker(symbol).get_earnings_dates(limit=60)
            col = next((c for c in df.columns if "Surprise" in c), None) if df is not None else None
            if df is None or df.empty or col is None:
                failed[symbol] = "no earnings history"
                continue
            out[symbol] = df.rename(columns={col: "surprise_pct"})[["surprise_pct"]].dropna()
        except Exception as exc:  # yfinance raises many types
            failed[symbol] = f"{type(exc).__name__}: {exc}"
        time.sleep(sleep)
    return out, failed


def earnings_rows(symbol: str, df: pd.DataFrame, dates: np.ndarray, earnings: pd.DataFrame,
                  params: EarningsParams, rs: dict[str, float] | None = None) -> list[dict]:
    """`rs`: {date_str: cross-sectional 6-month relative-strength percentile}
    for this symbol, from `rs_percentiles()` — only needed when `params.min_rs
    > 0`. A date missing from `rs` is treated as RS unknown, never guessed,
    so the row is dropped rather than assumed to pass."""
    close_time = df["close_time"]
    opens, closes = df["open"].to_numpy(float), df["close"].to_numpy(float)
    feat = event_features(df)
    ok = eligible(feat).to_numpy()
    vol_ratio = feat["volume_ratio"].to_numpy(float)
    rows = []
    for ts, e in earnings.iterrows():
        ts = pd.Timestamp(ts)
        ts = ts.tz_localize("America/New_York") if ts.tzinfo is None else ts
        after = np.flatnonzero((close_time > ts).to_numpy())
        if not len(after):
            continue
        d0 = int(after[0])
        d1 = d0 + 1
        if d0 < 1 or d1 + 1 >= len(df) or not ok[d1]:
            continue
        reaction = closes[d1] / closes[d0 - 1] - 1
        if not (e["surprise_pct"] > params.min_surprise_pct and reaction >= params.min_reaction):
            continue
        if params.min_volume_ratio > 0:
            # Confirmed by volume on either reaction session, not just the price move.
            best_vol = np.nanmax(vol_ratio[d0:d1 + 1])
            if not (np.isfinite(best_vol) and best_vol >= params.min_volume_ratio):
                continue
        if params.min_rs > 0:
            rs_val = (rs or {}).get(dates[d1])
            if rs_val is None or rs_val < params.min_rs:
                continue
        ex = trailing_exit(opens, closes, d1, params.trail, params.max_hold, params.take_profit)
        if ex is None:
            continue
        k, price, reason = ex
        rows.append({
            "symbol": symbol, "date": dates[d1], "entry_date": dates[d1 + 1], "exit_date": dates[k], "i": d1, "exit_i": k,
            "fill": float(opens[d1 + 1]), "exit_raw": price, "reason": reason, "hold_bars": k - d1 - 1,
            "jump": float(reaction), "surprise_pct": float(e["surprise_pct"]),
            # Descriptive features for app.research.rocket_lessons (never used to pick trades here):
            "day2_pct": float(closes[d1] / closes[d0] - 1),                 # 2nd reaction day: kept going or faded
            "gap_pct": float(opens[d1 + 1] / closes[d1] - 1),               # overnight move into our buy
            "best_volume_ratio": float(np.nanmax(vol_ratio[d0:d1 + 1])) if np.isfinite(vol_ratio[d0:d1 + 1]).any() else None,
            "ret_6m_pct": float(closes[d0 - 1] / closes[d0 - 127] - 1) * 100 if d0 >= 127 else None,
            "rs": (rs or {}).get(dates[d1]),
            "price": float(closes[d1]),
            "volume_ratio": float(e["surprise_pct"]),   # portfolio rank: biggest surprise first
            "stop_dist_pct": params.trail * 100,
        })
    return rows


def rs_percentiles(frames: dict[str, pd.DataFrame], dates: dict[str, np.ndarray]) -> dict[str, dict[str, float]]:
    """Cross-sectional 6-month-return percentile (0-1, 1 = strongest) per
    symbol per session date — the exact same definition the live rotation
    ranks by (app.rotation.RS_LOOKBACK, kind="6m"), so a `min_rs` here means
    what it says: "already a relative-strength leader by the rotation's own
    yardstick", not a bespoke one invented just for rockets."""
    from app.rotation import RS_LOOKBACK

    all_dates = sorted(set().union(*(set(d) for d in dates.values()))) if dates else []
    wide = pd.DataFrame({s: pd.Series(df["close"].to_numpy(float), index=dates[s]) for s, df in frames.items()})
    wide = wide.reindex(all_dates)
    rs = (wide / wide.shift(RS_LOOKBACK) - 1).rank(axis=1, pct=True)
    return {s: rs[s].dropna().to_dict() for s in frames}


def earnings_baseline_rows(symbol: str, df: pd.DataFrame, dates: np.ndarray) -> list[dict]:
    """Random-date entries in the same stock, same liquidity filter and the
    same exit (25% trail, 60 sessions)."""
    opens, closes = df["open"].to_numpy(float), df["close"].to_numpy(float)
    ok = eligible(event_features(df)).to_numpy()
    rows = []
    for i in range(21, len(df) - 1, BASELINE_EVERY):
        if not ok[i]:
            continue
        ex = trailing_exit(opens, closes, i, EARNINGS_TRAIL, EARNINGS_MAX_HOLD)
        if ex is None:
            continue
        k, price, reason = ex
        rows.append({"symbol": symbol, "date": dates[i], "entry_date": dates[i + 1], "exit_date": dates[k], "i": i,
                     "exit_i": k, "fill": float(opens[i + 1]), "exit_raw": price, "reason": reason,
                     "hold_bars": k - i - 1, "volume_ratio": 0.0, "stop_dist_pct": EARNINGS_TRAIL * 100})
    return rows


# Owner's question (2026-12-08): "can we raise the risk, it's going slowly".
# The live paper rule (app.live_rockets.PAPER_PARAMS) with riskier sizing;
# app.research.sizing_results backtests each. Fixed before the run.
SIZING_RULE = EarningsParams(min_surprise_pct=0.0, min_reaction=0.10)
SIZING_VARIANTS = [
    {"label": "10 x 10% (now)", "weight": 0.10, "max_open": 10},
    {"label": "5 x 20%", "weight": 0.20, "max_open": 5},
    {"label": "3 x 33%", "weight": 1 / 3, "max_open": 3},
    {"label": "10 x 15%, 1.5x borrowed (6%/yr)", "weight": 0.10, "max_open": 10, "leverage": 1.5, "borrow_rate": 0.06},
    {"label": "10 x 20%, 2x borrowed (6%/yr)", "weight": 0.10, "max_open": 10, "leverage": 2.0, "borrow_rate": 0.06},
]
