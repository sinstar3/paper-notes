"""Run this directory's IMVTSC-MVI reproduction."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).parent / "code/scripts/baselines/reproduce_imvtsc_tcimc.py"), run_name="__main__")
