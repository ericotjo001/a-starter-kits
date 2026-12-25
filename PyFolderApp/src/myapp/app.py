"""Sample program: replace with the real one. Shows how to use the label,
the icon, the per-copy window class and states/ for data."""
import json
import tkinter as tk
from tkinter import ttk

import appinfo
import paths
import taskbar


def load_settings():
    try:
        with open(str(paths.SETTINGS_FILE), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_settings(data):
    paths.ensure_dir(paths.STATES_DIR)
    with open(str(paths.SETTINGS_FILE), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def main(argv):
    root = tk.Tk(className=paths.wm_class())   # Linux StartupWMClass / dock grouping
    root.title(paths.wm_class())
    try:
        root._icon = tk.PhotoImage(file=str(paths.icon_dir() / "icon-64.png"))
        root.iconphoto(True, root._icon)
    except tk.TclError:
        pass
    taskbar.apply_identity(root)
    settings = load_settings()
    settings["runs"] = settings.get("runs", 0) + 1
    save_settings(settings)
    frm = ttk.Frame(root, padding=24)
    frm.pack(fill="both", expand=True)
    ttk.Label(frm, text="%s %s" % (appinfo.NAME, appinfo.VERSION),
              font=("TkDefaultFont", 16, "bold")).pack(anchor="w")
    ttk.Label(frm, text="Label: %s   ·   started %d time(s)\nData folder: %s"
              % (paths.label(), settings["runs"], paths.STATES_DIR), justify="left"
              ).pack(anchor="w", pady=(8, 16))
    ttk.Button(frm, text="Close", command=root.destroy).pack(anchor="e")
    root.mainloop()
