import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p=Path(__file__).resolve().parent/'work'
data=json.loads((p/'probe.json').read_text())
rows=[r for r in data['sections'] if r['z'] in (40,42,44,46,50,55)]
fig,axes=plt.subplots(len(rows),2,figsize=(10,3*len(rows)),squeeze=False)
for k,row in enumerate(rows):
    for side,ax in enumerate(axes[k]):
        for key,color in [('reference','black'),('outer','red'),('inner','royalblue')]:
            for j,edge in enumerate(row[key]):
                ax.plot([v[0] for v in edge],[v[1] for v in edge],color=color,lw=1,label=key if j==0 else None)
        ax.set_xlim((-228,-190) if side==0 else (190,228));ax.set_ylim(-35,35)
        ax.set_aspect('equal');ax.grid();ax.set_title(('Left' if side==0 else 'Right')+f" Z={row['z']} mm")
        if k==0:ax.legend(fontsize=7)
fig.tight_layout();fig.savefig(p/'sections.png',dpi=130)
