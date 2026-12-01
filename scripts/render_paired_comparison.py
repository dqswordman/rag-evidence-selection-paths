"""Render the paired estimates from the study's archived table. Requires Matplotlib."""
import csv
import re
from io import StringIO
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
ROOT = Path(__file__).resolve().parents[1]
with (ROOT/'reference/budget_search_539.csv').open(encoding='utf-8-sig',newline='') as stream:
    rows = list(csv.DictReader(stream))
points = []
for row in rows:
    effect = row['label']
    points.append((row['model'].capitalize() + ' · ' + effect, float(row['mean']), float(row['ci_low']), float(row['ci_high']), int(effect == 'Same-size search')))
if not points:
    raise ValueError("No matching recorded comparisons")
plt.rcParams.update({"font.family":"DejaVu Sans","svg.fonttype":"none","svg.hashsalt":"paired-comparisons","font.size":12})
colors = ["#12675e","#934821"]
fig, ax = plt.subplots(figsize=(8.4, 2.25 + .47*len(points)), layout=None)
fig.patch.set_facecolor("#ffffff")
fig.subplots_adjust(left=.35,right=.81,top=.79,bottom=.24)
ax.axvline(0,color="#63766f",linewidth=1,linestyle=(0,(3,3)),zorder=1)
for i,(label,mean,low,high,kind) in enumerate(points):
    color=colors[kind]
    ax.plot([low,high],[i,i],color=color,linewidth=2.1,solid_capstyle="round")
    ax.plot([low,high],[i,i],linestyle="none",marker="|",markersize=7,color=color)
    ax.plot(mean,i,marker=("o","D")[kind],markersize=6,color=color)
    ax.text(1.045,i,'{:+.2f}'.format(mean),transform=ax.get_yaxis_transform(),va="center",fontsize=12,color=color)
ax.set_yticks(range(len(points)),labels=[p[0] for p in points])
ax.set_ylim(len(points)-.45,-.55)
ax.xaxis.set_major_locator(MaxNLocator(5))
ax.grid(axis="x",color="#dee5df",linewidth=.6)
ax.set_axisbelow(True)
ax.tick_params(axis="y",length=0,pad=9)
ax.tick_params(axis="x",colors="#40564e",labelsize=10)
for side in ["top","right","left"]: ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color("#8c9d94")
ax.set_xlabel('Change in token F1 (points)',fontsize=11,labelpad=8,color="#223f36")
fig.text(.055,.91,'Passage budget and search',fontsize=17,weight="bold",color="#193b30")
output_dir=ROOT/'figures'
output_dir.mkdir(exist_ok=True,parents=True)
svg = StringIO()
fig.savefig(svg,format="svg",facecolor="white",metadata={"Date":None})
svg_text = "\n".join(line.rstrip() for line in svg.getvalue().splitlines()) + "\n"
(output_dir/"paired-comparison.svg").write_bytes(svg_text.encode("utf-8"))
fig.savefig(output_dir/"paired-comparison.png",dpi=170,facecolor="white")
plt.close(fig)
