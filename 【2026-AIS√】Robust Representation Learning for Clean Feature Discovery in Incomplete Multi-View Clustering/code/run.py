"""Run this directory's self-contained RIMVC reproduction."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).parent / "code/scripts/baselines/reproduce_rimvc.py"), run_name="__main__")
