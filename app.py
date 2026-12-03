"""Launch the inflation minutes form from its deployed entry point."""

import runpy
import sys
from pathlib import Path

minutes_dir = Path(__file__).resolve().parent / "inflation" / "minutes.app"
sys.path.insert(0, str(minutes_dir))
runpy.run_path(str(minutes_dir / "app.py"), run_name="__main__")
