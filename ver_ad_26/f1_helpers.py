import fastf1
import fastf1.plotting
import numpy as np
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import streamlit as st
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
from pathlib import Path


CACHE_DIR = Path(__file__).parent / 'fastf1_cache'
fastf1.Cache.configure(cache_dir=str(CACHE_DIR))

fastf1.Cache.offline_mode(True)

@st.cache_resource(show_spinner='Loading race data from FastF1...')
def load_race():
    race = fastf1.get_session(2026, 23, 'R')
    race.load()
    return race

@st.cache_resource(show_spinner='Loading circuint info...')
def get_circuit_info():
    return load_race().get_circuit_info()

@st.cache_resource(show_spinner='Loading driver coloring...')
def get_colors():
    race = load_race()
    driver_colors = fastf1.plotting.get_driver_color_mapping(session=race)
    compound_colors = fastf1.plotting.get_compound_mapping(session=race)
    return driver_colors, compound_colors

@st.cache_resource(show_spinner='Loading top five driver data...')
def get_top5_laps():
    race = load_race()
    top_5 = race.drivers[:5]
    laps = race.laps.pick_drivers(top_5).pick_quicklaps()
    laps['LapTimeSeconds'] = laps['LapTime'].dt.total_seconds()
    return laps

@st.cache_data(show_spinner= 'Loading telemetry data...')
def get_lap_telemetry(drivers, lap_number):
    """Your f1_tele loop, for any drivers on any lap."""
    race = load_race()
    lap_rows = race.laps[race.laps['LapNumber'] == lap_number].pick_drivers(drivers)

    tele_list = []
    for _, lap in lap_rows.iterlaps():
        tele = lap.get_telemetry().add_distance().assign(Driver=lap['Driver'])
        tele_list.append(tele)

    if not tele_list:
        return pd.DataFrame()
    return pd.DataFrame(pd.concat(tele_list, ignore_index=True))

def pick_colors(drivers):
    """Team colors, but teammates (same color) get a backup color so you can tell them apart."""
    driver_colors, _ = get_colors()
    backups = ['#FFFFFF', '#FFD700', '#00FFFF', '#FF69B4', '#7CFC00']
    used, out = set(), {}
    for drv in drivers:
        color = driver_colors.get(drv, '#88888888')
        if color.lower() in used:
            color = backups[len(out) % len(backups)]
        used.add(color.lower())
        out[drv] = color
    return out

def add_corner_labels(ax, offset=800):
    for _, corner in get_circuit_info().corners.iterrows():
        ang = np.deg2rad(corner['Angle'])
        tx = corner['X'] + offset * np.cos(ang)
        ty = corner['Y'] + offset * np.sin(ang)
        ax.plot([corner['X'], tx], [corner['Y'], ty], color='grey', lw=0.8, zorder=1)
        ax.scatter(tx, ty, s=200, color='grey', zorder=2)
        ax.text(tx, ty, f"{corner['Number']}{corner['Letter']}",
                ha='center', va='center', color='white', fontsize=8, zorder=3)

def delta_track_map(tele, ref_drv, cmp_drv, lap_number):
    """Your VER vs ANT track map, for ANY two drivers. Returns (fig, final_gap)."""
    colors = pick_colors([ref_drv, cmp_drv])

    ref = tele[tele['Driver'] == ref_drv]
    cmp = tele[tele['Driver'] == cmp_drv]

    step = 10
    dist = np.arange(0, min(ref['Distance'].max(), cmp['Distance'].max()), step)
    ref_t = np.interp(dist, ref['Distance'], ref['Time'].dt.total_seconds())
    cmp_t = np.interp(dist, cmp['Distance'], cmp['Time'].dt.total_seconds())
    x = np.interp(dist, ref['Distance'], ref['X'])
    y = np.interp(dist, ref['Distance'], ref['Y'])
    delta = cmp_t - ref_t

    gain = pd.Series(np.gradient(delta, dist) * 100).rolling(5, center=True, min_periods=1).mean().to_numpy()
    points = np.array([x, y]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    seg_gain = (gain[:-1] + gain[1:]) / 2

    fig, ax = plt.subplots(figsize=(12, 7), facecolor='black')
    ax.set_facecolor('black')
    ax.plot(x, y, color='#333333', linewidth=12, zorder=0)

    seg_colors = np.where(seg_gain > 0, colors[ref_drv], colors[cmp_drv])
    ax.add_collection(LineCollection(segments, colors=seg_colors, linewidth=6))
    ax.set_aspect('equal')
    ax.axis('off')

    fig.suptitle(f'{ref_drv} vs. {cmp_drv} Lap {lap_number}', color='white', fontsize=14)
    ax.legend(handles=[Line2D([0], [0], color=colors[ref_drv], lw=6, label=f'{ref_drv} faster'),
                       Line2D([0], [0], color=colors[cmp_drv], lw=6, label=f'{cmp_drv} faster')],
              loc='upper center', bbox_to_anchor=(0.5, -0.02), ncol=2, frameon=False,
              labelcolor='white', fontsize=12)
    add_corner_labels(ax)

    return fig, delta[-1]

def telemetry_chart(tele, channel):
    """One of your speed/throttle/brake/gear/rpm charts, for any channel."""
    fig = px.line(
        tele,
        x='Distance',
        y=channel,
        color='Driver',
        color_discrete_map=pick_colors(list(tele['Driver'].unique())),
        template='plotly_dark',
    )
    for _, corner in get_circuit_info().corners.iterrows():
        fig.add_vline(
            x=corner['Distance'],
            line_dash='dash',
            line_color='gray',
            line_width=1,
            annotation_text=f"{corner['Number']}{corner['Letter']}",
            annotation_position='top',
            annotation_font_size=10,
        )
    fig.update_layout(hovermode='x unified')
    return fig

def position_chart(ref_drv, cmp_drv):
    race = load_race()
    laps = race.laps
    battle = laps[laps['Driver'].isin([ref_drv, cmp_drv])]
    fig = px.line(
        battle,
        x='LapNumber',
        y='Position',
        color='Driver',
        color_discrete_map=pick_colors([ref_drv, cmp_drv]),
        labels={'Position': 'Position', 'LapNumber': 'Lap #'},
        title='Position Changes Over Lap'
    )
    fig.update_yaxes(autorange='reversed')
    return fig 

def show_telemetry_tabs(tele):
    channels = {'Speed': 'Speed', 'Throttle': 'Throttle', 'Brake': 'Brake', 'Gear': 'nGear', 'RPM': 'RPM'}
    tabs = st.tabs(list(channels.keys()) + ['Position'])
    for tab, column in zip(tabs, channels.values()):
        with tab:
            st.plotly_chart(telemetry_chart(tele, column))
    with tabs[-1]:
            ref_drv, cmp_drv = tele['Driver'].unique()[:2]
            st.plotly_chart(position_chart(ref_drv, cmp_drv))

def lap_time_gap(ref_drv, cmp_drv, lap_number):
    laps = load_race().laps
    rows = laps[laps['LapNumber'] == lap_number].pick_drivers([ref_drv, cmp_drv])
    times = rows.set_index('Driver')['LapTime'].dt.total_seconds()
    return times[cmp_drv] - times[ref_drv]

def show_battle(ref_drv, cmp_drv, lap_number, analysis):
    st.title(f'{ref_drv} vs. {cmp_drv}')
    st.caption(f'Lap {lap_number}')
    tele = get_lap_telemetry([ref_drv, cmp_drv], lap_number)
    fig, _ = delta_track_map(tele, ref_drv, cmp_drv, lap_number)
    final_gap = lap_time_gap(ref_drv, cmp_drv, lap_number)

    left, mid, right = st.columns([1, 3, 1])
    with mid:
        st.pyplot(fig)
    plt.close(fig)

    with right:
        faster = ref_drv if final_gap > 0 else cmp_drv
        st.metric(f'Faster on lap {lap_number}', faster, f'{abs(final_gap):.3f} s')
        st.subheader('Analysis')
        st.markdown(analysis)

    st.subheader('Telemetry')
    show_telemetry_tabs(tele)