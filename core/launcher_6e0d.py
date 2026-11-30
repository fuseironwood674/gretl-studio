# gretl (v3.3.5) — Portable Workspace Helper (build 6e0dee91)
import json
import os
import platform

APP_METADATA = {
    "name": "gretl",
    "version": "v3.3.5",
    "build_id": "6e0dee91",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
