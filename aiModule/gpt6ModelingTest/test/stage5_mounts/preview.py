"""Generate orthographic reference comparison with the workspace plotting Python."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H=Path(__file__).resolve().parent;W=H/'work'
reference=json.loads((W/'typical_reference.json').read_text())['lines']
model=json.loads((W/'typical_model_lines.json').read_text())
fig,axes=plt.subplots(1,3,figsize=(15,5))
for ax,(i,j),title in zip(axes,[(0,2),(0,1),(1,2)],['Front X/Z','Plan X/Y','Side Y/Z']):
    for lines,color,label in [(reference,'#aaaaaa','Reference'),(model,'#0066bb','Parametric mount')]:
        for k,line in enumerate(lines):ax.plot([v[i] for v in line],[v[j] for v in line],linewidth=.65,color=color,label=label if k==0 else None)
    ax.set_aspect('equal');ax.set_title(title);ax.grid(True);ax.legend(fontsize=8)
fig.tight_layout();fig.savefig(H/'typical_mount_comparison.png',dpi=140)
