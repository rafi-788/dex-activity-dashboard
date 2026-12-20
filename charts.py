import plotly.express as px
import plotly.graph_objects as go


# --------------------------------------------------
# Shared chart styling
# --------------------------------------------------

def apply_chart_layout(fig, title, y_title=None):

    fig.update_layout(
        title=title,
        template="plotly_white",
        height=420,
        margin=dict(l=40, r=30, t=70, b=40),
        hovermode="x unified",
        font=dict(
            family="Arial",
            size=13
        )
    )

    if y_title:
        fig.update_yaxes(title_text=y_title)

    return fig


# --------------------------------------------------
# 1. Monthly trading volume
# --------------------------------------------------

def plot_monthly_volume(monthly_df):

    fig = px.bar(
        monthly_df,
        x=monthly_df.index,
        y="total_volume_usd",
        labels={
            "x": "Month",
            "total_volume_usd": "Trading Volume (USD)"
        }
    )

    fig.update_traces(
        hovertemplate=(
            "Month: %{x|%b %Y}<br>"
            "Volume: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_xaxes(
        title_text="Month",
        tickformat="%b %Y"
    )

    fig.update_yaxes(
        title_text="Trading Volume (USD)",
        tickprefix="$",
        separatethousands=True
    )

    return apply_chart_layout(
        fig,
        "Monthly Trading Volume"
    )


# --------------------------------------------------
# 2. Monthly swap frequency
# --------------------------------------------------

def plot_monthly_swaps(monthly_df):

    fig = px.bar(
        monthly_df,
        x=monthly_df.index,
        y="total_swaps",
        labels={
            "x": "Month",
            "total_swaps": "Number of Swaps"
        }
    )

    fig.update_traces(
        hovertemplate=(
            "Month: %{x|%b %Y}<br>"
            "Swaps: %{y:,}"
            "<extra></extra>"
        )
    )

    fig.update_xaxes(
        title_text="Month",
        tickformat="%b %Y"
    )

    fig.update_yaxes(
        title_text="Number of Swaps",
        separatethousands=True
    )

    return apply_chart_layout(
        fig,
        "Monthly Swap Frequency"
    )


# --------------------------------------------------
# 3. Monthly average trade size
# --------------------------------------------------

def plot_average_trade_size(monthly_df):

    fig = px.line(
        monthly_df,
        x=monthly_df.index,
        y="average_trade_size",
        markers=True,
        labels={
            "x": "Month",
            "average_trade_size": "Average Trade Size (USD)"
        }
    )

    fig.update_traces(
        hovertemplate=(
            "Month: %{x|%b %Y}<br>"
            "Average Trade: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_xaxes(
        title_text="Month",
        tickformat="%b %Y"
    )

    fig.update_yaxes(
        title_text="Average Trade Size (USD)",
        tickprefix="$",
        separatethousands=True
    )

    return apply_chart_layout(
        fig,
        "Monthly Average Trade Size"
    )


# --------------------------------------------------
# 4. Monthly Buy WETH vs Sell WETH
# --------------------------------------------------

def plot_monthly_direction(monthly_direction):

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=monthly_direction.index,
            y=monthly_direction["Buy WETH"],
            name="Buy WETH",
            hovertemplate=(
                "Month: %{x|%b %Y}<br>"
                "Buy WETH: %{y:,}"
                "<extra></extra>"
            )
        )
    )

    fig.add_trace(
        go.Bar(
            x=monthly_direction.index,
            y=monthly_direction["Sell WETH"],
            name="Sell WETH",
            hovertemplate=(
                "Month: %{x|%b %Y}<br>"
                "Sell WETH: %{y:,}"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        barmode="group"
    )

    fig.update_xaxes(
        title_text="Month",
        tickformat="%b %Y"
    )

    fig.update_yaxes(
        title_text="Number of Swaps",
        separatethousands=True
    )

    return apply_chart_layout(
        fig,
        "Monthly Buy WETH vs Sell WETH"
    )


# --------------------------------------------------
# 5. Largest swaps
# --------------------------------------------------

def plot_largest_swaps(largest_swaps):

    chart_df = largest_swaps.copy()

    chart_df["swap_label"] = (
        chart_df["timestamp"].dt.strftime("%d %b %Y %H:%M")
    )

    fig = px.bar(
        chart_df,
        x="amount_usd",
        y="swap_label",
        color="trade_direction",
        orientation="h",
        labels={
            "amount_usd": "Swap Value (USD)",
            "swap_label": "Timestamp",
            "trade_direction": "Direction"
        }
    )

    fig.update_traces(
        hovertemplate=(
            "Time: %{y}<br>"
            "Direction: %{fullData.name}<br>"
            "Value: $%{x:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_xaxes(
        title_text="Swap Value (USD)",
        tickprefix="$",
        separatethousands=True
    )

    fig.update_yaxes(
        title_text="Swap Timestamp",
        categoryorder="array",
        categoryarray=chart_df["swap_label"].tolist()
    )

    return apply_chart_layout(
        fig,
        "10 Largest Swaps by USD Value"
    )


# --------------------------------------------------
# 6. Hourly swap activity
# --------------------------------------------------

def plot_hourly_activity(hourly_activity):

    fig = px.bar(
        hourly_activity,
        x="hour",
        y="total_swaps",
        labels={
            "hour": "Hour of Day (UTC)",
            "total_swaps": "Number of Swaps"
        }
    )

    fig.update_traces(
        hovertemplate=(
            "Hour: %{x}:00 UTC<br>"
            "Swaps: %{y:,}"
            "<extra></extra>"
        )
    )

    fig.update_xaxes(
        title_text="Hour of Day (UTC)",
        dtick=1
    )

    fig.update_yaxes(
        title_text="Number of Swaps",
        separatethousands=True
    )

    return apply_chart_layout(
        fig,
        "Swap Activity by Hour (UTC)"
    )


# --------------------------------------------------
# 7. Daily swap activity
# --------------------------------------------------

def plot_daily_activity(daily_activity):

    fig = px.bar(
        daily_activity,
        x="day_of_week",
        y="total_swaps",
        category_orders={
            "day_of_week": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday"
            ]
        },
        labels={
            "day_of_week": "Day of Week",
            "total_swaps": "Number of Swaps"
        }
    )

    fig.update_traces(
        hovertemplate=(
            "%{x}<br>"
            "Swaps: %{y:,}"
            "<extra></extra>"
        )
    )

    fig.update_xaxes(
        title_text="Day of Week"
    )

    fig.update_yaxes(
        title_text="Number of Swaps",
        separatethousands=True
    )

    return apply_chart_layout(
        fig,
        "Swap Activity by Day of Week"
    )