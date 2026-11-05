"""Render measured section curves; requires matplotlib, no CAD kernel."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

here=Path(__file__).resolve().parent
ref=json.loads((here/'work/probe.json').read_text())
after=json.loads((here/'work/inspect_geometry.json').read_text())
sections={r['z']:r for r in after['sections']}
rows=[r for r in ref['sections'] if r['z'] in (42,44,46,50)]
fig,axes=plt.subplots(len(rows),2,figsize=(10,12),squeeze=False)
for k,row in enumerate(rows):
    row['candidate']=sections[row['z']]['candidate']
    for side,ax in enumerate(axes[k]):
        for key,color,width,style in [('reference','black',1.5,'-'),('outer','tomato',.8,'--'),('inner','tomato',.8,'--'),('candidate','green',1.,'-')]:
            for j,edge in enumerate(row[key]):
                label=key if j==0 and key!='inner' else None
                if label=='outer':label='previous outer/inner'
                ax.plot([v[0] for v in edge],[v[1] for v in edge],color=color,lw=width,ls=style,label=label)
        ax.set_xlim((-228,-190) if side==0 else (190,228));ax.set_ylim(-35,30)
        ax.set_aspect('equal');ax.grid(alpha=.4);ax.set_title(('Left' if side==0 else 'Right')+f" Z={row['z']} mm")
        if k==0:ax.legend(fontsize=7,loc='upper right')
fig.tight_layout();fig.savefig(here/'transition_sections.png',dpi=160)
