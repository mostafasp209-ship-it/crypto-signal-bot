"""Fail-closed market quality and risk filters for linear crypto markets."""
from __future__ import annotations

import math
import os

MIN_QUOTE_VOLUME_USDT = float(os.getenv("MIN_QUOTE_VOLUME_USDT", "5000000"))
MAX_RISK_PCT = 0.025
MIN_ENTRY_PRICE = 0.01
MAX_ABS_SLIPPAGE_USD = 3.0
LEVERAGED_SUFFIXES = ("3L", "3S", "5L", "5S", "BULL", "BEAR")
EXACT_BLACKLIST = {
    "RMSI", "RCSCO", "RPANW", "RMU", "RAMD", "RAVGO", "RLITE", "RMRVL", "RLS",
}


def is_tradable_symbol(symbol, quote_volume=None, entry_price=None, verbose=True):
    """Reject questionable symbols and incomplete market data.

    Missing/non-finite volume is rejected rather than silently bypassing the
    liquidity gate. This prevents a ticker/API failure from admitting an
    unverified market into the scan universe.
    """
    base = (symbol or "").split("/")[0].split(":")[0].upper()

    if not base or base in EXACT_BLACKLIST or base.endswith(LEVERAGED_SUFFIXES):
        if verbose:
            print(f"[FILTER] {symbol}: invalid or blacklisted base '{base}'")
        return False

    if quote_volume is None:
        if verbose:
            print(f"[FILTER] {symbol}: quoteVolume missing; fail-closed liquidity filter")
        return False
    try:
        volume = float(quote_volume)
    except (TypeError, ValueError):
        volume = math.nan
    if not math.isfinite(volume) or volume < MIN_QUOTE_VOLUME_USDT:
        if verbose:
            print(f"[FILTER] {symbol}: invalid/low quoteVolume {quote_volume!r}; minimum={MIN_QUOTE_VOLUME_USDT:.0f}")
        return False

    if entry_price is not None:
        try:
            price = float(entry_price)
        except (TypeError, ValueError):
            price = math.nan
        if not math.isfinite(price) or price < MIN_ENTRY_PRICE:
            if verbose:
                print(f"[FILTER] {symbol}: invalid/low entry price {entry_price!r}")
            return False

    return True
