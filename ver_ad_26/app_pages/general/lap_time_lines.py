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
st.markdown(
    '''
For the first 14 laps, all five drivers were on softs and running similar lap times. Once
VER (lap 14), ANT (lap 15), and RUS (lap 19) pitted for mediums, two groups formed. VER, ANT,
and RUS were clearly the fastest, with lap times staying close to each other, although VER's
pace slowly fades towards the end of his medium stint on lap 34. RUS's inconsistency also
shows here: his lap times spike and drop more often, and by larger margins, which at times
separates him from the lead group. The McLarens make up the second group, with similar pace
to each other but roughly a second slower. Part of that gap is tyre age, as NOR and PIA stayed
out on their starting softs until laps 31 and 34.

The final stint is where Mega Max appears. In the first 12 laps after his last stop (laps
35–46), VER is in a group of his own, setting faster lap times than anyone else in the top
five. PIA also shows his colors, running closely with ANT through to the flag. RUS's
inconsistency remains, and NOR suffers heavy degradation from lap 50 to the end.
'''
)

