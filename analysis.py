import pandas as pd
from sqlalchemy import text
from database import get_engine
import numpy as np


def load_swap_data():

    query = """
    SELECT
        id,
        timestamp,
        amount0,
        amount1,
        amount_usd
    FROM swaps
    WHERE timestamp >= '2025-12-18'
      AND timestamp <= '2026-12-19'
    ORDER BY timestamp;
    """

    engine = get_engine()

    swaps_df = pd.read_sql(text(query), engine)

    engine.dispose()

    return swaps_df

def calculate_monthly_metrics(swaps_df):

    swaps_df["timestamp"] = pd.to_datetime(
        swaps_df["timestamp"],
        utc=True
    )

    monthly_df = (
        swaps_df
        .groupby(pd.Grouper(key="timestamp", freq="MS"))
        .agg(
            total_swaps=("amount_usd", "count"),
            total_volume_usd=("amount_usd", "sum")
        )
    )

    monthly_df["average_trade_size"] = (
        monthly_df["total_volume_usd"] /
        monthly_df["total_swaps"]
    )

    return monthly_df

def classify_trade_direction(swaps_df):

    swaps_df = swaps_df.copy()

    conditions = [
        (swaps_df["amount0"] > 0) & (swaps_df["amount1"] < 0),
        (swaps_df["amount0"] < 0) & (swaps_df["amount1"] > 0)
    ]

    choices = ["Buy WETH", "Sell WETH"]

    swaps_df["trade_direction"] = np.select(
        conditions,
        choices,
        default="Unknown"
    )

    return swaps_df

def calculate_monthly_direction(classified_df):

    monthly_direction = (
        classified_df
        .pivot_table(
            index=pd.Grouper(key="timestamp", freq="MS"),
            columns="trade_direction",
            values="amount_usd",
            aggfunc="count",
            fill_value=0
        )
    )

    monthly_direction["buy_sell_imbalance"] = (
        monthly_direction["Buy WETH"] -
        monthly_direction["Sell WETH"]
    )

    return monthly_direction

def get_largest_swaps(classified_df, limit=10):

    largest_swaps = (
        classified_df
        .sort_values(
            by="amount_usd",
            ascending=False
        )
        .head(limit)
        [["timestamp", "trade_direction", "amount_usd"]]
    )

    return largest_swaps

def calculate_hourly_activity(classified_df):

    hourly_activity = (
        classified_df
        .groupby(classified_df["timestamp"].dt.hour)
        .size()
        .reset_index(name="total_swaps")
    )

    hourly_activity.columns = ["hour", "total_swaps"]

    return hourly_activity

def calculate_daily_activity(classified_df):

    day_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    daily_activity = (
        classified_df
        .groupby(classified_df["timestamp"].dt.day_name())
        .size()
        .reindex(day_order, fill_value=0)
        .reset_index(name="total_swaps")
    )

    daily_activity.columns = [
        "day_of_week",
        "total_swaps"
    ]

    return daily_activity