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
st.markdown(
    '''
The top five performed differently depending on the tyre compound. VER's Red Bull was the
fastest on the soft tyre and had the tightest distribution of the group. ANT's Mercedes came
next, also strongest on the soft, with most of his laps packed into the 88 to 90 second range.
RUS was also quicker on the soft, but far less consistent: his soft and medium lap times
overlap heavily, with no clean split between the two compounds. The McLarens were the
opposite, quicker on the medium and noticeably more spread out on the soft. PIA was also much
more consistent than his teammate NOR on the medium, which we'll dig into later.

Something to conisder: compound isn't the only thing changing here. The McLarens ran their mediums at
the end of the race on a light fuel load and started their softs on a full tank, which makes
their medium times look better than the compound alone would.
'''
)