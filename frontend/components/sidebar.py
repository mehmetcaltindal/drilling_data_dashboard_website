from turtle import st
import dash_bootstrap_components as dbc
from dash import Input, Output, State, html, callback, ctx

SIDEBAR_WIDTH = "250px"
SIDEBAR_COLLAPSED_WIDTH = "60px"


def create_sidebar():
    return html.Div(
        [
            # Toggle button 
            html.Div(
                dbc.Button(
                    html.I(className="fa-solid fa-bars"),
                    id="sidebar-toggle",
                    n_clicks=0,
                    color="link",
                    style={"fontSize": "1.4rem", "color": "#9ca3af"},
                ),
                style={"textAlign": "right", "marginBottom": "10px", "color": "#9ca3af"},
            ),

            # Nav links
            dbc.Collapse(
                [
                    html.H4("Menu", style={"marginBottom": "20px"}),
                    html.Hr(),
                    dbc.Nav(
                        [
                            dbc.NavLink(
                                [html.I(className="fa-solid fa-house me-2"), "Home"],
                                href="/",
                                
                            ),
                            dbc.NavLink(
                                [html.I(className="fa-solid fa-gauge me-2"), "KPIs"],
                                href="/kpi",
                                
                            ),
                            
                            dbc.NavLink(
                                [html.I(className="fa-solid fa-chart-line me-2"), "Charts"],
                                href="/charts",
                                
                            ),

                            dbc.NavLink(
                                [html.I(className="fa-solid fa-chart-column me-2"), "Statistics"],
                                href="/statistics",    
                            )
                        ],
                        vertical=True,
                        pills=True,
                    ),
                ],
                id="sidebar-collapse",
                is_open=True,
            ),

            # Icons when collapsed
            html.Div(
                dbc.Nav(
                    [
                        dbc.NavLink(html.I(className="fa-solid fa-house"), href="/"),
                        dbc.NavLink(html.I(className="fa-solid fa-gauge"), href="/kpi"),
                        dbc.NavLink(html.I(className="fa-solid fa-chart-column"), href="/statistics"),
                        dbc.NavLink(html.I(className="fa-solid fa-chart-line"), href="/charts"),
                    ],
                    vertical=True,
                    pills=True,
                    style={"textAlign": "center"},
                ),
                id="sidebar-mini-nav",
                style={"display": "none", "color": "#C2C0C2"},
            ),
        ],
        id="sidebar",
        style={
            "position": "fixed",
            "top": 0,
            "left": 0,
            "bottom": 0,
            "width": SIDEBAR_WIDTH,
            "padding": "20px",
            "backgroundColor": "#111827",
            "transition": "width 0.3s ease",
            "overflowX": "hidden",
            "zIndex": 1000,
        },
    )


#  Callback: toggle sidebar open/closed 
@callback(
    Output("sidebar", "style"),
    Output("sidebar-collapse", "is_open"),
    Output("sidebar-mini-nav", "style"),
    Output("main-content", "style"),          # push content area over
    Input("sidebar-toggle", "n_clicks"),
    State("sidebar-collapse", "is_open"),
    prevent_initial_call=True,
)
def toggle_sidebar(n_clicks, is_open):
    new_open = not is_open

    if new_open:
        sidebar_style = {
            "position": "fixed", "top": 0, "left": 0, "bottom": 0,
            "width": SIDEBAR_WIDTH, "padding": "20px",
            "backgroundColor": "#111827",
            "transition": "width 0.3s ease",
            "overflowX": "hidden", "zIndex": 1000,
        }
        mini_style = {"display": "none"}
        content_style = {"marginLeft": SIDEBAR_WIDTH, "padding": "20px", "transition": "margin-left 0.3s ease"}
    else:
        sidebar_style = {
            "position": "fixed", "top": 0, "left": 0, "bottom": 0,
            "width": SIDEBAR_COLLAPSED_WIDTH, "padding": "10px 5px",
            "backgroundColor": "#111827",
            "transition": "width 0.3s ease",
            "overflowX": "hidden", "zIndex": 1000,
        }
        mini_style = {"display": "block", "marginTop": "10px"}
        content_style = {"marginLeft": SIDEBAR_COLLAPSED_WIDTH, "padding": "20px", "transition": "margin-left 0.3s ease"}

    return sidebar_style, new_open, mini_style, content_style