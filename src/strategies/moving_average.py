import pandas as pd
import numpy as np
from src.indicators.technical import sma


def sma_crossover_signals(
    prices: pd.Series,
    fast_window: int = 20,
    slow_window: int = 50,
) -> pd.DataFrame:
    """Generate buy/sell signals from SMA crossover.

    Buy when fast SMA crosses above slow SMA (golden cross).
    Sell when fast SMA crosses below slow SMA (death cross).

    Returns DataFrame with columns: fast_sma, slow_sma, signal, position.
    - signal:  1 = buy, -1 = sell, 0 = hold
    - position: 1 = long, 0 = flat (cumulative signal state)
    """
    fast_sma = sma(prices, fast_window)
    slow_sma = sma(prices, slow_window)

    signals = pd.DataFrame(index=prices.index)
    signals["price"] = prices
    signals["fast_sma"] = fast_sma
    signals["slow_sma"] = slow_sma

    signals["signal"] = 0
    signals.loc[fast_sma > slow_sma, "signal"] = 1
    signals.loc[fast_sma <= slow_sma, "signal"] = -1

    # Detect crossover points: signal changes from previous bar
    signals["position"] = signals["signal"].diff().fillna(0)
    signals["position"] = signals["position"].map({2: 1, -2: -1}).fillna(0).astype(int)

    return signals


def rsi_mean_reversion_signals(
    prices: pd.Series,
    rsi_series: pd.Series,
    oversold: float = 30,
    overbought: float = 70,
) -> pd.DataFrame:
    """Mean-reversion signals using RSI.

    Buy when RSI crosses below oversold threshold (expecting bounce).
    Sell when RSI crosses above overbought threshold (expecting pullback).
    """
    signals = pd.DataFrame(index=prices.index)
    signals["price"] = prices
    signals["rsi"] = rsi_series
    signals["signal"] = 0
    signals.loc[rsi_series < oversold, "signal"] = 1
    signals.loc[rsi_series > overbought, "signal"] = -1
    return signals
