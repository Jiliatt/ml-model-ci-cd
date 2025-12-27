#!/usr/bin/env python3
import sys
import requests
import os

version = sys.argv[1]
url = f"https://web.share.local/model-{version}.bin"

print(f"Downloading model {version}...")
r = requests.get(url, stream=True)
with open("model.bin", "wb") as f:
    for chunk in r.iter_content(8192):
        f.write(chunk)

print(f"Model downloaded: {os.path.getsize('model.bin')} bytes")

