import dash
from dash import html, dcc
from dash.dependencies import Input, Output, State
import pandas as pd
import random
import flask


monsters_df = pd.read_csv('csv/letter_monsters.csv')
monster_names = monsters_df['name'].tolist()
dropdown_options = [{'label': name, 'value': name} for name in monster_names]

app = dash.Dash(__name__)
server = app.server

# images from local folder
@server.route('/images/<path:image_name>')
def serve_image(image_name):
    return flask.send_from_directory('images', image_name)

#  Main page
app.layout = html.Div([
    html.H1("🧌🀄Monster Battle Simulator🀄🐲", style={'textAlign': 'center'}),

    html.Div([
        html.H3("Monster 1", style={'textAlign': 'center'}),
        html.Hr(),
        dcc.Dropdown(id='dropdown-1', options=dropdown_options, placeholder="Choose a monster"),
        html.Hr(),
        html.Button("Pick Random", id='button-1', n_clicks=0),
        html.Hr(),
        html.Img(id='image-1', style={'height': '150px', 'display': 'block', 'margin': '0 auto'}),
        html.Hr(),
        html.Div(id='stats-1'),
        html.Hr()
    ], style={'width': '45%', 'display': 'inline-block', 'float': 'left'}),

    html.Div([
        html.H3("Monster 2", style={'textAlign': 'center'}),
        html.Hr(),
        dcc.Dropdown(id='dropdown-2', options=dropdown_options, placeholder="Choose a monster"),
        html.Hr(),
        html.Button("Pick Random", id='button-2', n_clicks=0),
        html.Hr(),
        html.Img(id='image-2', style={'height': '150px', 'display': 'block', 'margin': '0 auto'}),
        html.Hr(),
        html.Div(id='stats-2'),
        html.Hr()
    ], style={'width': '45%', 'display': 'inline-block', 'float': 'right'}),

    html.Hr(),
    html.Button("Start Battle", id='battle-button', n_clicks=0, style={'marginTop': '400px', 'display': 'block', 'marginLeft': 'auto', 'marginRight': 'auto'}),
    html.H2(id='battle-result', style={'textAlign': 'center', 'marginTop': '20px'})
])

# Get monster stats
def get_stats(monster_name):
    row = monsters_df[monsters_df['name'] == monster_name].iloc[0]
    return {
        'hp': row['hp'],
        'attack': row['attack'],
        'defense': row['defense'],
        'speed': row['speed'],
        'image': f'/images/{monster_name.lower()}.png'
    }

# Callback to pick random monster for dropdown 1
@app.callback(
    Output('dropdown-1', 'value'),
    Input('button-1', 'n_clicks'),
    State('dropdown-2', 'value')
)
def choose_random_1(n_clicks, selected_2):
    available = monster_names.copy()
    if selected_2 in available:
        available.remove(selected_2)
    return random.choice(available)

# Callback to pick random monster for dropdown 2
@app.callback(
    Output('dropdown-2', 'value'),
    Input('button-2', 'n_clicks'),
    State('dropdown-1', 'value')
)
def choose_random_2(n_clicks, selected_1):
    available = monster_names.copy()
    if selected_1 in available:
        available.remove(selected_1)
    return random.choice(available)

# Callback to show image and stats for monster 1
@app.callback(
    Output('image-1', 'src'),
    Output('stats-1', 'children'),
    Input('dropdown-1', 'value')
)
def show_monster_1(name):
    if not name:
        return "", ""
    stats = get_stats(name)
    text = f"HP: {stats['hp']} | ATK: {stats['attack']} | DEF: {stats['defense']} | SPD: {stats['speed']}"
    return stats['image'], text

# Callback to show image and stats for monster 2
@app.callback(
    Output('image-2', 'src'),
    Output('stats-2', 'children'),
    Input('dropdown-2', 'value')
)
def show_monster_2(name):
    if not name:
        return "", ""
    stats = get_stats(name)
    text = f"HP: {stats['hp']} | ATK: {stats['attack']} | DEF: {stats['defense']} | SPD: {stats['speed']}"
    return stats['image'], text

# Callback to simulate battle
@app.callback(
    Output('battle-result', 'children'),
    Input('battle-button', 'n_clicks'),
    State('dropdown-1', 'value'),
    State('dropdown-2', 'value')
)

def run_battle(n_clicks, name1, name2):
    if not name1 or not name2:
        return "🧌Choose both monsters to start the battle🐲"
    if name1 == name2:
        return "Monsters must be different."

    m1 = get_stats(name1)
    m2 = get_stats(name2)

    hp1, hp2 = m1['hp'], m2['hp']
    turn = 1

    while hp1 > 0 and hp2 > 0:
        if m1['speed'] >= m2['speed']:
            hp2 -= max(m1['attack'] - m2['defense'], 1)
            if hp2 <= 0:
                break
            hp1 -= max(m2['attack'] - m1['defense'], 1)
        else:
            hp1 -= max(m2['attack'] - m1['defense'], 1)
            if hp1 <= 0:
                break
            hp2 -= max(m1['attack'] - m2['defense'], 1)
        turn += 1

    winner = name1 if hp1 > 0 else name2
    return f"🏆 {winner} wins the battle in {turn} turns!🏆"

if __name__ == '__main__':
    app.run(debug=True)