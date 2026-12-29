"""Abre o navegador somente quando a aplicação estiver pronta."""
import sys
import threading
import time
import webbrowser
from pathlib import Path
from urllib.request import urlopen

import uvicorn

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.config import PORT


def open_browser(server):
    url = f"http://127.0.0.1:{PORT}/"
    while not server.started and not server.should_exit:
        time.sleep(0.2)
    if server.started:
        with urlopen(url, timeout=10) as response:
            if response.status == 200:
                webbrowser.open(url)


if __name__ == "__main__":
    server = uvicorn.Server(uvicorn.Config("backend.main:app", host="127.0.0.1", port=PORT))
    threading.Thread(target=open_browser, args=(server,), daemon=True).start()
    server.run()
