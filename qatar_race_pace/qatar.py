import pandas as pd
import fastf1
import fastf1.plotting
import plotly.express as px
import seaborn as sns
from matplotlib import pyplot as plt
import streamlit as st

fastf1.plotting.setup_mpl(color_scheme='fastf1')

race = fastf1.get_session(2026, 'Qatar', 'R')
race.load()

top_ten = race.drivers[:10]

laps = race.laps.pick_drivers(top_ten).pick_quicklaps()
laps = laps.reset_index()

finishing_order = [race.get_driver(i)['Abbreviation'] for i in top_ten]

fig, ax = plt.subplots(figsize=(10,5))

laps['LapTimeSeconds'] = laps['LapTime'].dt.total_seconds()

sns.violinplot(
    data=laps,
    x='Driver',
    y='LapTimeSeconds',
    hue='Driver',
    inner=None,
    order=finishing_order,
    palette=fastf1.plotting.get_driver_color_mapping(session=race),
)

sns.swarmplot(
    data=laps,
    x='Driver',
    y='LapTimeSeconds',
    order=finishing_order,
    hue='Compound',
    palette=fastf1.plotting.get_compound_mapping(session=race),
    linewidth=0,
    size=4,
)

ax.set_xlabel('Driver')
ax.set_ylabel('Lap Times (s)')
plt.suptitle('2026 Qatar Gran Prix Lap Time Distrobution')
sns.despine(left=True, bottom=True)

plt.tight_layout()

team_order = (
    laps[['Team', 'LapTimeSeconds']]
    .groupby('Team')
    .median('LapTimeSeconds')
    .sort_values('LapTimeSeconds')
    .index
)


team_colors = {team: fastf1.plotting.get_team_color(team, session=race) for team in team_order}
driver_colors = fastf1.plotting.get_driver_color_mapping(session=race)
compound_color = fastf1.plotting.get_compound_mapping(session=race)

fig = px.box(
    laps,
    x='Team',
    y='LapTimeSeconds',
    template='plotly_dark',
    color='Team',
    color_discrete_map=team_colors,
    category_orders= {'Team' : team_order},
    labels={'LapTimeSeconds': 'Lap Time (s)'},
    title = '2026 Qatar Gran Prix Team Race Pace'
)

violin = px.violin(
    laps,
    x='Driver',
    y='LapTimeSeconds',
    color='Driver',
    color_discrete_map=driver_colors,
    title='2026 Top Ten Lap Time Distrobution',
    labels={'Driver': 'Drivers', 'LapTimeSeconds': 'Lap Time (s)'},
    violinmode='overlay',
    template='plotly_dark',

)
violin.update_traces(showlegend=False)

dots = px.strip(
    laps,
    x='Driver',
    y='LapTimeSeconds',
    color='Compound',
    color_discrete_map=compound_color,
    stripmode='overlay',
    template='plotly_dark'
)
dots.update_traces(jitter=0.6, marker_size=5)

violin.add_traces(dots.data)
violin.update_layout(boxmode='overlay', legend_title_text='Compound')

line = px.line(
    laps,
    x='LapNumber',
    y='LapTimeSeconds',
    color='Driver',
    color_discrete_map=driver_colors,
    template='plotly_dark',
    title='Lap times (s) over the race',
    labels={'LapNumber': 'Lap #', 'LapTimeSeconds': 'Lap Time (s)'},
    line_dash='Driver',
)

stints = (
    pd.DataFrame(race.laps.pick_drivers(top_ten))
    .groupby(['Driver', 'Stint', 'Compound'], as_index=False)
    .agg(StartLap=('LapNumber', 'min'), EndLap=('LapNumber', 'max'))
)
stints['StintLength'] = stints['EndLap'] - stints['StartLap'] + 1
stints['BarStart'] = stints['StartLap'] - 1

strat = px.bar(
    stints,
    x='StintLength',
    y='Driver',
    orientation='h',
    color='Compound',
    base='BarStart',
    category_orders={'Team' : team_order},
    barmode='overlay',
    color_discrete_map=compound_color,
    template='plotly_dark',
    title='Strategies',
    labels={'StintLength': 'Lap'},
    hover_data=['StartLap', 'EndLap']
)

pos = px.line(
    laps,
    x='LapNumber',
    y='Position',
    color='Driver',
    color_discrete_map=driver_colors,
    template='plotly_dark',
    title = 'Position over the race',
    labels={'LapNumber': 'Lap #', 'Position': 'Position'},
)

st.set_page_config(layout='wide')
st.title('2026 Qatar Grand Prix Pace Analysis')
st.header('By: Jake Sherman')
st.write('An analysis of the pace of the top ten drivers and teams')

st.plotly_chart(violin, width='stretch')
st.plotly_chart(strat, width='stretch')
st.plotly_chart(line, width='stretch')
st.plotly_chart(fig, width='stretch')
st.plotly_chart(pos, width='stretch')