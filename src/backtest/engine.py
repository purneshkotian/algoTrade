import pandas as pd
import numpy as np


class BacktestResult:
    """Container for backtest performance metrics."""

    def __init__(self, portfolio: pd.DataFrame, trades: list[dict]):
        self.portfolio = portfolio
        self.trades = trades

    @property
    def total_return(self) -> float:
        vals = self.portfolio["total"]
        return (vals.iloc[-1] - vals.iloc[0]) / vals.iloc[0]

    @property
    def annual_return(self) -> float:
        days = (self.portfolio.index[-1] - self.portfolio.index[0]).days
        return (1 + self.total_return) ** (365 / max(days, 1)) - 1

    @property
    def max_drawdown(self) -> float:
        cummax = self.portfolio["total"].cummax()
        drawdown = (self.portfolio["total"] - cummax) / cummax
        return drawdown.min()

    @property
    def sharpe_ratio(self, risk_free_rate: float = 0.05) -> float:
        daily_returns = self.portfolio["total"].pct_change().dropna()
        excess = daily_returns - risk_free_rate / 252
        if excess.std() == 0:
            return 0.0
        return np.sqrt(252) * excess.mean() / excess.std()

    @property
    def win_rate(self) -> float:
        if not self.trades:
            return 0.0
        wins = sum(1 for t in self.trades if t["pnl"] > 0)
        return wins / len(self.trades)

    @property
    def num_trades(self) -> int:
        return len(self.trades)

    def summary(self) -> dict:
        return {
            "total_return": f"{self.total_return:.2%}",
            "annual_return": f"{self.annual_return:.2%}",
            "max_drawdown": f"{self.max_drawdown:.2%}",
            "sharpe_ratio": f"{self.sharpe_ratio:.2f}",
            "num_trades": self.num_trades,
            "win_rate": f"{self.win_rate:.2%}",
        }


def run_backtest(
    signals: pd.DataFrame,
    initial_capital: float = 100_000,
    position_size: float = 1.0,
) -> BacktestResult:
    """Run a simple long-only backtest on signal DataFrame.

    Expects signals DataFrame to have 'price' and 'position' columns.
    position: 1 = enter long, -1 = exit long, 0 = no action.
    """
    cash = initial_capital
    shares = 0
    entry_price = 0.0
    trades: list[dict] = []

    portfolio = pd.DataFrame(index=signals.index, columns=["cash", "holdings", "total"])

    for i, (date, row) in enumerate(signals.iterrows()):
        price = row["price"]

        if row["position"] == 1 and shares == 0:
            shares_to_buy = int((cash * position_size) / price)
            cost = shares_to_buy * price
            cash -= cost
            shares = shares_to_buy
            entry_price = price

        elif row["position"] == -1 and shares > 0:
            revenue = shares * price
            pnl = revenue - (shares * entry_price)
            trades.append({
                "entry_date": entry_date,
                "exit_date": date,
                "entry_price": entry_price,
                "exit_price": price,
                "shares": shares,
                "pnl": pnl,
            })
            cash += revenue
            shares = 0

        if row["position"] == 1 and shares > 0:
            entry_date = date

        portfolio.loc[date, "cash"] = cash
        portfolio.loc[date, "holdings"] = shares * price
        portfolio.loc[date, "total"] = cash + shares * price

    portfolio = portfolio.astype(float)
    return BacktestResult(portfolio, trades)
