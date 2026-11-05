"""Render actual BREP section edges, including every computed edge."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
reference=json.loads((HERE/'work/probe.json').read_text())
candidate=json.loads((HERE/'work/section_preview.json').read_text())
sections={r['z']:r for r in candidate['sections']}
rows=[r for r in reference['sections'] if r['z'] in sections]
fig,axes=plt.subplots(len(rows),2,figsize=(10,12),squeeze=False)
for k,row in enumerate(rows):
    row['candidate']=sections[row['z']]['candidate']
    for side,ax in enumerate(axes[k]):
        for key,color,width,style,label in [('reference','#222222',1.5,'-','Reference'),('outer','#d96c47',.8,'--','Previous outer/inner'),('inner','#d96c47',.8,'--',None),('candidate','#00866a',1.1,'-','Repaired')]:
            for j,edge in enumerate(row[key]):
                ax.plot([v[0] for v in edge],[v[1] for v in edge],color=color,lw=width,ls=style,label=label if j==0 else None)
        ax.set_xlim((-228,-190) if side==0 else (190,228));ax.set_ylim(-35,30)
        ax.set_aspect('equal');ax.grid(alpha=.3)
        ax.set_title(('Left' if side==0 else 'Right')+f"  Z = {row['z']:g} mm")
        if side==0:ax.set_ylabel('Y / mm')
        if k==len(rows)-1:ax.set_xlabel('X / mm')
        if k==0:ax.legend(fontsize=7,loc='upper right')
fig.tight_layout();fig.savefig(HERE/'transition_sections.png',dpi=160)
print(HERE/'transition_sections.png')
