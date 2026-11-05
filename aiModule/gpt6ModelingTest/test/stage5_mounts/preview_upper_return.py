import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
H=Path(__file__).resolve().parent
r=json.loads((H/'work/upper_return_fit.json').read_text())
old=json.loads((H/'work/upper_return_sections.json').read_text())
fig,axes=plt.subplots(1,5,figsize=(16,5))
for k,(ax,sec) in enumerate(zip(axes,r['sections'])):
    for name,color,style,edges in [('Reference','#666666','-',old['reference'][k]['edges']),('Before','#cc7777',':',old['model'][k]['edges']),('After','#0066bb','-',sec['model'])]:
        for j,e in enumerate(edges):ax.plot(*zip(*e),color=color,linestyle=style,linewidth=1,label=name if j==0 else None)
    ax.set_xlim(65,72);ax.set_ylim(-10,-5);ax.set_aspect('equal');ax.grid();ax.set_title('Z = %.2f mm'%sec['z']);ax.set_xlabel('X / mm');ax.legend(fontsize=7)
axes[0].set_ylabel('Y / mm');fig.tight_layout();fig.savefig(H/'upper_return_sections.png',dpi=140)
