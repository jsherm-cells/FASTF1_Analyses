from pathlib import Path
import streamlit as st

AUTHOR = 'Jake Sherman'

IMAGES = Path(__file__).parents[1] / 'images'

st.title('2026 Abu Dhabi Grand Prix: Mega Max Analysis')
st.markdown(f'#### Welcome! \nBuilt by  {AUTHOR}')

st.subheader('Context')
st.markdown(
    'context paragraph'
)

st.subheader('Purpose')
st.markdown(
    'write purpose here'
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
