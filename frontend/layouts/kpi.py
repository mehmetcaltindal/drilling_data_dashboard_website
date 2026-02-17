import dash_bootstrap_components as dbc
from dash import html, dcc
from frontend.config import *


def kpi_page():

    return dbc.Container(
    [       
        dcc.Store(id="wells-info"), 
        dcc.Store(id="sections-info"),

        dcc.Interval(
        id="api-refresh",
        interval=1*1000,   # 1 second
        n_intervals=0,
        max_intervals=1    # only fire once
        ),


        dbc.Row(
                dbc.Col(
                    html.H3(
                        "Key Performance Indicators",
                        style={
                            "color": colors['text'],
                            "fontWeight": "600",
                            "marginBottom": "20px"
                        }
                    ),
                    width=12
                ),
                className="mb-4"
            ),

        dbc.Row(
            [

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Wells Count", style={"color": colors['text']}),
                                html.H3(id="wells-count", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Total Drilled Sections", style={"color": colors['text']}),
                                html.H3(id="total-sections", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Current Measured Depth", style={"color": colors['text']}),
                                html.H3(id="current-md", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

            ],
                className="mb-4"
            ),

        dbc.Row(
            [

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Current True Vertical Depth", style={"color": colors['text']}),
                                html.H3(id="current-tvd", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Total Activity Time", style={"color": colors['text']}),
                                html.H3(id="total-time", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Drilling Time", style={"color": colors['text']}),
                                html.H3(id="drilling-time", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

            ],
                className="mb-4"
            ),
        
        dbc.Row(
            [

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Connection Time", style={"color": colors['text']}),
                                html.H3(id="connection-time", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Tripping Time", style={"color": colors['text']}),
                                html.H3(id="tripping-time", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

                dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Other Time", style={"color": colors['text']}),
                                html.H3(id="other-time", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=4
                    ),

            ],
                className="mb-4"
            ),   
             
        ],

        fluid=True,
        style={
            "backgroundColor": colors['background'],
            "minHeight": "100vh",
            "padding": "30px"
        }
    )
