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
st.markdown('my analysis')

    