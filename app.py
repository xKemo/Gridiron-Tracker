import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
from database import connect, initialize

st.set_page_config(page_title='Gridiron Tracker', page_icon='🏈', layout='wide')
initialize()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600&display=swap');
:root {
    --midnight: #111827;
    --night: #0b1020;
    --panel: #161e2e;
    --panel-light: #1d2738;
    --maroon: #7f1d1d;
    --crimson: #a61b29;
    --gold: #eab308;
    --cream: #f7f4ec;
    --line: #303b4d;
}
.stApp {
    background:
        linear-gradient(rgba(148,163,184,.035) 1px, transparent 1px),
        linear-gradient(90deg, rgba(148,163,184,.035) 1px, transparent 1px),
        var(--night);
    background-size: 28px 28px;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #070b14;
    border-right: 4px solid var(--gold);
}
[data-testid="stSidebar"] * {
    color: #f8fafc;
}
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 6px;
}
[data-testid="stSidebar"] [role="radio"] {
    border: 1px solid rgba(255,255,255,.10);
    border-radius: 8px;
    padding: 10px 12px;
    background: rgba(255,255,255,.025);
}
[data-testid="stSidebar"] [role="radio"]:has(input:checked) {
    border-color: var(--gold);
    background: var(--maroon);
}
.block-container {
    max-width: 1240px;
    padding-top: 2.2rem;
}
h1, h2, h3, [data-testid="stMetricLabel"] {
    font-family: 'Barlow Condensed', sans-serif !important;
    letter-spacing: .02em;
}
.team-header {
    display: flex;
    align-items: center;
    gap: 16px;
    margin: -12px 0 26px;
    padding-bottom: 18px;
    border-bottom: 3px solid var(--gold);
}
.team-mark {
    width: 64px;
    height: 64px;
    display: grid;
    place-items: center;
    border: 3px solid var(--gold);
    border-radius: 50%;
    background: var(--maroon);
    box-shadow: 0 4px 0 var(--midnight);
    font-size: 30px;
}
.team-header h1 {
    margin: 0;
    color: #f8fafc;
    font-size: 44px;
    line-height: 1;
    text-transform: uppercase;
}
.team-header p {
    margin: 5px 0 0;
    color: #94a3b8;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: .08em;
    text-transform: uppercase;
}
.page-heading {
    display: flex;
    align-items: end;
    justify-content: space-between;
    margin: 4px 0 18px;
    padding: 12px 16px;
    border-left: 8px solid var(--maroon);
    background: var(--panel);
    box-shadow: 0 8px 20px rgba(0,0,0,.18);
}
.page-heading h2 {
    margin: 0;
    color: #f8fafc;
    font-size: 30px;
    text-transform: uppercase;
}
.page-heading span {
    color: #94a3b8;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
}
[data-testid="stForm"], [data-testid="stFormSubmitButton"] + div {
    border: 1px solid var(--line) !important;
}
[data-testid="stForm"] {
    padding: 22px;
    border-radius: 10px;
    background: var(--panel);
    box-shadow: 0 10px 24px rgba(0,0,0,.24);
}
[data-testid="stForm"] label,
[data-testid="stForm"] p,
[data-testid="stForm"] [data-testid="stMarkdownContainer"] {
    color: #cbd5e1;
}
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input,
[data-testid="stSelectbox"] > div,
[data-testid="stMultiSelect"] > div {
    background: var(--panel-light) !important;
    color: #f8fafc !important;
    border-color: var(--line) !important;
}
[data-testid="stRadio"] label,
[data-testid="stRadio"] p {
    color: #cbd5e1;
}
[data-testid="stMetric"] {
    min-height: 128px;
    justify-content: center;
    border: 1px solid var(--line);
    border-top: 5px solid var(--maroon);
    border-radius: 8px;
    background: var(--panel);
    box-shadow: 0 8px 18px rgba(0,0,0,.22);
}
[data-testid="stMetricValue"] {
    color: #f8fafc;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 36px;
}
[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 8px;
    overflow: hidden;
}
.stAlert {
    background: var(--panel) !important;
    border: 1px solid var(--line) !important;
    color: #e2e8f0 !important;
}
.stButton > button, [data-testid="stFormSubmitButton"] > button {
    border: none;
    border-radius: 6px;
    background: var(--maroon);
    color: white;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 17px;
    font-weight: 700;
    letter-spacing: .04em;
    text-transform: uppercase;
}
.stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
    border: none;
    background: var(--crimson);
    color: white;
}
</style>
""", unsafe_allow_html=True)

def page_heading(title, eyebrow):
    st.markdown(
        f'<div class="page-heading"><h2>{title}</h2><span>{eyebrow}</span></div>',
        unsafe_allow_html=True,
    )

def query(sql, args=()):
    with connect() as db:
        return pd.read_sql_query(sql, db, params=args)

def save(sql, args):
    try:
        with connect() as db:
            db.execute(sql, args)
        return True, None
    except sqlite3.Error as exc:
        return False, str(exc)

st.markdown("""
<div class="team-header">
    <div class="team-mark">GT</div>
    <div>
        <h1>Gridiron Tracker</h1>
        <p>Team operations / attendance desk / fictional demo</p>
    </div>
</div>
""", unsafe_allow_html=True)
page = st.sidebar.radio('Navigation', ['Dashboard','Roster','Games','Record Attendance'])
players = query('SELECT * FROM players')
games = query('SELECT * FROM games ORDER BY date')
if page == 'Roster':
    page_heading('Roster', f'{len(players)} active players')
    with st.form('player', clear_on_submit=True):
        name = st.text_input('Player name')
        jersey = st.number_input('Jersey number', 1, 99)
        position = st.selectbox('Position', ['QB','RB','WR','TE','OL','DL','LB','DB','K','P'])
        year = st.selectbox('Class year',['Freshman','Sophomore','Junior','Senior','Graduate'])
        if st.form_submit_button('Add player'):
            if name.strip():
                saved, error = save(
                    'INSERT INTO players(name,jersey,position,class_year) VALUES(?,?,?,?)',
                    (name.strip(), jersey, position, year),
                )
                if saved:
                    st.success('Player saved')
                else:
                    st.error(f'Could not save player: {error}')
            else: st.error('Enter a player name')
    st.dataframe(query('SELECT * FROM players'),hide_index=True)
elif page == 'Games':
    page_heading('Schedule', f'{len(games)} games recorded')
    with st.form('game',clear_on_submit=True):
        opponent = st.text_input('Opponent')
        date = st.date_input('Game date')
        venue = st.radio('Location',['Home','Away'])
        fans = st.number_input('Fan attendance (optional)',min_value=0,value=None,step=1)
        capacity = st.number_input('Stadium capacity (optional)',min_value=1,value=None,step=1)
        if st.form_submit_button('Add game'):
            if opponent.strip():
                if fans is not None and capacity is not None and fans > capacity:
                    st.error('Fan attendance cannot exceed stadium capacity')
                else:
                    saved, error = save(
                        'INSERT INTO games(opponent,date,home_away,fans,capacity) VALUES(?,?,?,?,?)',
                        (opponent.strip(), str(date), venue, fans, capacity),
                    )
                    if saved:
                        st.success('Game saved')
                    else:
                        st.error(f'Could not save game: {error}')
            else: st.error('Enter an opponent')
    st.dataframe(query('SELECT * FROM games'),hide_index=True)
elif page == 'Record Attendance':
    page_heading('Attendance Report', 'Player availability log')
    if players.empty or games.empty: st.info('Add a player and game first.')
    else:
        p = st.selectbox('Player',players.id,format_func=lambda x: players.loc[players.id==x,'name'].iloc[0])
        g = st.selectbox('Game',games.id,format_func=lambda x: games.loc[games.id==x,'opponent'].iloc[0]+' | '+games.loc[games.id==x,'date'].iloc[0])
        with st.form(f'attendance-{p}-{g}'):
            a = st.selectbox('Attendance',['Present','Absent','Late','Excused'])
            v = st.selectbox('Availability',['Available','Questionable','Out'])
            r = st.selectbox('Reason',['Undisclosed','Injury','Illness','Suspension','Personal','Other'])
            if st.form_submit_button('Save attendance'):
                saved, error = save(
                    'INSERT INTO records VALUES(?,?,?,?,?) ON CONFLICT(player_id,game_id) DO UPDATE SET attendance=excluded.attendance, availability=excluded.availability, reason=excluded.reason',
                    (int(p), int(g), a, v, r),
                )
                if saved:
                    st.success('Record saved or updated')
                else:
                    st.error(f'Could not save attendance: {error}')
        st.dataframe(query('SELECT p.name,g.opponent,r.attendance,r.availability,r.reason FROM records r JOIN players p ON p.id=r.player_id JOIN games g ON g.id=r.game_id'),hide_index=True)
else:
    page_heading('Team Dashboard', 'Live program overview')
    m = st.columns(4)
    m[0].metric('Total roster', len(players))
    m[1].metric('Games logged', len(games))
    m[2].metric('Attendance records', len(query('SELECT * FROM records')))
    m[3].metric('Home games', int(games['home_away'].eq('Home').sum()) if not games.empty else 0)
    if games.empty: st.info('Add a game to see statistics.')
    else:
        g = st.selectbox('Select game',games.id,format_func=lambda x: games.loc[games.id==x,'opponent'].iloc[0]+' | '+games.loc[games.id==x,'date'].iloc[0])
        records = query('SELECT p.name,r.attendance,r.availability,r.reason FROM records r JOIN players p ON p.id=r.player_id WHERE game_id=?',(int(g),))
        game = games.loc[games.id==g].iloc[0]
        present = records.attendance.isin(['Present','Late']).sum()
        c = st.columns(4)
        c[0].metric('Present / late',int(present)); c[1].metric('Attendance rate',f'{present/len(records):.1%}' if len(records) else 'Unknown'); c[2].metric('Out',int((records.availability=='Out').sum())); c[3].metric('Fan attendance','Unknown' if pd.isna(game.fans) else f'{int(game.fans):,}')
        st.dataframe(records,hide_index=True)
        if games.fans.notna().any():
            attendance_chart = px.bar(
                games.dropna(subset=['fans']),
                x='opponent',
                y='fans',
                title='Fan Attendance By Game',
                color_discrete_sequence=['#7f1d1d'],
            )
            attendance_chart.update_layout(
                plot_bgcolor='rgba(22,30,46,1)',
                paper_bgcolor='rgba(22,30,46,1)',
                title_font={'family':'Barlow Condensed','size':24,'color':'#f8fafc'},
                font={'family':'Inter','color':'#cbd5e1'},
                margin={'l':20,'r':20,'t':60,'b':20},
            )
            attendance_chart.update_xaxes(showgrid=False)
            attendance_chart.update_yaxes(gridcolor='#d8d5cd', zeroline=False)
            st.plotly_chart(attendance_chart, use_container_width=True)
