"""SpaceX launch records dashboard.  Run: python spacex_dash_app.py  then open http://127.0.0.1:8050"""
from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

df = pd.read_csv(Path(__file__).parent / "data" / "spacex_launch_dash.csv")
low, high = df["Payload Mass (kg)"].min(), df["Payload Mass (kg)"].max()
sites = sorted(df["Launch Site"].unique())

app = Dash(__name__)
app.layout = html.Div(style={"fontFamily": "Segoe UI, sans-serif", "maxWidth": "1200px", "margin": "auto"}, children=[
    html.H1("SpaceX Launch Records Dashboard", style={"textAlign": "center"}),
    dcc.Dropdown(id="site-dropdown", value="ALL", clearable=False,
                 options=[{"label": "All Sites", "value": "ALL"}] + [{"label": s, "value": s} for s in sites]),
    dcc.Graph(id="success-pie-chart"),
    html.P("Payload range (kg):"),
    dcc.RangeSlider(id="payload-slider", min=0, max=10000, step=1000, value=[low, high],
                    marks={i: str(i) for i in range(0, 10001, 2500)}),
    dcc.Graph(id="success-payload-scatter-chart"),
])


@app.callback(Output("success-pie-chart", "figure"), Input("site-dropdown", "value"))
def pie(site):
    if site == "ALL":
        return px.pie(df, values="class", names="Launch Site", title="Successful landings by launch site")
    counts = df[df["Launch Site"] == site]["class"].map({1: "Success", 0: "Failure"}).value_counts().reset_index()
    return px.pie(counts, values="count", names="class", color="class", title=f"Success vs failure: {site}",
                  color_discrete_map={"Success": "#1f7a8c", "Failure": "#d1495b"})


@app.callback(Output("success-payload-scatter-chart", "figure"),
              Input("site-dropdown", "value"), Input("payload-slider", "value"))
def scatter(site, payload):
    data = df[df["Payload Mass (kg)"].between(*payload)]
    if site != "ALL":
        data = data[data["Launch Site"] == site]
    return px.scatter(data, x="Payload Mass (kg)", y="class", color="Booster Version Category",
                      title=f"Payload vs outcome: {'all sites' if site == 'ALL' else site}")


if __name__ == "__main__":
    app.run(debug=False)
