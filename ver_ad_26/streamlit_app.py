import streamlit as st

st.set_page_config(page_title='Abu Dhabi GP 2026 (Top 5)', layout='wide')

home = st.Page('app_pages/home.py', title='Home', default=True)

lap_dist = st.Page('app_pages/general/lap_time_dist.py',
                   title='Lap Time Distrobution')
lap_lines = st.Page('app_pages/general/lap_time_lines.py',
                    title='Lap Times Across the Race')
strategies = st.Page('app_pages/general/strategies.py',
                     title='Strategies')

ver_ant = st.Page('app_pages/battles/ver_ant.py',
                  title='VER vs ANT')
ver_pia = st.Page('app_pages/battles/ver_pia.py',
                  title='VER vs PIA')
rus_nor = st.Page('app_pages/battles/rus_nor.py',
                  title='RUS vs NOR')
custom = st.Page('app_pages/battles/custom_battle.py',
                 title='Build Your Own Battle')
pg = st.navigation(
    {
        '': [home],
        'General': [lap_dist, lap_lines, strategies],
        'Battles': [ver_ant, ver_pia, rus_nor, custom]
    },
    position='top'
)

pg.run()