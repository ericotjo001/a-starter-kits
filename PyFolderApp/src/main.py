"""Entry point: python src/main.py [args...]. Started by the launchers setup made."""
import sys
import traceback
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
for _p in (str(SRC), str(SRC / "vendor")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import appinfo  # noqa: E402


def _fatal(msg):
    try:
        (ROOT / "states").mkdir(exist_ok=True)
        with open(str(ROOT / "states" / "app.log"), "a", encoding="utf-8") as f:
            f.write(msg + "\n")
    except OSError:
        pass
    if sys.stderr is not None:   # None under pythonw.exe
        sys.stderr.write(msg + "\n")
    try:
        import tkinter
        from tkinter import messagebox
        r = tkinter.Tk()
        r.withdraw()
        messagebox.showerror(appinfo.NAME, msg[-2000:])
        r.destroy()
    except Exception:
        pass
    sys.exit(1)


def main():
    if sys.version_info[:2] < tuple(appinfo.MIN_PYTHON):
        _fatal("%s needs Python %d.%d or newer (this is %s). Re-run setup."
               % ((appinfo.NAME,) + tuple(appinfo.MIN_PYTHON) + (sys.version.split()[0],)))
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass
        try:   # own taskbar identity (icon, pinning, grouping) per labelled copy
            import winshell
            import paths
            winshell.set_process_app_id(winshell.app_id(paths.wm_class()))
        except Exception:
            pass
    mod, func = appinfo.ENTRY.split(":")
    import importlib
    getattr(importlib.import_module(mod), func)(
        [a for a in sys.argv[1:] if not a.startswith("-psn_")])   # macOS Finder arg


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except BaseException:
        _fatal("%s crashed:\n%s" % (appinfo.NAME, traceback.format_exc()))
