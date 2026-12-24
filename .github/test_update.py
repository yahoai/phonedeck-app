"""Update an installed PhoneDeck to a fake newer version, then to one that can't start, and check it recovers.

Usage: python test_update.py <install folder>. The fake versions are served from this computer.
"""
import functools
import hashlib
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import zipfile

HOME = sys.argv[1]
AGENT, WEB = os.path.join(HOME, "agent"), os.path.join(HOME, "web", "dist")
API = "http://127.0.0.1:8787/api"


def info():
    try:
        with urllib.request.urlopen(API + "/info", timeout=5) as r:
            return json.load(r)["release"]
    except OSError:
        return None


def wait(what, ok, seconds=120):
    end = time.time() + seconds
    while time.time() < end:
        now = info()
        if now and ok(now):
            print("ok:", what, now, flush=True)
            return
        time.sleep(1)
    sys.exit(f"FAILED: {what}, last answer: {info()}")


def pack(folder, target, change):
    with zipfile.ZipFile(target, "w") as z:
        for name in os.listdir(folder):
            path = os.path.join(folder, name)
            if os.path.isfile(path) and not name.startswith((".", "update-", "release-source")) and not name.endswith(".log"):
                with open(path, "rb") as f:
                    z.writestr(name, change(name, f.read()))
    with open(target, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def offer(root, version, broken):
    def agent(name, data):
        if name == "release-version.txt":
            return version.encode()
        if name == "server.py" and broken:
            assert b"        stats.warm_up()" in data
            return data.replace(b"        stats.warm_up()", b"        raise RuntimeError('broken on purpose')")
        return data

    def web(name, data):
        return data + f"/* {version} */".encode() if name == "style.css" else data

    hashes = {"agent": pack(AGENT, os.path.join(root, "agent.zip"), agent), "web": pack(WEB, os.path.join(root, "web.zip"), web)}
    with open(os.path.join(root, "release.json"), "w") as f:
        json.dump({"version": version, **hashes, "history": [{"version": version, "notes": ["Test"]}]}, f)


def press_update():
    urllib.request.urlopen(urllib.request.Request(API + "/update", data=b"", method="POST"), timeout=5).read()


def style_ends(text):
    with open(os.path.join(WEB, "style.css"), encoding="utf-8") as f:
        assert f.read().endswith(text), "screen files are from the wrong version"


def processes():
    if os.name == "nt":
        cmd = ["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_Process | Where-Object "
               "{ $_.Name -like 'python*' -and $_.CommandLine -like '*PhoneDeck*server.py*' } | "
               "ForEach-Object { \"$($_.ProcessId) $($_.ParentProcessId) $($_.CommandLine)\" }) -join \"`n\""]
    else:
        cmd = ["pgrep", "-fl", ".phonedeck/agent/server.py"]
    print(subprocess.run(cmd, capture_output=True, text=True).stdout, flush=True)


def main():
    root = tempfile.mkdtemp()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 8790), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with open(os.path.join(AGENT, "release-source.txt"), "w") as f:
        f.write("http://127.0.0.1:8790")

    offer(root, "9.0.0", broken=False)
    press_update()
    wait("updated", lambda r: r["version"] == "9.0.0" and r["state"] == "idle")
    style_ends("/* 9.0.0 */")
    processes()

    offer(root, "9.1.0", broken=True)
    press_update()
    wait("rolled back", lambda r: r["version"] == "9.0.0" and "9.1.0" in r["error"])
    style_ends("/* 9.0.0 */")
    processes()


if __name__ == "__main__":
    main()
