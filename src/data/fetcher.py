import yfinance as yf
import pandas as pd


def fetch_ohlcv(
    ticker: str,
    start: str = "2020-01-01",
    end: str | None = None,
    interval: str = "1d",
) -> pd.DataFrame:
    """Download OHLCV data from Yahoo Finance.

    Returns a DataFrame with columns: Open, High, Low, Close, Volume
    indexed by Date.
    """
    df = yf.download(ticker, start=start, end=end, interval=interval, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.droplevel(1)
    df.index.name = "Date"
    return df


def fetch_multiple(
    tickers: list[str],
    start: str = "2020-01-01",
    end: str | None = None,
) -> dict[str, pd.DataFrame]:
    """Download OHLCV data for multiple tickers."""
    return {t: fetch_ohlcv(t, start, end) for t in tickers}
