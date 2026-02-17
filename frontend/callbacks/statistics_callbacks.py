from frontend.config import *
from datetime import datetime
from dash import Input, Output, State
import plotly.express as px
from frontend.services.api import get_sections_rows
import pandas as pd
from io import StringIO

def statistics_callbacks(app):

    @app.callback(
    Output("statistics-data-store", "data"),
    Input("load-stats-btn", "n_clicks"),
    State("well-radio-stats", "value"),
    State("section-checklist-stats", "value"),
    State("parameter-dropdown1-stats", "value"),
    prevent_initial_call=True
    )
    def fetch_sections_data(n_clicks, selected_well, selected_sections, param):

        if not selected_well or not selected_sections:
            return None

        df = get_sections_rows(selected_well, selected_sections)

        if df is None or df.empty:
            return None

        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        df = df.sort_values("timestamp")

        df["Time"] = (
            (df["timestamp"] - df["timestamp"].iloc[0])
            .dt.total_seconds() / 60
        )

        df['section_id'] = df['section_id'].astype(str)
        df["selected_param"] = param

        return df.to_json(date_format="iso", orient="split")
    
    @app.callback(
        Output('stat-mean', "children"),
        Output('stat-std', "children"),
        Output('stat-min', "children"),
        Output('stat-max', "children"),
        Input("statistics-data-store", "data"),
    )
    def update_statistics(jsonified_data):
        
        if not jsonified_data:
            return "-", "-", "-", "-"

        df = pd.read_json(StringIO(jsonified_data), orient="split")

        if df.empty:
            return "-", "-", "-", "-"

        param = df['selected_param'].iloc[0]

        mean_val = df[param].mean()

        std_val = df[param].std()
        min_val = df[param].min()
        max_val = df[param].max()

        return f"{mean_val:.2f}", f"{std_val:.2f}", f"{min_val:.2f}", f"{max_val:.2f}"
    
    @app.callback(
        Output("histogram-graph", "figure"),
        Output("boxplot-graph", "figure"),
        Input("statistics-data-store", "data"),
    )
    def update_distribution_plots(jsonified_data):

        if not jsonified_data:
            return {}, {}

        df = pd.read_json(StringIO(jsonified_data), orient="split")
        
        param = df["selected_param"].iloc[0]

        # HISTOGRAM (Overlayed)

        hist_fig = px.histogram(
            df,
            x=param,
            color="section_id",
            barmode="overlay",
            opacity=0.5,
            nbins=50,
            template="plotly_dark"
        )

        hist_fig.update_layout(
            paper_bgcolor=colors["background"],
            plot_bgcolor=colors["background"],
            font_color=colors["text"],
            legend_title="Section"
        )

        # BOXPLOT 

        box_fig = px.box(
            df,
            x="section_id",
            y=param,
            color="section_id",
            template="plotly_dark"
        )

        box_fig.update_layout(
            paper_bgcolor=colors["background"],
            plot_bgcolor=colors["background"],
            font_color=colors["text"],
            showlegend=False
        )

        return hist_fig, box_fig