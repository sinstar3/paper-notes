"""Run the local GHICMC migration comparison."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).parent / 'code/demo/baselines/Demo_MSRC_GHICMC_Compare.py'), run_name='__main__')
