"""THE one place for the app's identity. Setup, launchers, icons and main.py
all read it. Change these values (and rename src/myapp/) for a new project.
Kept compatible with Python 3.6+ (setup imports it to explain an old Python)."""

NAME = "MyApp"            # folder <NAME>-<label>, launchers, window class; letters/digits only
VERSION = "v-1-0"         # <NAME>-v-<main>-<n>: bump <n> per release; <main> only when asked
DESCRIPTION = "A portable Python app"   # Linux .desktop Comment
ENTRY = "myapp.app:main"  # "<module>:<function>" called by src/main.py with the argv list
MIN_PYTHON = (3, 9)       # setup refuses older interpreters
NEEDS_TK = True           # setup requires a working Tkinter (GUI app)

# icon: rounded square, ICON_TOP (2 letters/digits) on top, the label's first 2 chars below
ICON_TOP = "MA"
ICON_BG = "#dbe9ff"
ICON_TOP_COLOR = "#1d3f8a"
ICON_BOTTOM_COLOR = "#c2410c"

BUNDLE_PREFIX = "local.portable.myapp"   # macOS CFBundleIdentifier prefix (+ ".<label>")
LINUX_CATEGORIES = "Utility;"            # .desktop Categories=
