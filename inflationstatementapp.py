"""Streamlit deployment launcher for inflation statements."""
from pathlib import Path
from runpy import run_path
import sys

if __name__ == "__main__":
    form_dir = Path(__file__).resolve().parent / "forms" / "inflation_statements"
    sys.path.insert(0, str(form_dir))
    run_path(str(form_dir / "app.py"), run_name="__main__")
