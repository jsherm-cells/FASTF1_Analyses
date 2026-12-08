import matplotlib.pyplot as plt
import streamlit as st
from f1_helpers import load_race, get_lap_telemetry, delta_track_map, show_telemetry_tabs

race = load_race()
all_drivers = sorted(race.laps['Driver'].unique())
total_laps = int(race.laps['LapNumber'].max())

st.title('Build Your Own Battle')

col1, col2 = st.columns([2,1])
with col1:
    chosen = st.multiselect('Drivers', all_drivers, default=['VER', 'ANT'], max_selections=2)
with col2:
    lap_number = st.slider('Lap', min_value=1, max_value=total_laps, value=49)

if len(chosen) < 2:
    st.info('Pick two drivers')
    st.stop()

tele = get_lap_telemetry(chosen, lap_number)
found = list(tele['Driver'].unique()) if not tele.empty else []
missing = [d for d in chosen if d not in found]
if missing: 
    st.warning(f"No telemtry on lap {lap_number} for: {','.join(missing)}")
drivers = [d for d in chosen if d in found]

if len(drivers) < 2:
    st.stop()

st.subheader('Track Map')
fig, final_gap = delta_track_map(tele, drivers[0], drivers[1], lap_number)

left, mid, right = st.columns([1, 3, 1])
with mid:
    st.pyplot(fig)
plt.close(fig)

with right:
    faster = drivers[0] if final_gap > 0 else drivers[1]
    st.metric(f'Faster on lap {lap_number}', faster, f'{abs(final_gap):.3f} s')

plt.close(fig)

st.subheader('Telemetry')
show_telemetry_tabs(tele)