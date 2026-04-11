import sys
from pathlib import Path

# Allow importing modules from src/ when running tests from repo root.
SRC_PATH = Path(__file__).resolve().parents[1] / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))
