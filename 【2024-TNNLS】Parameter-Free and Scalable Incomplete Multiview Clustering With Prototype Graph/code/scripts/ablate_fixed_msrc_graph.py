"""Compatibility entry; edit scripts/completion/ablate_fixed_msrc_graph.py."""
from pathlib import Path as _Path
import sys as _sys
_root = _Path(__file__).resolve().parents[1]
_sys.path.insert(0, str(_root))
__file__ = str(_root / 'scripts/completion/ablate_fixed_msrc_graph.py')
exec(compile(_Path(__file__).read_text(encoding="utf-8"), __file__, "exec"), globals())
