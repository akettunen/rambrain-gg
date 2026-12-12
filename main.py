# COPYRIGHT (C) akettunen 2026
import json, os, sys, time, requests, psutil

display = "RamBrain"

def get_base():
    if sys.platform == "win32":
        path = os.path.expandvars(r"%PROGRAMDATA%\SteelSeries\SteelSeries Engine 3\coreProps.json")
    else:
        path = "/Library/Application Support/SteelSeries Engine 3/coreProps.json"
    return "http://" + json.load(open(path))["address"]

def post(base, endpoint, data):
    requests.post(base + endpoint, json=data, timeout=2).raise_for_status()

def setup(base):
    post(base, "/game_metadata", {
        "game": display,
        "game_display_name": "RamBrain",
        "developer": "Me",
        "deinitialize_timer_length_ms": 60000
    })
    post(base, "/bind_game_event", {
        "game": display,
        "event": "RAM",
        "min_value": 0,
        "max_value": 100,
        "icon_id": 0,
        "handlers": [{
            "device-type": "screened",
            "zone": "one",
            "mode": "screen",
            "datas": [{
                "length-millis": 60000,
                "repeats": True,
                "lines": [
                    {"has-text": True, "context-frame-key": "line1"},
                    {"has-text": True, "context-frame-key": "line2"}
                ]
            }]
        }]
    })

def build_lines():
    mem = psutil.virtual_memory()
    filled = int(mem.percent / 100 * 16)
    bar = "#" * filled + "-" * (16 - filled)
    line1 = f"RAM {mem.percent:.0f}%  {mem.used/1024**3:.1f}/{mem.total/1024**3:.0f}GB"
    return int(mem.percent), line1, bar

def send(base, value, line1, line2):
    post(base, "/game_event", {
        "game": display,
        "event": "RAM",
        "data": {"value": value, "frame": {"line1": line1, "line2": line2}}
    })

base = None
last = None
last_send = 0

while True:
    try:
        if base is None:
            base = get_base()
            setup(base)
            last = None

        value, l1, l2 = build_lines()
        now = time.time()
        if (l1, l2) != last or now - last_send > 5:
            send(base, value, l1, l2)
            last, last_send = (l1, l2), now

    except (requests.RequestException, OSError, KeyError, ValueError):
        base = None
        time.sleep(3)
        continue
    time.sleep(1)
