import requests
from dash import html, Input, Output, callback
import requests
import frontend
from frontend.config import *
from datetime import datetime
from frontend.services.api import well_data, section_data, get_sections_rows


def kpi_callbacks(app):

    @app.callback(
    Output("output", "children"),
    Input("button1", "n_clicks"),
    prevent_initial_call=True  
    )
    def call_api(n_clicks):

        wells = well_data(WELLS_ENDPOINT)
        # print(wells)
        return html.Ul([
            html.Li(f"Well Name: {well['name']}") 
            for well in wells
        ])

    @app.callback(
        Output("wells-info", "data"),
        Output("wells-count", "children"),
        Input("api-refresh", "n_intervals")
    )
    def load_on_start(n_intervals):
        wells = well_data(WELLS_ENDPOINT)
        # print(wells)
        return wells, str(len(wells))

    @app.callback(
        Output("sections-info", "data"),
        Output("total-sections", "children"),
        Input("wells-info", "data"),
        # Input("some-selection", "value")  
    )
    def get_sections(wells_data):
        if not wells_data or len(wells_data) == 0:
            return  "0"

        # find the well id from stored data
        well_id = wells_data[0]["id"]  # take the first well's ID
        if not well_id:
            return "Well not found"

        # call the sections API
        sections = section_data(well_id, SECTIONS_ENDPOINT)
        # print(sections)
        return sections, str(len(sections))

    @app.callback(
        Output("total-time", "children"),
        Output("drilling-time", "children"),
        Output("connection-time", "children"),
        Output("tripping-time", "children"),
        Output("other-time", "children"),
        Output("current-md", "children"),
        Output("current-tvd", "children"),
        Input("sections-info", "data")
    )
    def total_drill_time(sections_data):
        if not sections_data:
            return "0", "0%", "0%", "0%", "0%", "0", "0"

        total_seconds = 0
        drilling_time = 0
        connection_time = 0
        tripping_time = 0
        other_time = 0
        total_activity_time = 0
        md = 0
        tvd = 0


        for section in sections_data:
            start_str = section.get("start_time")
            end_str = section.get("end_time")

            if not start_str or not end_str:
                continue  # skip if missing

            # Convert ISO strings to datetime
            start = datetime.fromisoformat(start_str)
            end = datetime.fromisoformat(end_str)

            # Compute section duration in seconds
            delta = (end - start).total_seconds()
            total_seconds += delta
            drilling_time += section.get("total_drilling_time", 0)
            connection_time += section.get("total_connection_time", 0)
            tripping_time += section.get("total_tripping_time", 0)
            other_time += section.get("total_other_non_drilling_time", 0)
            total_activity_time += section.get("total_drilling_time", 0) \
                        + section.get("total_connection_time", 0) \
                        + section.get("total_tripping_time", 0) \
                        + section.get("total_other_non_drilling_time", 0)
            md = max(float(section.get("max_md", 0) ), md)
            tvd = max(float(section.get('max_tvd', 0) ), tvd)
        
        days = total_seconds // (24 * 3600)
        hours = (total_seconds % (24 * 3600)) // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = int(total_seconds % 60)
        drilling_ratio = (drilling_time / total_activity_time) * 100 if total_activity_time > 0 else 0
        connection_ratio = (connection_time / total_activity_time) * 100 if total_activity_time > 0 else 0
        tripping_ratio = (tripping_time / total_activity_time) * 100 if total_activity_time > 0 else 0
        other_ratio = (other_time / total_activity_time) * 100 if total_activity_time > 0 else 0

        return f"{int(days)}d {int(hours)}h {int(minutes)}m {seconds}s", \
            f"{drilling_ratio:.2f}%", \
            f"{connection_ratio:.2f}%", \
            f"{tripping_ratio:.2f}%", \
            f"{other_ratio:.2f}%", \
            f"{md:.2f} m", \
            f"{tvd:.2f} m"
