import dash_bootstrap_components as dbc
from dash import dcc, html
from frontend.config import *

def charts_layout():

    
    return dbc.Container(
        [
            dbc.Row(
                dbc.Col(
                    html.H3(
                        "Data Visualization",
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
            # Well selection
            dbc.Row(
                [
                    dbc.Col(html.H5("Select Well", style=label_title_style), width=12),
                    dbc.Col(
                        dcc.RadioItems(
                            options=WELL_OPTIONS,
                            value=1,
                            inline=True,
                            id="well-radio",
                            inputStyle={"margin-right": "6px"},
                            labelStyle=radio_label_style
                        ),
                        width=12
                    )
                ],
                className="mb-4",
                style=box_style
            ),

            # Section selection
            dbc.Row(
                [
                    dbc.Col(html.H5("Select Section", style=label_title_style), width=12),
                    dbc.Col(
                        dcc.RadioItems(
                            options=SECTION_OPTIONS,
                            value=1,
                            inline=True,
                            id="section-checklist",
                            inputStyle={"margin-right": "6px"},
                            labelStyle=radio_label_style
                        ),
                        width=12
                    )
                ],
                className="mb-4",
                style=box_style
            ),

            # Parameter selection
            dbc.Row(
                [
                    dbc.Col(
                        [
                            html.H6("X-axis Parameter", style=label_title_style),
                            dcc.Dropdown(
                                options=PARAM_OPTIONS,
                                value="hdep",
                                id="parameter-dropdown1",
                                clearable=False,
                                style=dropdown_style
                            )
                        ],
                        md=6
                    ),
                    dbc.Col(
                        [
                            html.H6("Y-axis Parameter", style=label_title_style),
                            dcc.Dropdown(
                                options=PARAM_OPTIONS,
                                value="rop",
                                id="parameter-dropdown2",
                                clearable=False,
                                style=dropdown_style
                            )
                        ],
                        md=6
                    ),
                ],
                className="mb-4",
                style=box_style
            ),

            # Graphs
            dbc.Row(
                [
                    dbc.Col(
                        dcc.Graph(
                            id="scatter-graph",
                            config={"displayModeBar": False},
                            style={
                                "height": "650px",
                                "backgroundColor": colors['background']
                            },
                        ),
                        md=6
                    ),
                    dbc.Col(
                        [
                            dcc.Graph(
                                id="x-time-graph",
                                config={"displayModeBar": False},
                                style={
                                    "height": "310px",
                                    "backgroundColor": colors['background']
                                }
                            ),
                            dcc.Graph(
                                id="y-time-graph",
                                config={"displayModeBar": False},
                                style={
                                    "height": "310px",
                                    "backgroundColor": colors['background']
                                }
                            ),
                        ],
                        md=6
                    ),
                ],
                className="mb-4"
            ),

            # Time slider
            dbc.Row(
                [
                    dbc.Col(
                        html.H5("Time Range (min)", style=label_title_style),
                        width=12
                    ),
                    dbc.Col(
                        dcc.RangeSlider(
                            min=0,
                            max=5000,
                            step=15,
                            value=[0, 5000],
                            id='crossfilter-year--slider',
                            tooltip={"placement": "bottom", "always_visible": True},
                            allowCross=False,
                        ),
                        width=12,
                    )
                ],
                className="mb-4",
                style=box_style
            ),
        ],
        fluid=True,
        style={
            "backgroundColor": colors['background'],
            "color": colors['text'],
            "minHeight": "100vh",
            "padding": "30px",
            "fontFamily": "Segoe UI, sans-serif"
        }
    )
