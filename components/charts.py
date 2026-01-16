"""
Chart Components
Reusable Plotly charts for stocks and crypto
"""
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from typing import Optional, List
import streamlit as st


def create_candlestick_chart(
    df: pd.DataFrame,
    title: str = "",
    show_volume: bool = True
) -> go.Figure:
    """
    Create an interactive candlestick chart

    Args:
        df: DataFrame with OHLCV data (Open, High, Low, Close, Volume)
        title: Chart title
        show_volume: Whether to show volume bars

    Returns:
        Plotly Figure object
    """
    if df.empty:
        fig = go.Figure()
        fig.add_annotation(text="No data available", x=0.5, y=0.5, showarrow=False)
        return fig

    # Create subplots if showing volume
    if show_volume and 'Volume' in df.columns:
        from plotly.subplots import make_subplots
        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.03,
            row_heights=[0.7, 0.3]
        )

        # Candlestick
        fig.add_trace(
            go.Candlestick(
                x=df.index,
                open=df['Open'],
                high=df['High'],
                low=df['Low'],
                close=df['Close'],
                name='Price',
                increasing_line_color='#00c853',
                decreasing_line_color='#ff1744'
            ),
            row=1, col=1
        )

        # Volume bars
        colors = ['#00c853' if close >= open else '#ff1744'
                  for close, open in zip(df['Close'], df['Open'])]
        fig.add_trace(
            go.Bar(
                x=df.index,
                y=df['Volume'],
                name='Volume',
                marker_color=colors,
                opacity=0.7
            ),
            row=2, col=1
        )

        fig.update_yaxes(title_text="Price", row=1, col=1)
        fig.update_yaxes(title_text="Volume", row=2, col=1)

    else:
        fig = go.Figure()
        fig.add_trace(
            go.Candlestick(
                x=df.index,
                open=df['Open'],
                high=df['High'],
                low=df['Low'],
                close=df['Close'],
                name='Price',
                increasing_line_color='#00c853',
                decreasing_line_color='#ff1744'
            )
        )

    fig.update_layout(
        title=title,
        xaxis_rangeslider_visible=False,
        template='plotly_white',
        height=500,
        margin=dict(l=50, r=50, t=50, b=50),
        showlegend=False
    )

    return fig


def create_line_chart(
    df: pd.DataFrame,
    column: str = 'Close',
    title: str = "",
    color: str = '#1f77b4'
) -> go.Figure:
    """
    Create a simple line chart

    Args:
        df: DataFrame with price data
        column: Column to plot
        title: Chart title
        color: Line color

    Returns:
        Plotly Figure object
    """
    if df.empty:
        fig = go.Figure()
        fig.add_annotation(text="No data available", x=0.5, y=0.5, showarrow=False)
        return fig

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df[column],
            mode='lines',
            name=column,
            line=dict(color=color, width=2),
            fill='tozeroy',
            fillcolor=f'rgba{tuple(int(color.lstrip("#")[i:i+2], 16) for i in (0, 2, 4)) + (0.1,)}'
        )
    )

    fig.update_layout(
        title=title,
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=50, b=50),
        xaxis_title='Date',
        yaxis_title='Price ($)'
    )

    return fig


def create_sparkline(data: List[float], color: str = '#1f77b4', height: int = 50) -> go.Figure:
    """
    Create a mini sparkline chart for inline display

    Args:
        data: List of values
        color: Line color (green if positive trend, red if negative)
        height: Chart height in pixels

    Returns:
        Plotly Figure object
    """
    if not data or len(data) < 2:
        return go.Figure()

    # Determine color based on trend
    if data[-1] >= data[0]:
        color = '#00c853'  # Green
    else:
        color = '#ff1744'  # Red

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            y=data,
            mode='lines',
            line=dict(color=color, width=1.5),
            fill='tozeroy',
            fillcolor=color.replace(')', ', 0.1)').replace('rgb', 'rgba'),
            showlegend=False
        )
    )

    fig.update_layout(
        height=height,
        margin=dict(l=0, r=0, t=0, b=0),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    return fig


def create_pie_chart(
    labels: List[str],
    values: List[float],
    title: str = "Portfolio Allocation"
) -> go.Figure:
    """
    Create a pie chart for portfolio allocation

    Args:
        labels: List of asset names
        values: List of values/amounts
        title: Chart title

    Returns:
        Plotly Figure object
    """
    colors = px.colors.qualitative.Set2

    fig = go.Figure()
    fig.add_trace(
        go.Pie(
            labels=labels,
            values=values,
            hole=0.4,
            marker_colors=colors[:len(labels)],
            textinfo='label+percent',
            textposition='outside'
        )
    )

    fig.update_layout(
        title=title,
        height=400,
        showlegend=True,
        legend=dict(orientation='h', yanchor='bottom', y=-0.2)
    )

    return fig


def create_performance_chart(
    portfolio_values: pd.Series,
    benchmark_values: Optional[pd.Series] = None,
    title: str = "Portfolio Performance"
) -> go.Figure:
    """
    Create a performance comparison chart

    Args:
        portfolio_values: Series of portfolio values over time
        benchmark_values: Optional benchmark (e.g., S&P 500) for comparison
        title: Chart title

    Returns:
        Plotly Figure object
    """
    fig = go.Figure()

    # Portfolio line
    fig.add_trace(
        go.Scatter(
            x=portfolio_values.index,
            y=portfolio_values,
            mode='lines',
            name='Your Portfolio',
            line=dict(color='#1f77b4', width=2)
        )
    )

    # Benchmark line
    if benchmark_values is not None and not benchmark_values.empty:
        fig.add_trace(
            go.Scatter(
                x=benchmark_values.index,
                y=benchmark_values,
                mode='lines',
                name='S&P 500',
                line=dict(color='#ff7f0e', width=2, dash='dash')
            )
        )

    fig.update_layout(
        title=title,
        template='plotly_white',
        height=400,
        xaxis_title='Date',
        yaxis_title='Value ($)',
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )

    return fig


def create_bar_chart(
    labels: List[str],
    values: List[float],
    title: str = "",
    color_by_value: bool = True
) -> go.Figure:
    """
    Create a bar chart (e.g., for top gainers/losers)

    Args:
        labels: X-axis labels
        values: Bar values
        title: Chart title
        color_by_value: Color bars green/red based on positive/negative

    Returns:
        Plotly Figure object
    """
    if color_by_value:
        colors = ['#00c853' if v >= 0 else '#ff1744' for v in values]
    else:
        colors = '#1f77b4'

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=labels,
            y=values,
            marker_color=colors,
            text=[f'{v:+.2f}%' if isinstance(v, float) else str(v) for v in values],
            textposition='outside'
        )
    )

    fig.update_layout(
        title=title,
        template='plotly_white',
        height=400,
        xaxis_title='',
        yaxis_title='Change (%)'
    )

    return fig


def add_moving_average(fig: go.Figure, df: pd.DataFrame, window: int = 50, color: str = 'orange') -> go.Figure:
    """
    Add a moving average line to an existing chart

    Args:
        fig: Existing Plotly figure
        df: DataFrame with 'Close' column
        window: Moving average window (e.g., 50, 200)
        color: Line color

    Returns:
        Updated Plotly Figure
    """
    if 'Close' not in df.columns or len(df) < window:
        return fig

    ma = df['Close'].rolling(window=window).mean()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=ma,
            mode='lines',
            name=f'{window}-day MA',
            line=dict(color=color, width=1, dash='dash')
        )
    )

    return fig
