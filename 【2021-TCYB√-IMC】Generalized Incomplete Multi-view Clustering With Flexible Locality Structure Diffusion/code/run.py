"""Run this directory's GIMC-FLSD preparation or evaluation command."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).parent / "code/scripts/baselines/reproduce_gimc_lsimvc_pimvc.py"), run_name="__main__")
