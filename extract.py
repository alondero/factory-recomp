"""Extract Factory's forks into the flat host files the recompiled runtime uses."""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "centris"))
from centris.formats import archive  # noqa: E402


def clean(part):
    return re.sub(r'[<>:"/\|?*\x00-\x1f]', "_", part)


def extract(source_path):
    files = archive.unpack(source_path)
    app = archive.find_app(files, "Factory 1.3:Factory 1.3")
    out = {"rsrc": app.rsrc, "files": {}}
    for mf in files:
        if mf is app:
            continue
        parts = mf.path.split(":")
        if parts and parts[0] == "Factory 1.3":
            parts = parts[1:]
        if not parts or parts[0] == "Documentation":
            continue
        rel = "/".join(clean(p) for p in parts)
        content = mf.data if mf.data else mf.rsrc
        out["files"][rel] = content
    return out
