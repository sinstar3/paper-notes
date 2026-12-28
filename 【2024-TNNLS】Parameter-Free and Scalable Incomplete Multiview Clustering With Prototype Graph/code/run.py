"""Run local PSIMVC-PG reproduction; requires MATLAB setup described in README."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).parent / 'code/scripts/pg/reproduce_psimvc_pg.py'), run_name='__main__')
