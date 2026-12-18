"""Demo for Astronomy Tui Dashboard."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import astronomy_dashboard

print("Astronomy Tui Dashboard", "v" + astronomy_dashboard.__version__)
print("modules:", [m for m in dir(astronomy_dashboard) if not m.startswith('_')])
