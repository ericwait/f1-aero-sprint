"""
Minimal test to reproduce kernel crash with get_telemetry()
"""
import fastf1
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

print("1. Setting up cache...")
cache_dir = Path('data/telemetry/cache')
cache_dir.mkdir(parents=True, exist_ok=True)
fastf1.Cache.enable_cache(str(cache_dir))

print("2. Loading session...")
session = fastf1.get_session(2024, 'Monaco', 'Q')
session.load()
print(f"   Session loaded: {session.event['EventName']}")

print("3. Getting laps...")
laps = session.laps.pick_driver('VER')
print(f"   Found {len(laps)} laps")

print("4. Getting fastest lap...")
fastest_lap = laps.pick_fastest()
print(f"   Fastest lap: {fastest_lap['LapTime']}")
print(f"   Lap type: {type(fastest_lap)}")
print(f"   Has get_telemetry: {hasattr(fastest_lap, 'get_telemetry')}")

print("5. Attempting to get telemetry...")
try:
    telemetry = fastest_lap.get_telemetry()
    print(f"   SUCCESS! Telemetry loaded: {len(telemetry)} points")
    print(f"   Channels: {telemetry.columns.tolist()[:5]}...")
except Exception as e:
    print(f"   FAILED: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print("6. Script completed without crash!")
