import pandas as pd
import numpy as np
import dash
from dash import dash_table, html

df= pd.read_csv('csv/customers-1000.csv')
df["Subscription Date"] = pd.to_datetime(df["Subscription Date"]).dt.date
deadline = pd.to_datetime("2022-01-01").date()
df["Old customer flag"] = np.where(df["Subscription Date"] < deadline, "OLD", "NEW")

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Costumer Suscription Data"),
    dash_table.DataTable(
        id="customers-table",
        columns=[{"name": i, "id": i} for i in df.columns],
        data=df.to_dict("records"),

        sort_action="native",
        filter_action="native",
        style_table={"overflowX": "auto"},
        style_cell={"textAlign": "left"},
        style_header={"backgroundColor": "#d1fcd6", "fontWeight": "bold"},
        page_size=10,
    )

])

if __name__ == '__main__':
    app.run(debug=True)