import os, subprocess, sys, time, logging, psutil

HERE = os.path.dirname(os.path.abspath(__file__))

RAM_SCRIPT = os.path.join(HERE, "main")

# SteelSeries GG process names (lowercase)
GG_NAMES = {"steelseriesgg.exe", "steelseriesengine.exe", "steelseriesggclient.exe"}

# Use pythonw.exe so the RAM script has no console window
PYTHONW = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
if not os.path.exists(PYTHONW):
    PYTHONW = sys.executable

logging.basicConfig(
    filename=os.path.join(HERE, "sup.log"),
    level=logging.INFO,
    format="%(asctime)s %(message)s",
)

def gg_running():
    for p in psutil.process_iter(["name"]):
        if (p.info["name"] or "").lower() in GG_NAMES:
            return True
    return False

proc = None
logging.info("Watcher started")

while True:
    try:
        running = gg_running()

        if running and (proc is None or proc.poll() is not None):
            proc = subprocess.Popen(
                [PYTHONW, RAM_SCRIPT],
                cwd=HERE,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
            logging.info("GG detected, started RAM monitor (pid %s)", proc.pid)

        elif not running and proc is not None:
            if proc.poll() is None:
                proc.terminate()
            logging.info("GG closed, stopped RAM monitor")
            proc = None

    except Exception as e:
        logging.error("Error: %s", e)

    time.sleep(5)
