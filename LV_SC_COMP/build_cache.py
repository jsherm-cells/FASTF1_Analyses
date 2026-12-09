from pathlib import Path
import fastf1
import fastf1.plotting


CACHE_DIR = Path(__file__).parent / 'fastf1_cache'
CACHE_DIR.mkdir(exist_ok=True)


fastf1.Cache.configure(cache_dir=str(CACHE_DIR))



q25 = fastf1.get_session(2025, 'Las Vegas', 'Q')
q25.load()


q25.get_circuit_info()
fastf1.plotting.get_driver_color_mapping(session=q25)
fastf1.plotting.get_compound_mapping(session=q25)



q26 = fastf1.get_session(2026, 'Las Vegas', 'Q')
q26.load()


q26.get_circuit_info()
fastf1.plotting.get_driver_color_mapping(session=q26)
fastf1.plotting.get_compound_mapping(session=q26)


print('Done! Cache saved to', CACHE_DIR)
