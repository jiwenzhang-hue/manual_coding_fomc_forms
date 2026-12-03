"""Keep the existing Streamlit deployment entry point."""
# helps streamlit find the app even though it has moved into a subfolder
from pathlib import Path
from runpy import run_path
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root))
    run_path(str(root / 'labor/labor statements app' / 'laborstatementapp.py'), run_name="__main__")
