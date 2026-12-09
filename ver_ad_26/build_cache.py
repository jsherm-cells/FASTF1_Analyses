from pathlib import Path
import fastf1
import fastf1.plotting


CACHE_DIR = Path(__file__).parent / 'fastf1_cache'
CACHE_DIR.mkdir(exist_ok=True)  


fastf1.Cache.configure(cache_dir=str(CACHE_DIR))


race = fastf1.get_session(2026, 23, 'R')
race.load()  


race.get_circuit_info()                                    
fastf1.plotting.get_driver_color_mapping(session=race)     
fastf1.plotting.get_compound_mapping(session=race)        

print('Done! Cache saved to', CACHE_DIR)