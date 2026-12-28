"""Run this directory's GSRIMC preparation or evaluation command."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).parent / "code/scripts/baselines/reproduce_gsr_aglsr.py"), run_name="__main__")
