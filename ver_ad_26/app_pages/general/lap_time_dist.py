import plotly.express as px 
import streamlit as st
from f1_helpers import get_top5_laps, get_colors
laps = get_top5_laps()
driver_colors, compound_colors = get_colors()

st.title('Lap Time Distribution')

violin = px.violin(laps,
                   x='Driver',
                   y='LapTimeSeconds',
                   color='Driver',
                   color_discrete_map=driver_colors,
                   template='plotly_dark',
                   violinmode='overlay',
                   labels={'LapTimeSeconds': 'Lap Time (seconds)', 'Driver': 'Driver'},
                   title='Lap Time Distribution of Top 5 Drivers in Abu Dhabi GP 2026'
                   )

dots = px.strip(
    laps,
    x='Driver',
    y='LapTimeSeconds',
    color='Compound',
    color_discrete_map=compound_colors,
    stripmode='overlay',
    template='plotly_dark',
    hover_data={'LapNumber': True, 'Compound': True, 'LapTimeSeconds': True},
)
dots.update_traces(jitter=0.6, marker_size=5)

violin.add_traces(dots.data)
violin.update_layout(boxmode='overlay', legend_title_text='Compound and Driver')

st.plotly_chart(violin)

st.subheader('Analysis')
st.markdown('My analysis')