"""Extract Factory's forks into the flat host files the recompiled runtime uses."""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "centris"))
from centris.formats import archive


def clean(part):
    return re.sub(r'[<>:"/\|?*\x00-\x1f]', "_", part)


def sidecar(rel, suffix):
    folder, _, leaf = rel.rpartition("/")
    name = "." + leaf + suffix
    return f"{folder}/{name}" if folder else name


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
        out["files"][rel] = mf.data or b""
        if mf.rsrc:
            out["files"][sidecar(rel, ".rsrc")] = mf.rsrc
        finder = bytes(mf.type[:4]).ljust(4, b"?") + bytes(mf.creator[:4]).ljust(4, b"?")
        out["files"][sidecar(rel, ".macfinder")] = finder + bytes(24)
    return out
