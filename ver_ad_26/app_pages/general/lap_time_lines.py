import plotly.express as px 
import streamlit as st 
from f1_helpers import get_top5_laps, get_colors

laps = get_top5_laps()
driver_colors, compound_colors = get_colors()

st.title('Lap Time Lines')

line = px.line(
    laps,
    x='LapNumber',
    y='LapTimeSeconds',
    color='Driver',
    color_discrete_map=driver_colors,
    template='plotly_dark',
    labels={'LapTimeSeconds': 'Lap Time (seconds)', 'LapNumber': 'Lap Number', 'Driver': 'Driver'},
    title='Lap Times in Abu Dhabi GP 2026'
)
st.plotly_chart(line)

st.subheader('Analysis')
st.markdown('My analysis')

