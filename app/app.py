import streamlit as st
import pandas as pd
from mplsoccer import Pitch
from statsbombpy import sb

competitions = sb.competitions()

st.title("⚽ Football Data Explore")

competition = st.selectbox("Selecciona una competición:",
                           competitions["competition_name"].unique())

national_team_competitions = {
    "FIFA World Cup",
    "FIFA U20 World Cup",
    "Women's World Cup",
    "UEFA Euro",
    "UEFA Women's Euro",
    "Copa America",
    "CONCACAF Gold Cup",
    "African Cup of Nations",
    "AFC Asian Cup",
    "UEFA Nations League"
}

es_seleccion = competition.strip() in national_team_competitions

preposicion_equipo = "de" if es_seleccion else "del"

competition_seasons = competitions[competitions["competition_name"] == competition]
season = st.selectbox("Selecciona una temporada:", competition_seasons["season_name"].unique())

selected_season = competition_seasons[competition_seasons["season_name"] == season]

competition_id = selected_season["competition_id"].iloc[0]

season_id = selected_season["season_id"].iloc[0]

matches = sb.matches(competition_id = competition_id, season_id = season_id)

matches["match_label"] = (
    matches["home_team"]
    + " "
    + matches["home_score"].astype(str)
    + "-"
    + matches["away_score"].astype(str)
    + " "
    + matches["away_team"]
)

match = st.selectbox("Selecciona un partido:", matches["match_label"])
selected_match = matches[matches["match_label"] == match]
match_id = selected_match["match_id"].iloc[0]

lineups = sb.lineups(match_id=match_id)
lineup_players = pd.concat(
    [lineups[team] for team in lineups.keys()],
    ignore_index=True
)
lineup_players["display_name"] = lineup_players["player_nickname"].fillna(
    lineup_players["player_name"]
)

events = sb.events(match_id=match_id)
passes = events[events["type"] == "Pass"]

home_team = selected_match["home_team"].iloc[0]
away_team = selected_match["away_team"].iloc[0]

team_options = [home_team, away_team]
selected_team = st.selectbox("Selecciona un equipo:", team_options)
team_passes = passes[passes["team"] == selected_team].copy()

st.header("Parte 1 - Mapa de pases de un jugador")

players = team_passes["player"].dropna().unique()
player = st.selectbox(
    "Selecciona un jugador:",
    players,
    format_func=lambda name: lineup_players.loc[
        lineup_players["player_name"] == name,
        "display_name"].iloc[0])
player_display = lineup_players.loc[lineup_players["player_name"] == player, "display_name"].iloc[0]

player_passes = team_passes[team_passes["player"] == player].copy()
player_passes["x"] = player_passes["location"].apply(lambda loc: loc[0])
player_passes["y"] = player_passes["location"].apply(lambda loc: loc[1])
player_passes["end_x"] = player_passes["pass_end_location"].apply(lambda loc: loc[0])
player_passes["end_y"] = player_passes["pass_end_location"].apply(lambda loc: loc[1])

completed_passes = player_passes[player_passes["pass_outcome"].isna()]
failed_passes = player_passes[player_passes["pass_outcome"].notna()]

total_passes = len(player_passes)
completed_count = len(completed_passes)
accuracy = completed_count / total_passes * 100

col1, col2, col3 = st.columns(3)
col1.metric("Pases", total_passes)
col2.metric("Completados", completed_count)
col3.metric("Precisión", f"{accuracy:.1f}%")

pitch = Pitch(pitch_type = "statsbomb",
              pitch_color = "white",
              line_color = "black")
fig, ax = pitch.draw(figsize=(12, 8))

ax.set_title(
    f"Mapa de pases de {player_display}\n{match}",
    fontsize=16,
    fontweight="bold",
    pad=20
)

pitch.arrows(
    completed_passes["x"],
    completed_passes["y"],
    completed_passes["end_x"],
    completed_passes["end_y"],
    color="green",
    alpha=0.6,
    width=1.5,
    label="Pase completado",
    ax=ax
)

pitch.arrows(
    failed_passes["x"],
    failed_passes["y"],
    failed_passes["end_x"],
    failed_passes["end_y"],
    color="red",
    alpha=0.9,
    width=2,
    label="Pase no completado",
    ax=ax
)

ax.legend(loc="upper left", fontsize=10)

st.pyplot(fig)

st.header("Parte 2 — Red de pases de un equipo")

completed_team_passes = team_passes[
    team_passes["pass_outcome"].isna()
    & team_passes["player"].notna()
    & team_passes["pass_recipient"].notna()
].copy()

pass_connections = (
        completed_team_passes
        .groupby(["player", "pass_recipient"])
        .size()
        .reset_index(name="pass_count")
        .sort_values("pass_count", ascending=False)
)

completed_team_passes = completed_team_passes[
    completed_team_passes["location"].notna()
].copy()

completed_team_passes["x"] = completed_team_passes["location"].apply(
    lambda location: location[0]
)

completed_team_passes["y"] = completed_team_passes["location"].apply(
    lambda location: location[1]
)

average_positions = (
    completed_team_passes
    .groupby("player")
    .agg(
        x=("x", "mean"),
        y=("y", "mean"),
        completed_passes=("player", "size")
    )
    .reset_index()
)

network_players = pd.unique(
    pd.concat(
        [pass_connections["player"],
         pass_connections["pass_recipient"]
        ],
        ignore_index=True
    )
)

average_positions = average_positions[
    average_positions["player"].isin(network_players)
].copy()
average_positions = average_positions.sort_values("completed_passes", ascending=False)

player_names = (
    lineup_players[["player_name", "display_name"]]
    .drop_duplicates(subset="player_name")
)

average_positions = average_positions.merge(
    player_names,
    left_on="player",
    right_on="player_name",
    how="left"
)

average_positions["display_name"] = (
    average_positions["display_name"]
    .fillna(average_positions["player"])
)

network_connections = pass_connections.merge(
    average_positions[
        ["player", "x", "y", "completed_passes"]
    ],
    on="player",
    how="left"
)

recipient_positions = average_positions[
    ["player", "x", "y", "completed_passes"]
].rename(
    columns={
        "player": "pass_recipient",
        "x": "end_x",
        "y": "end_y",
        "completed_passes": "recipient_completed_passes"
    }
)

network_connections = network_connections.merge(
    recipient_positions,
    on="pass_recipient",
    how="left"
)

network_connections = network_connections.dropna(
    subset=["x", "y", "end_x", "end_y"]
).copy()

max_pass_count = network_connections["pass_count"].max()

network_connections["line_width"] = (
    1
    + 5
    * network_connections["pass_count"]
    / max_pass_count
)

st.subheader(f"Datos de la red de pases {preposicion_equipo} {selected_team}")

st.dataframe(
    network_connections,
    use_container_width=True
)

max_completed_passes = average_positions["completed_passes"].max()

average_positions["node_size"] = (
    300
    + 1200
    * average_positions["completed_passes"]
    / max_completed_passes
)

network_pitch = Pitch(
    pitch_type="statsbomb",
    pitch_color="#f2f2f2",
    line_color="#222222"
)

network_fig, network_ax = network_pitch.draw(
    figsize=(12, 8)
)

network_pitch.lines(
    network_connections["x"],
    network_connections["y"],
    network_connections["end_x"],
    network_connections["end_y"],
    lw=network_connections["line_width"],
    color="#3b82f6",
    alpha=0.6,
    zorder=1,
    ax=network_ax
)

network_pitch.scatter(
    average_positions["x"],
    average_positions["y"],
    s=average_positions["node_size"],
    color="#f59e0b",
    edgecolors="#111827",
    linewidth=1.5,
    alpha=0.95,
    zorder=2,
    ax=network_ax
)

for player_position in average_positions.itertuples():
    network_pitch.annotate(
        player_position.display_name,
        xy=(player_position.x, player_position.y),
        ha="center",
        va="center",
        fontsize=8,
        fontweight="bold",
        color="#111827",
        zorder=3,
        ax=network_ax
    )

network_ax.set_title(
    f"Red de pases {preposicion_equipo} {selected_team}\n{match}",
    fontsize=16,
    fontweight="bold",
    pad=20
)

st.caption(
    "La red incluye los pases completados con receptor identificado durante "
    "todo el partido. Cada nodo representa la posición media desde la que "
    "un jugador realiza esos pases, y su tamaño refleja el número de pases "
    "completados con receptor identificado. El grosor de las líneas indica "
    "la frecuencia de pases completados entre pasador y receptor. "
    "Se incluyen titulares y suplentes que participan en alguna conexión."
)

st.pyplot(network_fig)
