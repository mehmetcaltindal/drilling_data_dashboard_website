import dash_bootstrap_components as dbc
from dash import html
from frontend.config import *

def home_layout():
    
    return dbc.Container([
        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H5("KPIs", style={"color": colors["text"]}),
                                html.P(
                                    "Key performance indicators for the selected well and section.",
                                    style={"color": colors["text"]}
                                ),
                                dbc.Button(
                                    "Go to KPIs", href="/kpi",
                                    color="primary", outline=True
                                ),
                            ]
                        ),
                        className="h-100 shadow d-flex flex-column",
                        style=card_style
                    ),
                    md=4,
                ),
                
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H5("Charts", style={"color": colors["text"]}),
                                html.P(
                                    "Interactive time-series for drilling parameters.",
                                    style={"color": colors["text"]}
                                ),
                                dbc.Button(
                                    "Go to Charts", href="/charts",
                                    color="primary", outline=True
                                ),
                            ]
                        ),
                        className="h-100 shadow d-flex flex-column",
                        style=card_style
                    ),
                    md=4,
                ),

                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H5("Statistics", style={"color": colors["text"]}),
                                html.P(
                                    "Avg / Max comparison and distributions across sections.",
                                    style={"color": colors["text"]}
                                ),
                                dbc.Button(
                                    "Go to Statistics", href="/statistics",
                                    color="primary", outline=True
                                ),
                            ]
                        ),
                        className="h-100 shadow d-flex flex-column",
                        style=card_style
                    ),
                    md=4,
                )
            ],
            className="g-4 align-items-stretch"
        ),
    ])
