import yfinance as yf
from datetime import timedelta, timezone
import pandas as pd


def price_changes(ticker, published_datetime):
    """
    Calculate percent price changes for the ticker after the given published_datetime.
    Returns price changes for 1 hour, 4 hours, 1 week, and end-of-day (EOD).
    """
    # Download 7 days of 1-minute interval price data, adjusted for splits/dividends
    df = yf.download(ticker, period="7d", interval="1m", progress=False, auto_adjust=True)

    # Ensure datetime index is timezone-aware in UTC
    if df.index.tz is None:
        df = df.tz_localize('UTC')
    else:
        df = df.tz_convert('UTC')

    # Find index closest to the published datetime
    idx = df.index.searchsorted(published_datetime)
    if idx >= len(df):
        # If published_datetime is after available data, return empty dict
        return {}

    base = df.iloc[idx]["Close"]
    if isinstance(base, pd.Series):
        base = base.iloc[0]  # fallback if multiple rows match

    outs = {}
    deltas = {"1h": 1, "4h": 4, "1w": 7 * 24}  # hours to check after publish time

    # Calculate percent change for each delta time
    for label, hours in deltas.items():
        t = published_datetime + timedelta(hours=hours)
        pos = df.index.searchsorted(t)
        if pos >= len(df):
            pos = -1  # fallback to last available data point
        val = df.iloc[pos]["Close"]
        if isinstance(val, pd.Series):
            val = val.iloc[0]
        outs[label] = (val - base) / base * 100  # percent change

    # Calculate end-of-day percent change
    day = published_datetime.strftime("%Y-%m-%d")
    dayclose = df[df.index.strftime("%Y-%m-%d") == day]["Close"]
    if not dayclose.empty:
        if isinstance(dayclose.iloc[-1], pd.Series):
            last_close = dayclose.iloc[-1].iloc[0]
        else:
            last_close = dayclose.iloc[-1]
        outs["EOD"] = (last_close - base) / base * 100
    else:
        outs["EOD"] = None  # no data for that day

    return outs
