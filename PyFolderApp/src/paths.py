"""Every path the app uses, resolved relative to the main folder (never the CWD).

<main>/src     code, vendored libraries, assets   (never written at runtime)
<main>/states  config, settings, data, log, tmp   (written by the app / setup)
"""
import json
import sys
from pathlib import Path

from appinfo import NAME

SRC_DIR = Path(__file__).resolve().parent
ROOT = SRC_DIR.parent
VENDOR_DIR = SRC_DIR / "vendor"
ASSETS_DIR = SRC_DIR / "assets"
STATES_DIR = ROOT / "states"
EMB_DIR = ROOT / "pythonemb"
EMBX_DIR = ROOT / "pyembx"     # python-build-standalone (has Tkinter); setup can download it
CONFIG_FILE = STATES_DIR / "config.json"     # written by setup: python, mode, label
SETTINGS_FILE = STATES_DIR / "settings.json"
LOG_FILE = STATES_DIR / "app.log"
TMP_DIR = STATES_DIR / "tmp"
ICONS_DIR = STATES_DIR / "icons"   # icons made by setup for this copy's label

IS_WIN = sys.platform.startswith("win")
IS_MAC = sys.platform == "darwin"
IS_LINUX = not (IS_WIN or IS_MAC)


def _config():
    try:
        with open(str(CONFIG_FILE), encoding="utf-8") as f:
            cfg = json.load(f)
        return cfg if isinstance(cfg, dict) else {}
    except (OSError, ValueError):
        return {}


def label():
    """This copy's label (chosen in setup; several labelled copies can coexist)."""
    lab = _config().get("label")
    return lab if isinstance(lab, str) and lab else "00"


def wm_class():
    """Per-copy window class / title: "<NAME>-<label>"."""
    return "%s-%s" % (NAME, "".join(c for c in label() if c.isalnum() or c in "-_") or "00")


def icon_dir():
    return ICONS_DIR if (ICONS_DIR / "icon-64.png").is_file() else ASSETS_DIR


def ensure_dir(path):
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    return path
