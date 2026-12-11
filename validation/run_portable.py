"""Execute notebook code cells in sequence outside Jupyter, using the installed environment.

Usage from repository root: python validation/run_portable.py
Optionally set MSC520_DATA_DIR and MSC520_OUTPUT_DIR before running.
The original notebook and results are never overwritten by this runner.
"""
import json, os, time
from pathlib import Path
from IPython.display import display
root=Path(__file__).resolve().parents[1]
os.environ.setdefault('MSC520_DATA_DIR', str(root/'data'))
os.environ.setdefault('MSC520_OUTPUT_DIR', str(root/'generated_outputs'))
os.environ.setdefault('MPLBACKEND', 'Agg')
output=Path(os.environ['MSC520_OUTPUT_DIR']).resolve()
if output==root or output==root/'results' or root/'results' in output.parents:
    raise ValueError('Choose a separate generated output directory; preserve the frozen Kaggle artifacts.')
notebook=json.loads((root/'notebooks/msc520_student_performance.ipynb').read_text(encoding='utf-8'))
context={'display':display,'__name__':'__main__'}
start=time.time()
count=0
for i,cell in enumerate(notebook['cells']):
    if cell['cell_type']=='code':
        print(f'RUN CELL {i}',flush=True)
        exec(compile(''.join(cell['source']),f'cell_{i}','exec'),context,context)
        print(f'PASS CELL {i}',flush=True)
        count+=1
print(f'PASS: {count} code cells executed in {time.time()-start:.1f}s.',flush=True)
