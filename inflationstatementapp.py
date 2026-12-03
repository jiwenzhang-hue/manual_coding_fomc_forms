"""Keep the existing Streamlit deployment entry point."""
# streamlit finds app entry point for inflation statements after it's been moved
from pathlib import Path
from runpy import run_path
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root))
    run_path(str(root / 'inflation/statements.app' / 'inflationstatementapp.py'), run_name="__main__")
