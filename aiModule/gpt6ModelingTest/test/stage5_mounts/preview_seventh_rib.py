import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H=Path(__file__).resolve().parent;r=json.loads((H/'work/seventh_rib_comparison.json').read_text())
fig,axes=plt.subplots(2,1,figsize=(14,7))
for ax in axes:
    for name,color in [('support','#cccccc'),('reference','#222222'),('model','#0066bb')]:
        for k,line in enumerate(r[name]):ax.plot([p[0] for p in line],[p[1] for p in line],color=color,linewidth=.7,label=name if k==0 else None)
    ax.set_aspect('equal');ax.grid();ax.legend();ax.set_xlabel('X / mm');ax.set_ylabel('Y / mm')
axes[0].set_title('Seventh transverse rib: reference, model and local support shell')
axes[1].set_xlim(30,140);axes[1].set_ylim(12,30);axes[1].set_title('Root detail')
fig.tight_layout();fig.savefig(H/'seventh_rib_comparison.png',dpi=140)
