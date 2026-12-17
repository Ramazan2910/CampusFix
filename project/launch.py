"""Wait for the local login page before launching the default browser."""

import subprocess, sys, time, webbrowser
from urllib.request import urlopen

url = "http://127.0.0.1:8000/"
server = subprocess.Popen(
    [sys.executable, "manage.py", "runserver", "127.0.0.1:8000", "--noreload"]
)
try:
    for _ in range(100):
        if server.poll() is not None:
            break
        try:
            with urlopen(url, timeout=1) as page:
                if b"CampusFix" in page.read():
                    webbrowser.open(url)
                    break
        except OSError:
            pass
        time.sleep(0.2)
    sys.exit(server.wait())
except KeyboardInterrupt:
    server.terminate()
