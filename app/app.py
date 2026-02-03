# app.py
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output
import dash_bootstrap_components as dbc

# Load the data
df = pd.read_csv("D:\Projects\students-performance-analysis\data\StudentsPerformance.csv")

# Initialize the app with Bootstrap theme
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Sidebar with filters
sidebar = dbc.Col(
    [
        html.H2("Filters", className="display-6"),
        html.Hr(),
        html.Label("Select Gender"),
        dcc.Dropdown(
            id="gender-filter",
            options=[{"label": g, "value": g} for g in df["gender"].unique()],
            value=df["gender"].unique().tolist(),
            multi=True,
            placeholder="Select gender"
        ),
        html.Br(),
        html.Label("Select Test Preparation"),
        dcc.Dropdown(
            id="prep-filter",
            options=[{"label": p, "value": p} for p in df["test preparation course"].unique()],
            value=df["test preparation course"].unique().tolist(),
            multi=True,
            placeholder="Select preparation"
        ),
        html.Br(),
        html.Label("Select Race/Ethnicity"),
        dcc.Dropdown(
            id="race-filter",
            options=[{"label": r, "value": r} for r in df["race/ethnicity"].unique()],
            value=df["race/ethnicity"].unique().tolist(),
            multi=True,
            placeholder="Select race/ethnicity"
        ),
    ],
    width=3,
    style={"padding": "20px", "background-color": "#f8f9fa", "height": "100vh"}
)

# Main content
content = dbc.Col(
    [
        html.H1("Students Performance Dashboard", className="text-center"),
        dcc.Graph(id="math-boxplot"),
        dcc.Graph(id="scores-scatter")
    ],
    width=9
)

# App layout
app.layout = dbc.Container(
    [
        dbc.Row([sidebar, content])
    ],
    fluid=True
)

# Callbacks for interactivity
@app.callback(
    Output("math-boxplot", "figure"),
    Output("scores-scatter", "figure"),
    Input("gender-filter", "value"),
    Input("prep-filter", "value"),
    Input("race-filter", "value")
)
def update_plots(selected_genders, selected_prep, selected_races):
    # Filter dataframe
    filtered_df = df[
        df["gender"].isin(selected_genders) &
        df["test preparation course"].isin(selected_prep) &
        df["race/ethnicity"].isin(selected_races)
    ]
    
    # Boxplot of math scores by gender
    box_fig = px.box(
        filtered_df, x="gender", y="math score", color="gender",
        title="Math Score Distribution by Gender", points="all"
    )
    
    # Scatter plot: Math vs Reading vs Writing
    scatter_fig = px.scatter(
        filtered_df, x="math score", y="reading score", 
        size="writing score", color="test preparation course",
        hover_data=["gender", "race/ethnicity", "writing score"],
        title="Math vs Reading Scores (bubble=size of Writing)"
    )
    
    return box_fig, scatter_fig

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
