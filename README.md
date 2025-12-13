# Bitcoin Volatility Dashboard

A comprehensive data visualization dashboard for analyzing Bitcoin price movements, volatility patterns, and risk metrics.
Built with Dash and Plotly to support financial literacy (SDG 4) and economic growth understanding (SDG 8).

## Features

- **Interactive Price Charts**: View Bitcoin price history with customizable date ranges and linear/logarithmic scaling
- **Volume Analysis**: Track trading volume patterns alongside price movements
- **Volatility Metrics**: Calculate and visualize 30-day and 90-day rolling volatility (annualized)
- **Drawdown Analysis**: Monitor peak-to-trough declines and maximum drawdown over time
- **Monthly Returns Heatmap**: Identify seasonal patterns and monthly performance trends
- **Yearly Risk Summary**: Compare maximum drawdowns across different years
- **Candlestick Charts**: Detailed OHLC (Open-High-Low-Close) view of recent price action
- **Dark/Light Theme**: Toggle between dark and light display modes
- **Key Metrics Cards**: Real-time summary of current price, period change, highs/lows, and risk indicators

## Project Structure

```text
.
├── pyproject.toml             # Project configuration and dependencies
├── data_original.csv          # Raw minute-level Bitcoin data
├── data_aggregated.csv        # Pre-processed daily data (generated)
├── main.py                    # Application entry point
└── modules/
    ├── data.py               # Data loading and processing
    ├── components.py         # UI component definitions
    └── callbacks.py          # Interactive callback handlers
```

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

```bash
# Install dependencies
uv sync

# Or if you need to install uv first
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Usage

1. Place your Bitcoin historical data in `data_original.csv` (minute-level data with columns: Timestamp, Open, High, Low, Close, Volume)

2. Run the dashboard:

```bash
uv run python main.py
```

1. Open your browser to `http://localhost:8050`

## Data Processing

The application automatically processes minute-level data into daily aggregates on first run:

- **OHLC aggregation**: First open, max high, min low, last close per day
- **Volume summation**: Total trading volume per day
- **Returns calculation**: Daily percentage changes
- **Volatility metrics**: Rolling standard deviation annualized
- **Drawdown tracking**: Continuous peak-to-trough decline measurement

Processed data is cached in `data_aggregated.csv` for faster subsequent loads.

## Technical Details

### Volatility Calculation

Volatility is calculated as the rolling standard deviation of daily returns, annualized using:

```text
volatility = std(returns, window) × √365 × 100
```

### Drawdown Calculation

Drawdown represents the percentage decline from the previous peak:

```text
drawdown = (current_price - cumulative_max) / cumulative_max × 100
```

### Theme Support

The dashboard includes a theme toggle that dynamically updates all component styles and chart templates for optimal viewing in both light and dark environments.

## Data Source

This project uses Bitcoin historical data from Kaggle (mczielinski/bitcoin-historical-data).

## Team

- **Castillo, Johann Louise V.**
- **Pascual, Iñigo Miguel A.**
- **Rodriguez, Jason Lloyd T.**
