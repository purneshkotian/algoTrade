# Algo Trading Learning Project

A hands-on, progressive learning environment for algorithmic trading with Python.

## Prerequisites

- Python 3.10+
- Basic Python knowledge (pandas, numpy)
- Basic finance understanding (stocks, prices, returns)

## Quick Start

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd algoTrade
```

### 2. Create and activate a virtual environment

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Register the Jupyter kernel

The notebooks expect a kernel named **AlgoTrade (Python)**. Register it so Jupyter (and Cursor) can find it:

```bash
python -m ipykernel install --user --name algotrade --display-name "AlgoTrade (Python)"
```

### 5. Start learning

Open the notebooks in order, starting with `notebooks/01_data_fetching.ipynb`.

You can launch Jupyter from the terminal if you prefer the browser UI:

```bash
jupyter notebook
```

Or simply open the `.ipynb` files in **Cursor / VS Code** — they have built-in notebook support.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `Kernel not found` when opening a notebook | Run the kernel registration command from step 4 |
| `ModuleNotFoundError` for pandas, yfinance, etc. | Make sure your virtual environment is activated and you ran `pip install -r requirements.txt` |
| `python: command not found` | Use `python3` instead, or check your PATH |
| Notebooks won't render in VS Code / Cursor | Install the **Jupyter** extension from the Extensions panel |
| yfinance returns empty data | Check your internet connection; Yahoo Finance may also rate-limit requests — wait a minute and retry |

## Project Structure

```
algoTrade/
├── notebooks/                    # Progressive lessons — start here
│   ├── 01_data_fetching.ipynb    # Pulling & exploring market data
│   ├── 02_technical_indicators.ipynb  # SMA, RSI, MACD, Bollinger Bands
│   ├── 03_backtesting_basics.ipynb    # Your first backtest
│   ├── 04_strategy_optimization.ipynb # Parameter tuning & overfitting
│   └── 05_risk_management.ipynb       # Position sizing, stops, diversification
├── src/                          # Reusable library code
│   ├── data/fetcher.py           # Yahoo Finance data downloader
│   ├── indicators/technical.py   # Technical indicator functions
│   ├── strategies/moving_average.py  # SMA crossover & RSI strategies
│   └── backtest/engine.py        # Backtest runner & performance metrics
├── config/settings.py            # Default settings
└── requirements.txt              # Python dependencies
```

## Learning Roadmap

| Phase | Notebook        | Key Concepts                                               |
| ----- | --------------- | ---------------------------------------------------------- |
| 1     | Data Fetching   | OHLCV, returns, distributions, visualization               |
| 2     | Indicators      | SMA, EMA, RSI, MACD, Bollinger Bands, ATR                  |
| 3     | Backtesting     | Signal generation, simulated trading, performance metrics  |
| 4     | Optimization    | Parameter search, heatmaps, in-sample vs out-of-sample     |
| 5     | Risk Management | Position sizing, stop-losses, correlation, Kelly criterion |

## How to Use with Cursor

- **Ask questions**: Highlight any code and ask Cursor to explain it
- **Build new strategies**: Describe a strategy idea and ask Cursor to implement it
- **Debug**: Paste errors and ask for help
- **Extend**: Ask Cursor to add new indicators, strategies, or features to the src/ modules

## What's Next (After Completing All 5 Lessons)

- Paper trading with Alpaca API
- Event-driven architecture for live trading
- Machine learning features (sklearn, XGBoost)
- Sentiment analysis with news APIs
- Portfolio optimization (Markowitz, Black-Litterman)
