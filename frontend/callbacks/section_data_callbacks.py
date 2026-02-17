from dash import html, Input, Output, callback
import requests



def section_data_callbacks(app, data):
    @app.callback(
        Output("total-sections", "children"),
        Output("current-md", "children"),
        Output("total-time", "children"),
        Output("drilling-time", "children"),
        Output("connection-time", "children"),
        Output("tripping-time", "children"),
        Output("other-time", "children"),
        Input("interval-component", "n_intervals")
    )
    def update_section_data(n):
        # Data fetching and processing
        total_sections = len(data)
        current_md = data[-1]["measured_depth"] if data else 0
        total_time = sum(item["activity_time"] for item in data)
        drilling_time = sum(item["drilling_time"] for item in data)
        connection_time = sum(item["connection_time"] for item in data)
        tripping_time = sum(item["tripping_time"] for item in data)
        other_time = total_time - (drilling_time + connection_time + tripping_time)

        return (
            f"{total_sections} Sections",
            f"{current_md} m",
            f"{total_time:.2f} hrs",
            f"{drilling_time:.2f} hrs",
            f"{connection_time:.2f} hrs",
            f"{tripping_time:.2f} hrs",
            f"{other_time:.2f} hrs"
        )