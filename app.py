import streamlit as st

from analysis import (
    load_swap_data,
    calculate_monthly_metrics,
    classify_trade_direction,
    calculate_monthly_direction,
    get_largest_swaps,
    calculate_hourly_activity,
    calculate_daily_activity
)

from charts import (
    plot_monthly_volume,
    plot_monthly_swaps,
    plot_average_trade_size,
    plot_monthly_direction,
    plot_largest_swaps,
    plot_hourly_activity,
    plot_daily_activity
)


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="DEX Activity Dashboard",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# Load and prepare dashboard data
# --------------------------------------------------

@st.cache_data(ttl=300)
def get_dashboard_data():

    swaps_df = load_swap_data()

    classified_df = classify_trade_direction(swaps_df)

    monthly_metrics = calculate_monthly_metrics(swaps_df)

    monthly_direction = calculate_monthly_direction(classified_df)

    largest_swaps = get_largest_swaps(classified_df)

    hourly_activity = calculate_hourly_activity(classified_df)

    daily_activity = calculate_daily_activity(classified_df)

    return (
        swaps_df,
        classified_df,
        monthly_metrics,
        monthly_direction,
        largest_swaps,
        hourly_activity,
        daily_activity
    )


# --------------------------------------------------
# Dashboard title and description
# --------------------------------------------------

st.title("DEX Activity Dashboard")

st.markdown(
    """
    ### Uniswap V3 — WETH / USDC

    On-chain trading activity analysis for an Ethereum
    Uniswap V3 liquidity pool.

    **Analysis period:** 18 December 2025 – 18 December 2026
    """
)

st.divider()


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("Dashboard Information")

st.sidebar.markdown(
    """
    **Data source**

    Ethereum Mainnet

    **Protocol**

    Uniswap V3

    **Trading pair**

    WETH / USDC

    **Fee tier**

    0.05%

    **Analysis period**

    December 2025 – December 2026

    **Data storage**

    PostgreSQL

    **Visualisation**

    Plotly
    """
)

st.sidebar.divider()

st.sidebar.caption(
    "DEX Activity Dashboard | Data Science & Web3 Portfolio Project"
)


# --------------------------------------------------
# Load data
# --------------------------------------------------

try:

    (
        swaps_df,
        classified_df,
        monthly_metrics,
        monthly_direction,
        largest_swaps,
        hourly_activity,
        daily_activity
    ) = get_dashboard_data()

except Exception as error:

    st.error("Unable to load dashboard data.")

    st.exception(error)

    st.stop()


if swaps_df.empty:

    st.warning("No swap data was returned for the selected period.")

    st.stop()


# --------------------------------------------------
# Calculate KPI metrics
# --------------------------------------------------

total_volume = swaps_df["amount_usd"].sum()

total_swaps = len(swaps_df)

average_trade_size = total_volume / total_swaps if total_swaps else 0

direction_counts = classified_df["trade_direction"].value_counts()

buy_swaps = direction_counts.get("Buy WETH", 0)

sell_swaps = direction_counts.get("Sell WETH", 0)

buy_sell_imbalance = buy_swaps - sell_swaps


# --------------------------------------------------
# KPI cards
# --------------------------------------------------

st.subheader("Key Trading Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    label="Total Trading Volume",
    value=f"${total_volume:,.0f}"
)

col2.metric(
    label="Total Swaps",
    value=f"{total_swaps:,}"
)

col3.metric(
    label="Average Trade Size",
    value=f"${average_trade_size:,.2f}"
)

col4.metric(
    label="Buy/Sell Imbalance",
    value=f"{buy_sell_imbalance:+,}"
)

st.caption(
    "Buy/sell imbalance represents the difference in the number "
    "of Buy WETH and Sell WETH swaps, not USD trading volume."
)

st.divider()


# --------------------------------------------------
# Monthly trading activity
# --------------------------------------------------

st.header("Monthly Trading Activity")

col1, col2 = st.columns(2)

with col1:

    st.plotly_chart(
        plot_monthly_volume(monthly_metrics),
        use_container_width=True
    )

with col2:

    st.plotly_chart(
        plot_monthly_swaps(monthly_metrics),
        use_container_width=True
    )


st.plotly_chart(
    plot_average_trade_size(monthly_metrics),
    use_container_width=True
)


st.divider()


# --------------------------------------------------
# Buy and sell activity
# --------------------------------------------------

st.header("Buy and Sell Activity")

st.plotly_chart(
    plot_monthly_direction(monthly_direction),
    use_container_width=True
)

st.caption(
    "Swap direction is classified from token amount signs. "
    "It describes the direction of the pool swap, not necessarily "
    "the trader's overall investment intent."
)


st.divider()


# --------------------------------------------------
# Largest swaps
# --------------------------------------------------

st.header("Largest Swaps")

col1, col2 = st.columns([3, 2])

with col1:

    st.plotly_chart(
        plot_largest_swaps(largest_swaps),
        use_container_width=True
    )

with col2:

    st.subheader("Top 10 Swap Records")

    st.dataframe(
        largest_swaps,
        hide_index=True,
        use_container_width=True,
        column_config={
            "timestamp": st.column_config.DatetimeColumn(
                "Timestamp",
                format="DD MMM YYYY HH:mm"
            ),
            "trade_direction": "Direction",
            "amount_usd": st.column_config.NumberColumn(
                "USD Value",
                format="$%.2f"
            )
        }
    )


st.divider()


# --------------------------------------------------
# Activity by time
# --------------------------------------------------

st.header("Trading Activity by Time")

col1, col2 = st.columns(2)

with col1:

    st.plotly_chart(
        plot_hourly_activity(hourly_activity),
        use_container_width=True
    )

with col2:

    st.plotly_chart(
        plot_daily_activity(daily_activity),
        use_container_width=True
    )


st.divider()


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.caption(
    """
    Data retrieved from an Ethereum Uniswap V3 liquidity pool.
    USD values represent swap values recorded in the underlying dataset.
    Hourly activity is displayed in UTC.
    """
)
