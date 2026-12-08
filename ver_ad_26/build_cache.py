# build_cache.py
# Run this ONCE on your own PC (where your F1TV login works).
# It downloads the Abu Dhabi race and saves it in a folder called
# fastf1_cache, right next to your app, so you can upload it with your code.

from pathlib import Path
import fastf1
import fastf1.plotting

# Path(__file__).parent = "the folder this script is in" (ver_ad_26)
CACHE_DIR = Path(__file__).parent / 'fastf1_cache'
CACHE_DIR.mkdir(exist_ok=True)   # create the folder if it isn't there yet

# This must come before any other FastF1 call
fastf1.Cache.configure(cache_dir=str(CACHE_DIR))

# Same session as load_race() in f1_helpers.py
race = fastf1.get_session(2026, 23, 'R')
race.load()   # laps, telemetry for every driver and lap, weather, messages

# Download everything else the app uses, so it ends up in the cache too
race.get_circuit_info()                                    # corner numbers on the track maps
fastf1.plotting.get_driver_color_mapping(session=race)     # driver colors
fastf1.plotting.get_compound_mapping(session=race)         # tyre colors

print('Done! Cache saved to', CACHE_DIR)