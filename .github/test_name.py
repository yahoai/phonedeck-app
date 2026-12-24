"""Check that a name with a curly quote and Korean letters survives the installer and the API."""
import json
import sys
import urllib.request

WANT = "Jane\u2019s \ub178\ud2b8\ubd81"
with urllib.request.urlopen("http://127.0.0.1:8787/api/info", timeout=5) as r:
    name = json.load(r)["name"]
print(ascii(name))
sys.exit(name != WANT)
