"""Evaluate results produced by this directory's DAIMC MATLAB runner."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).parent / "code/scripts/baselines/evaluate_daimc_seeded.py"), run_name="__main__")
