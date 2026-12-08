from pathlib import Path
import streamlit as st

AUTHOR = 'Jake Sherman'

IMAGES = Path(__file__).parents[1] / 'images'

st.title('2026 Abu Dhabi Grand Prix: Mega Max Analysis')
st.markdown(f'#### Welcome! \nBuilt by  {AUTHOR}')

st.subheader('Context')
st.markdown(
    '''
The 2026 Formula 1 season was a chaotic one. New regulations completely changed the way
drivers, teams, and the FIA interact with the sport. Early in the year, back-and-forth
"yo-yo racing" driven by energy management produced nearly three times as many overtakes
at the season-opening Australian Grand Prix as the year before
([GPblog](https://www.gpblog.com/en/news/f1-highlight-surge-in-australian-gp-overtakes-despite-fierce-driver-backlash)).
By the Spanish Grand Prix at the Madring, that number had fallen to just four
([GPblog](https://www.gpblog.com/en/general/damning-madring-stat-exposes-madrid-gps-major-racing-failure)).

Lewis Hamilton (HAM) took his first Grand Prix win with Ferrari at the Barcelona-Catalunya
Grand Prix and his first Ferrari Grand Prix pole in Mexico City. Max Verstappen (VER)
extended a run of scoring points in every race he has finished that now stretches back
more than a decade. Lance Stroll (STR) matched an unwanted record with 14 retirements in a
single season, level with Andrea de Cesaris and Rubens Barrichello. Most excitingly,
Andrea Kimi Antonelli (ANT) won the World Drivers' Championship in only his second season,
becoming the youngest champion in Formula 1 history at just 20 years old.
'''
)

st.subheader('Purpose')
st.markdown(
    '''
The Abu Dhabi Grand Prix can go either way. Some years it decides the championship, as it
did in 2021 and 2025; other years it's a final run for points further down the standings.
This season the title was already settled, but the finale still delivered exhilarating
racing from VER, ANT, Oscar Piastri (PIA), George Russell (RUS), and many others. VER passed
PIA with two laps to go to take the win. The fight for third in the Constructors'
Championship went to the stewards: a five-second penalty for Lando Norris (NOR) after his
clash with RUS handed Red Bull P3 over McLaren by a single point.

This analysis looks at the overall race pace and strategies of the top five finishers
(VER, PIA, ANT, RUS, NOR), then digs into the key battles that shaped the result of the season finale.
'''
    
)

pictures = [
    ('track.jpg', 'Yas Marina Circuit'),
    ('podium.jpg', 'Podium Finishers'),
    ('car.jpg', "Max Verstappen's Car")
]
cols = st.columns(len(pictures))
for col, (file_name, caption) in zip(cols, pictures):
    with col:
        path = IMAGES / file_name
        if path.exists():
            st.image(str(path), caption=caption)
        else:
            st.info(f'Placeholder: add images/{file_name}')

st.divider()
st.subheader('Jump in')
c1, c2, c3 = st.columns(3)
c1.page_link('app_pages/general/lap_time_dist.py',
label='General race analysis')
c2.page_link('app_pages/battles/ver_ant.py', label='Driver battles')
c3.page_link('app_pages/battles/custom_battle.py')
