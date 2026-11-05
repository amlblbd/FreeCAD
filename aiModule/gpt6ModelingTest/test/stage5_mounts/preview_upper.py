import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H=Path(__file__).resolve().parent
r=json.loads((H/'work/upper_comparison.json').read_text())
fig,axes=plt.subplots(1,3,figsize=(15,5))
for ax,(i,j),title in zip(axes,[(0,2),(0,1),(1,2)],['Front X/Z','Plan X/Y','Side Y/Z']):
    for name,color in [('reference','#aaaaaa'),('model','#0066bb')]:
        for k,line in enumerate(r[name]):ax.plot([p[i] for p in line],[p[j] for p in line],color=color,linewidth=.65,label=({'reference':'Reference front only','model':'Rebuilt seat'}[name] if k==0 else None))
    ax.set_aspect('equal');ax.set_title(title);ax.grid(True);ax.legend(fontsize=8)
fig.tight_layout();fig.savefig(H/'upper_mount_comparison.png',dpi=140)
