
from dash import Dash, Input, Output, callback, html, dcc
import dash_bootstrap_components as dbc
from frontend.config import *
from frontend.components.sidebar import create_sidebar, SIDEBAR_WIDTH
from datetime import datetime
from frontend.layouts.home import home_layout
from frontend.layouts.kpi import kpi_page
from frontend.layouts.statistics import statistics_layout
from frontend.layouts.charts import charts_layout
from frontend.callbacks.kpi_callbacks import kpi_callbacks
from frontend.callbacks.charts_callbacks import charts_callbacks
from frontend.callbacks.statistics_callbacks import statistics_callbacks

app = Dash(__name__, external_stylesheets=[dbc.themes.DARKLY, dbc.icons.FONT_AWESOME],suppress_callback_exceptions=True)



colors = {
    'background': '#111111',
    'text': "#C2C0C2"
}

sidebar = create_sidebar()

app.layout = dbc.Container(
    [   
        dcc.Location(id="url", refresh=False),
        # Hidden store for data
        dcc.Store(id="charts-data-store"),
        dcc.Store(id="statistics-data-store"),
        
        sidebar,
        dbc.Container(id="main-content"),
    ],
        fluid=True,
        style={'backgroundColor': colors['background'], 
            'color': colors['text'], 
             "minHeight": "120vh",
            "padding": "20px",  "transition": "all 0.3s"},

)


kpi_callbacks(app)
charts_callbacks(app)
statistics_callbacks(app)



@callback(
    Output("main-content", "children"),
    Input("url", "pathname"),
)
def route_page(pathname):
    if pathname == "/kpi":
        return kpi_page()
    elif pathname == "/statistics":
        return statistics_layout()
    elif pathname == "/charts":
        return charts_layout()
    return home_layout()


if __name__ == "__main__":
    app.run(debug=True)
