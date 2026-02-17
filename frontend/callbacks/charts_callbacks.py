from dash import Input, Output
import plotly.express as px
from frontend.services.api import get_sections_rows
import pandas as pd
from io import StringIO



def charts_callbacks(app):

    @app.callback(
        
        Output("charts-data-store", "data"),
        Input("well-radio", "value"),
        Input("section-checklist", "value"),
        Input("parameter-dropdown1", "value"),
        Input("parameter-dropdown2", "value"),

    )
    def fetch_sections_data(selected_well, selected_sections, x_param, y_param):
        # Check for selections
        if not selected_well or not selected_sections:
            return None

        # Fetch data for all selected sections in one API call
        df = get_sections_rows(selected_well, [selected_sections])  # API should handle list of section_ids
        if df is None or df.empty:
            return None
        
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        df = df.sort_values("timestamp")

        df["Time"] = (
                    (df["timestamp"] - df["timestamp"].iloc[0])
                    .dt.total_seconds() / 60
                )
        

        df['section_id'] = df['section_id'].astype(str)

        df['x_param'] = x_param
        df['y_param'] = y_param
       

        return  df.to_json(date_format="iso", orient="split")
    
    @app.callback(
        Output('crossfilter-year--slider', 'min'),
        Output('crossfilter-year--slider', 'max'),
        Output('crossfilter-year--slider', 'value'),
        Output('crossfilter-year--slider', 'marks'),
        Input("charts-data-store", "data"),

    )
    def update_slider(jsonified_data):

        if not jsonified_data:
            return 0, 1, [0, 1], {}

        df = pd.read_json(StringIO(jsonified_data), orient="split")

        min_time = int(df["Time"].min())
        max_time = int(df["Time"].max())

        marks = {i: f"{i} min" for i in range(0, max_time + 1, max(1, max_time // 10))}

        return min_time, max_time, [min_time, max_time], marks

    @app.callback(
        Output("scatter-graph", "figure"),
        Output("x-time-graph", "figure"),
        Output("y-time-graph", "figure"),
        Input('crossfilter-year--slider', "value"),
        Input("charts-data-store", "data"),
    )
    def update_graphs(value, jsonified_data):

        if not jsonified_data:
            return px.scatter(), px.line(), px.line()

        df = pd.read_json(StringIO(jsonified_data), orient="split")

        min_time, max_time = value

        df = df[(df["Time"] >= min_time) & (df["Time"] <= max_time)]
        df['section_id'] = df['section_id'].astype(str)

        x_param = df['x_param'].iloc[0]
        y_param = df['y_param'].iloc[0]

        scatter_fig = px.scatter(
            df,
            x=x_param,
            y=y_param,
            color="section_id",
            template="plotly_dark",
            height=600
        )

        x_time_fig = px.line(
            df,
            x=df["Time"],
            y=x_param,
            color="section_id",
            template="plotly_dark",
            height=300
        )

        y_time_fig = px.line(
            df,
            x=df["Time"],
            y=y_param,
            color="section_id",
            template="plotly_dark",
            height=300
        )

        return scatter_fig, x_time_fig, y_time_fig






