"""Run each independently authored synthetic demonstration."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
if __name__ == "__main__":
    for demo in sorted((ROOT/"projects").glob("*/demo.py")):
        print()
        print(f"=== {demo.parent.name} ===", flush=True)
        subprocess.run([sys.executable, str(demo)], cwd=ROOT, check=True)
