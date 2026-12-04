from pathlib import Path
from .config import TASK_DIRS

def discover(root:Path):
    # Supports either root/SQT01... (one physical replicate) or root/run1/SQT01... (multiple replicates).
    direct={sqt:root/name for sqt,name in TASK_DIRS.items()}
    if all(p.is_dir() for p in direct.values()): return {'1':direct}
    runs={}
    for rd in sorted(p for p in root.iterdir() if p.is_dir() and p.name.lower().startswith('run')):
        mapping={sqt:rd/name for sqt,name in TASK_DIRS.items()}
        if all(p.is_dir() for p in mapping.values()): runs[rd.name.lower().removeprefix('run') or rd.name]=mapping
    if not runs: raise RuntimeError('Could not discover a complete SQT task set')
    return runs
