# tests/conftest.py
import sys
from pathlib import Path

# Add project root to sys.path (so sibling packages like 'utils' and 'pages' can be imported)
project_root = Path(__file__).resolve().parents[1]  # two levels up: tests/ -> project root
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))
