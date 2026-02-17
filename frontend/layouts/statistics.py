import dash_bootstrap_components as dbc
from dash import html, dcc
from frontend.config import *


def statistics_layout():

    return dbc.Container(
        [

            # Title
            dbc.Row(
                dbc.Col(
                    html.H3(
                        "Basic Statistics Overview",
                        style={
                            "color": colors['text'],
                            "fontWeight": "600",
                            "marginBottom": "20px"
                        }
                    ),
                    width=12
                )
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
                            id="well-radio-stats",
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
                        dcc.Checklist(
                            options=SECTION_OPTIONS,
                            value=[1],
                            inline=True,
                            id="section-checklist-stats",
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
                            html.H6("Select Parameter", style=label_title_style),
                            dcc.Dropdown(
                                options=PARAM_OPTIONS_STATS,
                                value="rop",
                                id="parameter-dropdown1-stats",
                                clearable=False,
                                style=dropdown_style
                            )
                        ],
                        md=6,
                        width=12
                    )
                ],
                className="mb-4",
                style=box_style
            ),

            # Button for triggering statistics update
            dbc.Row(
                dbc.Col(
                    dbc.Button(
                        "Load Data",
                        id="load-stats-btn",
                        color="primary",
                        style={
                            "backgroundColor": "#5B67D4",
                            "border": "none",
                            "width": "200px",
                            "fontWeight": "500"
                        }
                    ),
                    width="auto"
                ),
                className="mb-4"
            ),


            # Basic statistics cards
            dbc.Row(
                [

                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Mean", style={"color": colors['text']}),
                                html.H3(id="stat-mean", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=3
                    ),

                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Standard Deviation", style={"color": colors['text']}),
                                html.H3(id="stat-std", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=3
                    ),

                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Minimum", style={"color": colors['text']}),
                                html.H3(id="stat-min", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=3
                    ),

                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody([
                                html.H6("Maximum", style={"color": colors['text']}),
                                html.H3(id="stat-max", style={"color": "#FFFFFF"})
                            ]),
                            style={
                                "backgroundColor": "#1c1c1c",
                                "border": f"1px solid {colors['text']}",
                                "borderRadius": "10px"
                            }
                        ),
                        width=3
                    ),

                ],
                className="mb-4"
            ),

            # PLOT SECTION

            dbc.Row(
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody([
                            html.H5(
                                "Distribution Analysis",
                                style={"color": colors['text'], "marginBottom": "20px"}
                            ),
                            dcc.Graph(id="histogram-graph",config={"displayModeBar": False}),
                            dcc.Graph(id="boxplot-graph",config={"displayModeBar": False},),
                        ]),
                        style={
                            "backgroundColor": "#1c1c1c",
                            "border": f"1px solid {colors['text']}",
                            "borderRadius": "10px"
                        }
                    ),
                    width=12
                ),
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

