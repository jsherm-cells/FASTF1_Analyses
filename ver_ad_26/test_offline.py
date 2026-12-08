# test_offline.py
# Loads the race with FastF1 forbidden from using the internet.
# If anything is missing from the cache, you'll see a warning that says
# "Offline mode is enabled but no cached response is available for ..."

from pathlib import Path
import fastf1

CACHE_DIR = Path(__file__).parent / 'fastf1_cache'
fastf1.Cache.configure(cache_dir=str(CACHE_DIR))
fastf1.Cache.offline_mode(True)    # no internet requests allowed

race = fastf1.get_session(2026, 23, 'R')
race.load()
print('Laps loaded:', len(race.laps))
print('Corners:', len(race.get_circuit_info().corners))

# Telemetry check: VER lap 49, like your first battle page
lap = race.laps.pick_drivers('VER').pick_laps(49).iloc[0]
print('VER lap 49 telemetry rows:', len(lap.get_telemetry()))