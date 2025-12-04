from pathlib import Path

import numpy
import pandas
from pandas import DataFrame


def aggregate_to_daily(minute_data_frame: DataFrame) -> DataFrame:
    minute_data_frame["Date"] = pandas.to_datetime(
        minute_data_frame["Timestamp"], unit="s"
    )
    minute_data_frame = minute_data_frame.sort_values("Date")
    minute_data_frame.set_index("Date", inplace=True)

    daily = (
        minute_data_frame.resample("D")
        .agg(
            {
                "Open": "first",
                "High": "max",
                "Low": "min",
                "Close": "last",
                "Volume": "sum",
            }
        )
        .dropna()
    )

    daily.reset_index(inplace=True)

    return daily


def load_and_prepare_data(
    input_file: Path = Path("data_original.csv"),
    output_file: Path = Path("data_aggregated.csv"),
) -> DataFrame:
    try:
        data_frame = pandas.read_csv(output_file, parse_dates=["Date"])
        print(f"Loaded {len(data_frame)} days of pre-aggregated data")
    except FileNotFoundError:
        minute_data_frame = pandas.read_csv(input_file)
        data_frame = aggregate_to_daily(minute_data_frame)
        data_frame.to_csv(output_file, index=False)
        print(
            f"Loaded {len(minute_data_frame):,} records, aggregated to {len(data_frame)} daily records"
        )

    data_frame = data_frame.sort_values("Date")
    data_frame = data_frame.dropna(subset=["Close"])

    data_frame["returns"] = data_frame["Close"].pct_change()

    data_frame["Year"] = data_frame["Date"].dt.year
    data_frame["Month"] = data_frame["Date"].dt.month
    data_frame["YearMonth"] = data_frame["Date"].dt.to_period("M")

    data_frame["volatility_30d"] = (
        data_frame["returns"].rolling(window=30).std() * numpy.sqrt(365) * 100
    )
    data_frame["volatility_90d"] = (
        data_frame["returns"].rolling(window=90).std() * numpy.sqrt(365) * 100
    )

    data_frame["cummax"] = data_frame["Close"].cummax()
    data_frame["drawdown"] = (
        (data_frame["Close"] - data_frame["cummax"]) / data_frame["cummax"]
    ) * 100
    data_frame["max_drawdown"] = data_frame["drawdown"].expanding().min()

    return data_frame


def prepare_monthly_returns_heatmap(data_frame: DataFrame) -> DataFrame:
    monthly = (
        data_frame.groupby("YearMonth")
        .agg({"Open": "first", "Close": "last"})
        .reset_index()
    )
    monthly["monthly_return"] = (
        (monthly["Close"] - monthly["Open"]) / monthly["Open"]
    ) * 100
    monthly["Year"] = monthly["YearMonth"].dt.year
    monthly["Month"] = monthly["YearMonth"].dt.month
    heatmap_data = monthly.pivot(index="Year", columns="Month", values="monthly_return")
    return heatmap_data


def prepare_yearly_drawdown_data(data_frame: DataFrame) -> DataFrame:
    yearly = data_frame.groupby("Year").agg({"drawdown": "min"}).reset_index()
    yearly.columns = ["Year", "Max_Drawdown"]
    return yearly


bitcoin_data = load_and_prepare_data()
