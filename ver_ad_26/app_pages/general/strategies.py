import pandas as pd
import plotly.express as px
import streamlit as st
from f1_helpers import load_race, get_colors

race = load_race()
top_5 = race.drivers[:5]
driver_colors, compound_colors = get_colors()

st.title('Strategies')

stints = (
    pd.DataFrame(race.laps.pick_drivers(top_5))
    .groupby(['Driver', 'Stint', 'Compound'], as_index=False)
    .agg(StartLap=('LapNumber', 'min'), EndLap=('LapNumber', 'max'))
)
stints['StintLength'] = stints['EndLap'] - stints['StartLap'] + 1
stints['BarStart'] = stints['StartLap'] - 1

strategy = px.bar(
    stints,
    x='StintLength',
    y='Driver',
    color='Compound',
    color_discrete_map=compound_colors,
    template='plotly_dark',
    orientation='h',
    base='BarStart',
    barmode='overlay',
    hover_data=['StartLap', 'EndLap', 'StintLength'],
    labels={'StintLength': 'Stint Length (laps)', 'LapNumber': 'Lap Number', 'Compound': 'Compound'},
    title='Strategies of Top 5 Drivers in Abu Dhabi GP 2026'
)
st.plotly_chart(strategy)

with st.expander('Show stint table'):
    st.dataframe(stints, hide_index=True)

st.subheader('Analysis')
st.markdown(
    '''
As in the other two visuals, the top five split into two groups. The Mercedes pair and VER
ran a two-stop (soft–medium–soft), while the McLarens ran a one-stop (soft–medium). The
two-stop was the faster strategy and carried VER to the win, although PIA's one-stop was
enough to split VER and ANT.

The soft, normally the faster tyre with higher degradation, turned out to be the more
dependable tyre in this race, with strong pace and manageable wear. The McLarens showed how
well it held up in their opening stints, running their softs for 31 (NOR) and 34 (PIA) laps
(Lap Time Lines, laps 1–34), and ANT finished the race on a 27-lap soft stint (laps 32–58).
The medium was solid, but not over a long stint. The Mercedes pair and VER used it for
shorter stints, and even those faded towards the end (Lap Time Lines: VER laps 15–34, ANT laps
16–31, RUS laps 20–32). NOR's 27-lap medium stint shows what happens when it's pushed further,
falling away from lap 50 onwards (Lap Time Lines, laps 50–58).
An interesting question is whether PIA would have been better off stopping earlier, like NOR.
An earlier stop could have given him track position, but the data suggests his later stop
helped him. His mediums were three laps younger than NOR's at the finish (24 laps vs. 27).
Had he pitted as early as NOR, he could have faced the same late degradation and been even
more exposed to VER in the closing laps.
'''
)

    