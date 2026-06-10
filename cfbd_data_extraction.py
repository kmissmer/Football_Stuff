import cfbd
import pandas as pd
import dotenv
import os

import sqlite3
conn = sqlite3.connect('cfbd_data.db')

c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS CFBD_Player_Season_Stats (
    season INTEGER,
    playerId INTEGER,
    player TEXT,
    position TEXT,
    team TEXT,
    conference TEXT,
    defensive_PD INTEGER,
    defensive_QB_HUR INTEGER,
    defensive_SACKS INTEGER,
    defensive_SOLO INTEGER,
    defensive_TD INTEGER,
    defensive_TFL INTEGER,
    defensive_TOT INTEGER,
    fumbles_FUM INTEGER, 
    fumbles_LOST INTEGER, 
    fumbles_REC INTEGER, 
    interceptions_AVG REAL, 
    interceptions_INT INTEGER,
    interceptions_TD INTEGER, 
    interceptions_YDS INTEGER, 
    kickReturns_AVG REAL,
    kickReturns_LONG INTEGER, 
    kickReturns_NO INTEGER, 
    kickReturns_TD INTEGER,
    kickReturns_YDS INTEGER, 
    kicking_FGA INTEGER, 
    kicking_FGM INTEGER, 
    kicking_LONG INTEGER,
    kicking_PCT REAL, 
    kicking_PTS INTEGER, 
    kicking_XPA INTEGER,
    kicking_XPM INTEGER,
    passing_ATT INTEGER, 
    passing_COMPLETIONS INTEGER,
    passing_INT INTEGER, 
    passing_PCT REAL,
    passing_TD INTEGER, 
    passing_YDS INTEGER, 
    passing_YPA REAL, 
    puntReturns_AVG REAL,
    puntReturns_LONG INTEGER, 
    puntReturns_NO INTEGER, 
    puntReturns_TD INTEGER,
    puntReturns_YDS INTEGER, 
    punting_In_20 INTEGER, 
    punting_LONG INTEGER, 
    punting_NO INTEGER,
    punting_TB INTEGER, 
    punting_YDS INTEGER, 
    punting_YPP REAL, 
    receiving_LONG INTEGER,
    receiving_REC INTEGER, 
    receiving_TD INTEGER, 
    receiving_YDS INTEGER, 
    receiving_YPR REAL,
    rushing_CAR INTEGER, 
    rushing_LONG INTEGER, 
    rushing_TD INTEGER, 
    rushing_YDS INTEGER,
    rushing_YPC REAL
    )
    """
)

dotenv.load_dotenv()

configuration = cfbd.Configuration(
    access_token = os.getenv('CFBD_ACCESS_TOKEN')
)

with cfbd.ApiClient(configuration) as api_client:
    stats_api = cfbd.StatsApi(api_client)
    
    data = []

    for season in range(2010, 2020):
        response = stats_api.get_player_season_stats(year=season)
        data.extend([s.to_dict() for s in response])
    df = pd.DataFrame(data)


# pivot data
df['stat_col'] = df['category'] + '_' + df['statType']

df_wide = df.pivot_table(
    index=['season', 'playerId', 'player', 'position', 'team', 'conference'],
    columns='stat_col',
    values='stat',
    aggfunc='sum'
).reset_index()


# rename punting_In 20 to punting_In_20 and defensive_QB HUR to defensive_QB_HUR

df_wide = df_wide.rename(columns={'punting_In 20': 'punting_In_20', 'defensive_QB HUR': 'defensive_QB_HUR'})

df_wide[df_wide['player'] == 'Trevor Lawrence']

df_wide.columns

df[df['playerId'] == '100009']

c.execute("DROP TABLE CFBD_Player_Season_Stats")

# insert data into database
df_wide.to_sql('CFBD_Player_Season_Stats', conn, if_exists='replace', index=False)

df = pd.read_sql("SELECT * FROM CFBD_Player_Season_Stats", conn)

df = pd.read_sql("SELECT * FROM CFBD_Player_Season_Stats WHERE player = 'Trevor Lawrence'", conn)

