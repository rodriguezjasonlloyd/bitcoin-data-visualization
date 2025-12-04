from dash.dcc import DatePickerRange, Graph, RadioItems, Store
from dash.development.base_component import Component
from dash.html import H1, H3, Button, Div, Label, P


def get_theme_colors(is_dark: bool) -> dict:
    if is_dark:
        return {
            "bg": "#1e1e1e",
            "card_bg": "#2d2d2d",
            "text": "#e0e0e0",
            "text_secondary": "#b0b0b0",
            "border": "#404040",
            "template": "plotly_dark",
        }
    else:
        return {
            "bg": "#ffffff",
            "card_bg": "#f8f9fa",
            "text": "#2c3e50",
            "text_secondary": "#7f8c8d",
            "border": "#e0e0e0",
            "template": "plotly_white",
        }


def create_metric_card(title, value, color, theme):
    colors = get_theme_colors(theme)

    return Div(
        [
            P(
                title,
                style={
                    "margin": "0",
                    "fontSize": "14px",
                    "color": colors["text_secondary"],
                },
            ),
            P(
                value,
                style={
                    "margin": "5px 0 0 0",
                    "fontSize": "24px",
                    "fontWeight": "bold",
                    "color": color,
                },
            ),
        ],
        style={
            "backgroundColor": colors["card_bg"],
            "padding": "15px",
            "borderRadius": "8px",
            "boxShadow": "0 2px 4px rgba(0,0,0,0.1)",
            "flex": "1",
            "minWidth": "150px",
            "margin": "5px",
            "border": f"1px solid {colors['border']}",
        },
    )


def create_app_layout() -> Component:
    return Div(
        id="root-container",
        children=[
            Div(
                id="main-container",
                children=[
                    Div(
                        [
                            H1(
                                "Bitcoin Volatility Dashboard",
                                id="main-title",
                                style={"textAlign": "center", "marginBottom": "10px"},
                            ),
                            P(
                                "Data Visualization to Support Financial Literacy (SDG 4) and Economic Growth (SDG 8)",
                                id="subtitle",
                                style={"textAlign": "center", "fontSize": "16px"},
                            ),
                            P(
                                "Team: Castillo, Johann Louise V. | Pascual, Iñigo Miguel A. | Rodriguez, Jason Lloyd T.",
                                id="team-info",
                                style={
                                    "textAlign": "center",
                                    "fontSize": "14px",
                                    "marginBottom": "30px",
                                },
                            ),
                            Button(
                                "☀",
                                id="theme-toggle",
                                style={
                                    "position": "absolute",
                                    "top": "20px",
                                    "right": "20px",
                                    "fontSize": "18px",
                                    "padding": "8px 12px",
                                    "border": "1px solid #ccc",
                                    "cursor": "pointer",
                                    "backgroundColor": "transparent",
                                    "borderRadius": "8px",
                                },
                            ),
                        ],
                        id="header",
                        style={
                            "position": "relative",
                            "padding": "20px",
                            "borderRadius": "10px",
                            "marginBottom": "30px",
                        },
                    ),
                    Div(
                        [
                            Div(
                                [
                                    Div(
                                        [
                                            Label(
                                                "Date Range",
                                                id="date-range-label",
                                                style={
                                                    "fontWeight": "600",
                                                    "marginBottom": "10px",
                                                    "display": "block",
                                                    "fontSize": "15px",
                                                },
                                            ),
                                            DatePickerRange(
                                                id="date-range",
                                                display_format="YYYY-MM-DD",
                                                style={"width": "100%"},
                                            ),
                                        ],
                                        style={
                                            "padding": "16px",
                                            "borderRadius": "8px",
                                            "border": "1px solid rgba(0,0,0,0.1)",
                                        },
                                        id="date-range-container",
                                    ),
                                ],
                                style={
                                    "flex": "1 1 300px",
                                    "minWidth": "280px",
                                },
                            ),
                            Div(
                                [
                                    Div(
                                        [
                                            Label(
                                                "Price Scale",
                                                id="scale-label",
                                                style={
                                                    "fontWeight": "600",
                                                    "marginBottom": "12px",
                                                    "display": "block",
                                                    "fontSize": "15px",
                                                },
                                            ),
                                            RadioItems(
                                                id="scale-type",
                                                options=[
                                                    {
                                                        "label": " Linear",
                                                        "value": "linear",
                                                    },
                                                    {
                                                        "label": " Logarithmic",
                                                        "value": "log",
                                                    },
                                                ],
                                                value="linear",
                                                inline=False,
                                                labelStyle={
                                                    "display": "block",
                                                    "marginBottom": "8px",
                                                    "cursor": "pointer",
                                                },
                                            ),
                                        ],
                                        style={
                                            "padding": "16px",
                                            "borderRadius": "8px",
                                            "border": "1px solid rgba(0,0,0,0.1)",
                                        },
                                        id="scale-container",
                                    ),
                                ],
                                style={
                                    "flex": "1 1 220px",
                                    "minWidth": "200px",
                                },
                            ),
                            Div(
                                [
                                    Div(
                                        [
                                            Label(
                                                "Volatility Window",
                                                id="volatility-label",
                                                style={
                                                    "fontWeight": "600",
                                                    "marginBottom": "12px",
                                                    "display": "block",
                                                    "fontSize": "15px",
                                                },
                                            ),
                                            RadioItems(
                                                id="volatility-window",
                                                options=[
                                                    {"label": " 30-Day", "value": "30"},
                                                    {"label": " 90-Day", "value": "90"},
                                                ],
                                                value="30",
                                                inline=False,
                                                labelStyle={
                                                    "display": "block",
                                                    "marginBottom": "8px",
                                                    "cursor": "pointer",
                                                },
                                            ),
                                        ],
                                        style={
                                            "padding": "16px",
                                            "borderRadius": "8px",
                                            "border": "1px solid rgba(0,0,0,0.1)",
                                        },
                                        id="volatility-container",
                                    ),
                                ],
                                style={
                                    "flex": "1 1 220px",
                                    "minWidth": "200px",
                                },
                            ),
                        ],
                        id="controls",
                        style={
                            "display": "flex",
                            "flexWrap": "wrap",
                            "gap": "20px",
                            "marginBottom": "30px",
                            "padding": "24px",
                            "borderRadius": "12px",
                        },
                    ),
                    Div(id="metrics-cards", style={"marginBottom": "30px"}),
                    Graph(id="price-volume-chart", style={"marginBottom": "30px"}),
                    Graph(id="volatility-chart", style={"marginBottom": "30px"}),
                    Graph(id="drawdown-chart", style={"marginBottom": "30px"}),
                    Div(
                        [
                            H3(
                                "Monthly Returns Calendar Heatmap",
                                id="heatmap-title",
                                style={"marginBottom": "15px"},
                            ),
                            P(
                                "Visualizes seasonality and frequency of gains/losses by month and year",
                                id="heatmap-desc",
                                style={"fontSize": "14px", "marginBottom": "10px"},
                            ),
                            Graph(id="monthly-returns-heatmap"),
                        ],
                        style={"marginBottom": "30px"},
                    ),
                    Div(
                        [
                            H3(
                                "Maximum Drawdown by Year",
                                id="yearly-dd-title",
                                style={"marginBottom": "15px"},
                            ),
                            P(
                                "Shows the worst peak-to-trough decline experienced in each year",
                                id="yearly-dd-desc",
                                style={"fontSize": "14px", "marginBottom": "10px"},
                            ),
                            Graph(id="yearly-drawdown-chart"),
                        ],
                        style={"marginBottom": "30px"},
                    ),
                    Div(
                        [
                            H3(
                                "Recent Price Action (Last 90 Days)",
                                id="candle-title",
                                style={"marginBottom": "15px"},
                            ),
                            Graph(id="candlestick-chart"),
                        ],
                        style={"marginBottom": "30px"},
                    ),
                    Div(
                        [
                            Div(
                                [
                                    P(
                                        "Data Source: Bitcoin Historical Data (Kaggle - mczielinski)",
                                        style={
                                            "margin": "0",
                                            "fontSize": "12px",
                                        },
                                    ),
                                ],
                                style={"flex": "1"},
                            ),
                            Div(
                                [
                                    P(
                                        "Note: Volatility is annualized using rolling standard deviation of returns. Drawdown shows peak-to-trough decline from previous high.",
                                        style={
                                            "margin": "0",
                                            "fontSize": "12px",
                                        },
                                    ),
                                ],
                                style={"flex": "1"},
                            ),
                        ],
                        id="footer",
                        style={
                            "display": "flex",
                            "flexWrap": "wrap",
                            "gap": "20px",
                            "marginTop": "40px",
                            "padding": "20px",
                            "borderRadius": "8px",
                        },
                    ),
                ],
                style={
                    "maxWidth": "1400px",
                    "margin": "0 auto",
                    "padding": "30px",
                    "minHeight": "100vh",
                },
            ),
            Store(id="theme-store", data={"dark": False}),
        ],
    )
