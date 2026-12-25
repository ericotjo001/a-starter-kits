"""Windows taskbar identity for a top-level Tk window (see winshell.py):
a pinned window keeps the app icon and shares the button with <NAME>-<label>.lnk.
Call apply_identity(toplevel) for every top-level window. No-op elsewhere."""
import sys
from pathlib import Path

from paths import IS_WIN, SRC_DIR, icon_dir, wm_class


def apply_identity(top):
    if not IS_WIN:
        return
    import winshell
    state = {"hwnd": None}

    def apply(event=None):
        if event is not None and event.widget is not top:
            return
        try:
            hwnd = int(top.wm_frame(), 16)
            if not hwnd or hwnd == state["hwnd"]:
                return
            exe = Path(sys.executable)
            pyw = exe.with_name("pythonw.exe")
            exe = pyw if pyw.exists() else exe
            winshell.set_window_identity(
                hwnd, winshell.app_id(wm_class()), '"%s" "%s"' % (exe, SRC_DIR / "main.py"),
                wm_class(), "%s,0" % (icon_dir() / "app.ico"))
            state["hwnd"] = hwnd
        except Exception:
            pass
    top.bind("<Map>", apply, add="+")   # the frame HWND exists once mapped
    top.after(500, apply)
