#API ENDPOINTS
WELLS_ENDPOINT = "http://localhost:8000/wells"
SECTIONS_ENDPOINT = "http://localhost:8000/wells/{well_id}/sections"
SECTION_DATA= "http://localhost:8000/wells/{well_id}/sections/data"

TIMEOUT = 30

colors = {
    'background': '#111111',
    'text': "#C2C0C2"
}

WELL_OPTIONS = [{"label": f"Well {i+1}", "value": i+1} for i in range(1)]
SECTION_OPTIONS = [{"label": f"Section {i+1}", "value": i+1} for i in range(14)]




PARAM_OPTIONS = [
    {"label": "Measured Depth (m)", "value": "hdep"},
    {"label": "True Vertical Depth (m)", "value": "hdtv"},
    {"label": "ROP (m/h)", "value": "rop"},
    {"label": "WOB (mTon)", "value": "wob"},
    {"label": "Torque (kNm)", "value": "torque"},
    {"label": "RPM", "value": "rpm"},
    {"label": "SPP (bar)", "value": "sppavg"},
    {"label": "Flow In (L/s)", "value": "qin"},
    {"label": "Hook Load (mTon)", "value": "hl"},
]

PARAM_OPTIONS_STATS = [

    {"label": "ROP (m/h)", "value": "rop"},
    {"label": "Torque (kNm)", "value": "torque"},
    {"label": "RPM", "value": "rpm"},
    {"label": "SPP (bar)", "value": "sppavg"},
    {"label": "Flow In (L/s)", "value": "qin"},
    {"label": "Hook Load (mTon)", "value": "hl"},
]

# Unified label style
label_title_style = {
    "color": colors['text'],
    "fontSize": "18px",
    "fontWeight": "600",
    "marginBottom": "10px"
}

radio_label_style = {
    "color": colors['text'],
    "marginRight": "15px",
    "fontSize": "15px",
    "fontWeight": "400"
}

dropdown_style = {
    "backgroundColor": "#1f1f1f",
    "color": colors['text'],

    "minHeight": "40px",
    "fontSize": "15px"
}

box_style = {
    "border": f"1px solid {colors['text']}",
    "padding": "18px",
    "borderRadius": "10px",
    "backgroundColor": "#1c1c1c"
}


card_style = {
        "backgroundColor": colors["background"],
        "color": colors["text"],
        "border": f"1px solid {colors['text']}",
    }

