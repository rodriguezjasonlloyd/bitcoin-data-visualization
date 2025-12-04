from datetime import timedelta

import numpy
import pandas
from dash import Input, Output
from dash.html import Div
from plotly import subplots
from plotly.graph_objects import Bar, Candlestick, Figure, Heatmap, Scatter

from modules import components, data


def register_callbacks(app):
    @app.callback(
        Output("theme-store", "data"),
        Input("theme-toggle", "n_clicks"),
        prevent_initial_call=True,
    )
    def toggle_theme(n_clicks):
        """Toggle between dark and light theme."""
        if n_clicks is None:
            return {"dark": False}
        return {"dark": n_clicks % 2 == 1}

    @app.callback(
        [
            Output("root-container", "style"),
            Output("main-container", "style"),
            Output("theme-toggle", "children"),
            Output("theme-toggle", "style"),
            Output("header", "style"),
            Output("controls", "style"),
            Output("footer", "style"),
            Output("main-title", "style"),
            Output("subtitle", "style"),
            Output("team-info", "style"),
            Output("heatmap-title", "style"),
            Output("heatmap-desc", "style"),
            Output("yearly-dd-title", "style"),
            Output("yearly-dd-desc", "style"),
            Output("candle-title", "style"),
            Output("date-range-label", "style"),
            Output("scale-label", "style"),
            Output("volatility-label", "style"),
        ],
        Input("theme-store", "data"),
    )
    def update_theme_styles(theme_data):
        """Update all component styles based on theme."""
        is_dark = theme_data.get("dark", False)
        colors = components.get_theme_colors(is_dark)

        # Root container covers entire viewport
        root_style = {
            "backgroundColor": colors["bg"],
            "minHeight": "100vh",
            "width": "100%",
            "margin": "0",
            "padding": "0",
        }

        main_style = {
            "maxWidth": "1400px",
            "margin": "0 auto",
            "padding": "30px",
            "fontFamily": "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
            "color": colors["text"],
            "minHeight": "100vh",
        }

        toggle_icon = "🌙" if is_dark else "☀️"

        toggle_style = {
            "position": "absolute",
            "top": "20px",
            "right": "20px",
            "fontSize": "18px",
            "padding": "8px 12px",
            "border": f"1px solid {colors['border']}",
            "cursor": "pointer",
            "backgroundColor": colors["card_bg"],
            "color": colors["text"],
            "borderRadius": "8px",
            "transition": "all 0.3s ease",
        }

        header_style = {
            "position": "relative",
            "backgroundColor": colors["card_bg"],
            "padding": "30px 20px",
            "borderRadius": "10px",
            "marginBottom": "30px",
            "border": f"1px solid {colors['border']}",
            "boxShadow": "0 2px 8px rgba(0,0,0,0.1)",
        }

        controls_style = {
            "display": "flex",
            "flexWrap": "wrap",
            "alignItems": "flex-start",
            "gap": "10px",
            "marginBottom": "30px",
            "padding": "20px",
            "borderRadius": "8px",
            "backgroundColor": colors["card_bg"],
            "border": f"1px solid {colors['border']}",
            "boxShadow": "0 2px 8px rgba(0,0,0,0.1)",
        }

        footer_style = {
            "display": "flex",
            "flexWrap": "wrap",
            "gap": "20px",
            "marginTop": "40px",
            "padding": "20px",
            "borderRadius": "8px",
            "backgroundColor": colors["card_bg"],
            "border": f"1px solid {colors['border']}",
            "color": colors["text_secondary"],
            "boxShadow": "0 2px 8px rgba(0,0,0,0.1)",
        }

        title_style = {
            "textAlign": "center",
            "color": colors["text"],
            "marginBottom": "10px",
            "fontSize": "36px",
            "fontWeight": "600",
        }

        subtitle_style = {
            "textAlign": "center",
            "color": colors["text_secondary"],
            "fontSize": "16px",
            "marginBottom": "10px",
        }

        team_style = {
            "textAlign": "center",
            "color": colors["text_secondary"],
            "fontSize": "14px",
            "marginBottom": "30px",
        }

        section_title_style = {
            "color": colors["text"],
            "marginBottom": "15px",
            "fontSize": "24px",
            "fontWeight": "600",
        }

        section_desc_style = {
            "color": colors["text_secondary"],
            "fontSize": "14px",
            "marginBottom": "10px",
        }

        label_style = {
            "fontWeight": "bold",
            "marginBottom": "8px",
            "display": "block",
            "color": colors["text"],
            "fontSize": "14px",
        }

        return (
            root_style,
            main_style,
            toggle_icon,
            toggle_style,
            header_style,
            controls_style,
            footer_style,
            title_style,
            subtitle_style,
            team_style,
            section_title_style,
            section_desc_style,
            section_title_style,
            section_desc_style,
            section_title_style,
            label_style,
            label_style,
            label_style,
        )

    @app.callback(
        Output("metrics-cards", "children"),
        [
            Input("date-range", "start_date"),
            Input("date-range", "end_date"),
            Input("theme-store", "data"),
        ],
    )
    def update_metrics(start_date, end_date, theme_data):
        """Display key metrics cards based on selected date range."""
        is_dark = theme_data.get("dark", False)
        filtered_df = data.bitcoin_data[
            (data.bitcoin_data["Date"] >= start_date)
            & (data.bitcoin_data["Date"] <= end_date)
        ]

        if len(filtered_df) == 0:
            return Div("No data available for selected date range")

        current_price = filtered_df["Close"].iloc[-1]
        price_change = (
            (filtered_df["Close"].iloc[-1] - filtered_df["Close"].iloc[0])
            / filtered_df["Close"].iloc[0]
            * 100
        )
        max_price = filtered_df["Close"].max()
        min_price = filtered_df["Close"].min()
        avg_volatility = filtered_df["volatility_30d"].mean()
        max_dd = filtered_df["drawdown"].min()

        cards = Div(
            [
                components.create_metric_card(
                    "Current Price", f"${current_price:,.2f}", "#3498db", is_dark
                ),
                components.create_metric_card(
                    "Period Change",
                    f"{price_change:+.2f}%",
                    "#27ae60" if price_change >= 0 else "#e74c3c",
                    is_dark,
                ),
                components.create_metric_card(
                    "Highest Price", f"${max_price:,.2f}", "#9b59b6", is_dark
                ),
                components.create_metric_card(
                    "Lowest Price", f"${min_price:,.2f}", "#e67e22", is_dark
                ),
                components.create_metric_card(
                    "Avg Volatility (30d)", f"{avg_volatility:.2f}%", "#f39c12", is_dark
                ),
                components.create_metric_card(
                    "Max Drawdown", f"{max_dd:.2f}%", "#c0392b", is_dark
                ),
            ],
            style={
                "display": "flex",
                "justifyContent": "space-between",
                "flexWrap": "wrap",
                "gap": "10px",
            },
        )

        return cards

    @app.callback(
        Output("price-volume-chart", "figure"),
        [
            Input("date-range", "start_date"),
            Input("date-range", "end_date"),
            Input("scale-type", "value"),
            Input("theme-store", "data"),
        ],
    )
    def update_price_volume_chart(start_date, end_date, scale_type, theme_data):
        """Update price and volume chart."""
        is_dark = theme_data.get("dark", False)
        colors = components.get_theme_colors(is_dark)
        filtered_df = data.bitcoin_data[
            (data.bitcoin_data["Date"] >= start_date)
            & (data.bitcoin_data["Date"] <= end_date)
        ]

        fig = subplots.make_subplots(
            rows=2,
            cols=1,
            shared_xaxes=True,
            vertical_spacing=0.05,
            subplot_titles=("Bitcoin Price (USD)", "Trading Volume"),
            row_heights=[0.7, 0.3],
        )

        fig.add_trace(
            Scatter(
                x=filtered_df["Date"],
                y=filtered_df["Close"],
                name="Close Price",
                line=dict(color="#3498db", width=2),
                hovertemplate="<b>Date</b>: %{x}<br><b>Price</b>: $%{y:,.2f}<extra></extra>",
            ),
            row=1,
            col=1,
        )

        bar_colors = [
            "#27ae60" if row["Close"] >= row["Open"] else "#e74c3c"
            for _, row in filtered_df.iterrows()
        ]

        fig.add_trace(
            Bar(
                x=filtered_df["Date"],
                y=filtered_df["Volume"],
                name="Volume",
                marker_color=bar_colors,
                hovertemplate="<b>Date</b>: %{x}<br><b>Volume</b>: %{y:,.0f}<extra></extra>",
            ),
            row=2,
            col=1,
        )

        fig.update_yaxes(title_text="Price (USD)", type=scale_type, row=1, col=1)
        fig.update_yaxes(title_text="Volume", row=2, col=1)
        fig.update_xaxes(title_text="Date", row=2, col=1)

        fig.update_layout(
            height=600,
            hovermode="x unified",
            showlegend=True,
            template=colors["template"],
        )

        return fig

    @app.callback(
        Output("volatility-chart", "figure"),
        [
            Input("date-range", "start_date"),
            Input("date-range", "end_date"),
            Input("volatility-window", "value"),
            Input("theme-store", "data"),
        ],
    )
    def update_volatility_chart(start_date, end_date, window, theme_data):
        """Update volatility chart."""
        is_dark = theme_data.get("dark", False)
        colors = components.get_theme_colors(is_dark)
        filtered_df = data.bitcoin_data[
            (data.bitcoin_data["Date"] >= start_date)
            & (data.bitcoin_data["Date"] <= end_date)
        ]

        vol_col = f"volatility_{window}d"

        fig = Figure()

        fig.add_trace(
            Scatter(
                x=filtered_df["Date"],
                y=filtered_df[vol_col],
                name=f"{window}-Day Volatility",
                line=dict(color="#e74c3c", width=2),
                fill="tozeroy",
                fillcolor="rgba(231, 76, 60, 0.2)",
                hovertemplate="<b>Date</b>: %{x}<br><b>Volatility</b>: %{y:.2f}%<extra></extra>",
            )
        )

        avg_vol = filtered_df[vol_col].mean()
        fig.add_hline(
            y=avg_vol,
            line_dash="dash",
            line_color="gray",
            annotation_text=f"Average: {avg_vol:.2f}%",
            annotation_position="right",
        )

        fig.update_layout(
            title=f"Bitcoin {window}-Day Rolling Volatility (Annualized)",
            xaxis_title="Date",
            yaxis_title="Volatility (%)",
            height=400,
            hovermode="x",
            template=colors["template"],
        )

        return fig

    @app.callback(
        Output("drawdown-chart", "figure"),
        [
            Input("date-range", "start_date"),
            Input("date-range", "end_date"),
            Input("theme-store", "data"),
        ],
    )
    def update_drawdown_chart(start_date, end_date, theme_data):
        """Update drawdown chart."""
        is_dark = theme_data.get("dark", False)
        colors = components.get_theme_colors(is_dark)
        filtered_df = data.bitcoin_data[
            (data.bitcoin_data["Date"] >= start_date)
            & (data.bitcoin_data["Date"] <= end_date)
        ]

        fig = Figure()

        fig.add_trace(
            Scatter(
                x=filtered_df["Date"],
                y=filtered_df["drawdown"],
                name="Drawdown",
                line=dict(color="#c0392b", width=2),
                fill="tozeroy",
                fillcolor="rgba(192, 57, 43, 0.3)",
                hovertemplate="<b>Date</b>: %{x}<br><b>Drawdown</b>: %{y:.2f}%<extra></extra>",
            )
        )

        max_dd_idx = filtered_df["drawdown"].idxmin()
        max_dd_date = filtered_df.loc[max_dd_idx, "Date"]
        max_dd_val = filtered_df.loc[max_dd_idx, "drawdown"]

        fig.add_annotation(
            x=max_dd_date,
            y=max_dd_val,
            text=f"Max DD: {max_dd_val:.2f}%",
            showarrow=True,
            arrowhead=2,
            arrowcolor="#c0392b",
            ax=0,
            ay=-40,
        )

        fig.update_layout(
            title="Bitcoin Maximum Drawdown (% decline from peak)",
            xaxis_title="Date",
            yaxis_title="Drawdown (%)",
            height=400,
            hovermode="x",
            template=colors["template"],
        )

        return fig

    @app.callback(
        Output("monthly-returns-heatmap", "figure"),
        [
            Input("date-range", "start_date"),
            Input("date-range", "end_date"),
            Input("theme-store", "data"),
        ],
    )
    def update_monthly_heatmap(start_date, end_date, theme_data):
        """Update monthly returns calendar heatmap."""
        is_dark = theme_data.get("dark", False)
        colors = components.get_theme_colors(is_dark)
        filtered_df = data.bitcoin_data[
            (data.bitcoin_data["Date"] >= start_date)
            & (data.bitcoin_data["Date"] <= end_date)
        ]

        heatmap_data = data.prepare_monthly_returns_heatmap(filtered_df)

        month_names = [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun",
            "Jul",
            "Aug",
            "Sep",
            "Oct",
            "Nov",
            "Dec",
        ]

        fig = Figure(
            data=Heatmap(
                z=heatmap_data.values,
                x=month_names,
                y=heatmap_data.index,
                colorscale="RdYlGn",
                zmid=0,
                text=numpy.round(heatmap_data.values, 1),
                texttemplate="%{text}%",
                textfont={"size": 10},
                colorbar=dict(title="Return %"),
                hovertemplate="<b>%{y}</b> %{x}<br>Return: %{z:.2f}%<extra></extra>",
            )
        )

        fig.update_layout(
            title="Monthly Returns Heatmap (% change from month open to close)",
            xaxis_title="Month",
            yaxis_title="Year",
            height=500,
            template=colors["template"],
            yaxis=dict(autorange="reversed"),
        )

        return fig

    @app.callback(
        Output("yearly-drawdown-chart", "figure"),
        [
            Input("date-range", "start_date"),
            Input("date-range", "end_date"),
            Input("theme-store", "data"),
        ],
    )
    def update_yearly_drawdown(start_date, end_date, theme_data):
        """Update yearly maximum drawdown bar chart."""
        is_dark = theme_data.get("dark", False)
        colors = components.get_theme_colors(is_dark)
        filtered_df = data.bitcoin_data[
            (data.bitcoin_data["Date"] >= start_date)
            & (data.bitcoin_data["Date"] <= end_date)
        ]

        yearly_dd = data.prepare_yearly_drawdown_data(filtered_df)

        fig = Figure(
            data=[
                Bar(
                    x=yearly_dd["Year"],
                    y=yearly_dd["Max_Drawdown"],
                    marker_color="#c0392b",
                    text=numpy.round(yearly_dd["Max_Drawdown"], 1),
                    texttemplate="%{text}%",
                    textposition="outside",
                    hovertemplate="<b>%{x}</b><br>Max Drawdown: %{y:.2f}%<extra></extra>",
                )
            ]
        )

        fig.update_layout(
            title="Worst Drawdown by Year (Peak-to-Trough Decline)",
            xaxis_title="Year",
            yaxis_title="Maximum Drawdown (%)",
            height=400,
            template=colors["template"],
            xaxis=dict(tickmode="linear"),
        )

        return fig

    @app.callback(
        Output("candlestick-chart", "figure"),
        [Input("date-range", "end_date"), Input("theme-store", "data")],
    )
    def update_candlestick_chart(end_date, theme_data):
        """Update candlestick chart for last 90 days."""
        is_dark = theme_data.get("dark", False)
        colors = components.get_theme_colors(is_dark)
        end = pandas.to_datetime(end_date)
        start = end - timedelta(days=90)

        filtered_df = data.bitcoin_data[
            (data.bitcoin_data["Date"] >= start) & (data.bitcoin_data["Date"] <= end)
        ]

        fig = Figure(
            data=[
                Candlestick(
                    x=filtered_df["Date"],
                    open=filtered_df["Open"],
                    high=filtered_df["High"],
                    low=filtered_df["Low"],
                    close=filtered_df["Close"],
                    name="OHLC",
                    increasing_line_color="#27ae60",
                    decreasing_line_color="#e74c3c",
                )
            ]
        )

        fig.update_layout(
            xaxis_title="Date",
            yaxis_title="Price (USD)",
            height=400,
            xaxis_rangeslider_visible=False,
            template=colors["template"],
            hovermode="x",
        )

        return fig

    @app.callback(
        Output("date-range", "start_date"),
        Output("date-range", "end_date"),
        Input("date-range", "id"),
    )
    def set_initial_dates(_):
        return data.bitcoin_data["Date"].min(), data.bitcoin_data["Date"].max()
