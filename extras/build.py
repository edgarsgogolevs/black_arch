"""Regenerate every app's colors from palette.py. Then run: omarchy theme refresh"""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
for script in ("zed/gen.py", "scripts/warm_terminals.py", "scripts/apps.py"):
    subprocess.run([sys.executable, str(here / script)], check=True)
