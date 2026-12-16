#!/usr/bin/env python3
"""Generate all figures for the five-star experience paper from case-scores.csv.
Run: .venv/bin/python figures.py  (matplotlib required)
Outputs: figures/fig1..fig6 PNG (300 dpi) + PDF vector copies.
"""
import csv, os, statistics
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figures")
os.makedirs(FIG, exist_ok=True)

PRINCIPLES = ["one_feeling","threshold","identity","designed_friction",
              "sensory_coherence","recognition","peak_ending","afterlife"]
LABELS = ["One\nfeeling","Threshold","Identity","Designed\nfriction",
          "Sensory\ncoherence","Recognition","Peak &\nending","Afterlife"]
NAVY, GOLD, TEAL, RUST, GREY = "#1b2a4a", "#c9a227", "#2a7f6f", "#b3502e", "#6b7280"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,
                     "axes.edgecolor":"#444444","axes.labelcolor":NAVY,
                     "text.color":NAVY,"xtick.color":"#333333","ytick.color":"#333333"})

rows = list(csv.DictReader(open(os.path.join(HERE,"case-scores.csv"))))
for r in rows:
    for p in PRINCIPLES: r[p] = int(r[p])
    r["weighted_total_100"] = float(r["weighted_total_100"])
    r["equal_weight_total_100"] = float(r["equal_weight_total_100"])
nonneg = [r for r in rows if r["archetype_primary"] != "Negative"]

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, name + ".png"), dpi=300, bbox_inches="tight")
    fig.savefig(os.path.join(FIG, name + ".pdf"), bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)

# ---------- Fig 1: conceptual model ----------
fig, ax = plt.subplots(figsize=(10, 4.6)); ax.set_xlim(0,10); ax.set_ylim(0,4.6); ax.axis("off")
def box(x,y,w,h,text,fc,ec="white",fs=8.5,tc="white",bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc=fc, ec=ec, lw=1.2))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=fs,color=tc,
            weight="bold" if bold else "normal", linespacing=1.35)
def arrow(x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=13,
                                 color=NAVY,lw=1.4, shrinkA=2, shrinkB=2))
box(0.1,1.15,1.85,2.3,"GATES\n(necessary\nconditions)\n\nsafety · reliability\nhonesty · access\nbeing seen\n\nfail ⇒ cap 64",RUST,fs=8)
box(2.45,2.55,2.5,1.55,"DIFFERENTIATORS — design\none feeling · threshold\nidentity · designed friction",NAVY,fs=8.5)
box(2.45,0.55,2.5,1.55,"DIFFERENTIATORS — delivery\nsensory coherence · recognition\npeak & ending · afterlife",TEAL,fs=8.5)
box(5.45,1.45,1.9,1.7,"THE SENTENCE\n\n“I am looked after /\nchosen / capable /\nbelonging”",GOLD,fs=8.5,tc=NAVY,bold=True)
box(7.85,2.55,2.0,1.55,"BEHAVIOUR\nreturn · referral\nunprompted retelling\ntrust compounding",NAVY,fs=8.5)
box(7.85,0.55,2.0,1.55,"SHADOW / DECAY\nfailure, exclusion,\nmanipulation, decay\nfeed back to gates",GREY,fs=8.5)
arrow(1.98,2.3,2.42,3.1); arrow(1.98,2.3,2.42,1.35)
arrow(4.98,3.1,5.42,2.6); arrow(4.98,1.35,5.42,2.0)
arrow(7.38,2.6,7.82,3.2); arrow(7.38,2.0,7.82,1.35)
ax.annotate("",xy=(1.0,0.32),xytext=(8.8,0.32),
            arrowprops=dict(arrowstyle="-|>",color=RUST,lw=1.2,ls="dashed",
                            connectionstyle="arc3,rad=0.12"))
ax.text(4.9,0.08,"shadow / decay feed back to gates",ha="center",fontsize=7.5,color=RUST,style="italic")
ax.text(5.0,4.42,"Archetypes (Serenity · Desire · Participation · Euphoria · Care · Mastery–Play) = configurations of the differentiators, not firm types",
        ha="center",fontsize=8.5,style="italic",color=GREY)
save(fig,"fig1-conceptual-model")

# ---------- Fig 2: distribution of totals ----------
fig, ax = plt.subplots(figsize=(8.6,4.2))
totals = sorted(r["weighted_total_100"] for r in rows)
for lo,hi,c,lab in [(90,100,"#e8f0e9","90+ five-star territory"),(80,90,"#fdf6e0","80–89"),
                    (65,80,"#f3f4f6","65–79"),(45,65,"#fdeee7","45–64 (gate cap)"),(0,45,"#f9e2e2","<45")]:
    ax.axvspan(lo,hi,color=c,zorder=0)
    ax.text((lo+hi)/2,3.62,lab,ha="center",fontsize=7.5,color=GREY)
rng = np.random.default_rng(7)
for r in rows:
    neg = r["archetype_primary"]=="Negative"
    scrutiny = "scrutiny" in r["gate_status"].lower()
    ax.scatter(r["weighted_total_100"], rng.uniform(0.25,3.1), s=70, zorder=3,
               color=RUST if neg else (GOLD if scrutiny else TEAL),
               edgecolors=NAVY, linewidths=0.6)
for name in ["Fyre Festival","USAA","Disney parks complexity","Hermes","parkrun","Tomorrowland"]:
    r = next(x for x in rows if x["case"]==name)
    ax.annotate(name.replace(" complexity",""),(r["weighted_total_100"],3.18),
                fontsize=7.2,rotation=30,ha="left",va="bottom",color=NAVY)
ax.axvline(64,color=RUST,ls="--",lw=1.2)
ax.text(64,0.05," gate cap = 64",fontsize=7.5,color=RUST,va="bottom")
ax.set_xlim(0,100); ax.set_ylim(0,3.9); ax.set_yticks([])
ax.set_xlabel("Weighted total /100 (analyst-coded; read as tiers, ±3 minimum)")
ax.set_title("Distribution of 26 case totals by tier",fontsize=11,weight="bold",loc="left")
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([0],[0],marker="o",ls="",color=TEAL,label="No gate failure evidenced"),
                   Line2D([0],[0],marker="o",ls="",color=GOLD,label="Gate under scrutiny"),
                   Line2D([0],[0],marker="o",ls="",color=RUST,label="Negative case")],
          fontsize=7.5,loc="lower left",framealpha=0.95)
save(fig,"fig2-total-distribution")

# ---------- Fig 3: principle means with IQR/range (non-negative n=24) ----------
fig, ax = plt.subplots(figsize=(8.6,4.4))
means=[statistics.mean(r[p] for r in nonneg) for p in PRINCIPLES]
q1=[np.percentile([r[p] for r in nonneg],25) for p in PRINCIPLES]
q3=[np.percentile([r[p] for r in nonneg],75) for p in PRINCIPLES]
mins=[min(r[p] for r in nonneg) for p in PRINCIPLES]
maxs=[max(r[p] for r in nonneg) for p in PRINCIPLES]
x=np.arange(8)
ax.bar(x,means,color=TEAL,alpha=0.85,width=0.58,zorder=2,label="Mean (n=24 non-negative)")
ax.errorbar(x,means,yerr=[[max(0,m-a) for m,a in zip(means,q1)],[max(0,b-m) for m,b in zip(means,q3)]],
            fmt="none",ecolor=NAVY,capsize=4,lw=1.4,zorder=3,label="Interquartile range")
for i,(lo,hi) in enumerate(zip(mins,maxs)):
    ax.plot([i,i],[lo,hi],color=GREY,lw=1,ls=":",zorder=1)
    ax.scatter([i,i],[lo,hi],color=GREY,s=14,zorder=3)
for i,m in enumerate(means): ax.text(i,m-0.28,f"{m:.2f}",ha="center",fontsize=8,weight="bold",color="white")
ax.set_xticks(x); ax.set_xticklabels(LABELS,fontsize=8)
ax.set_ylim(0,5.6); ax.set_ylabel("Principle score /5 (analyst-coded)")
ax.set_title("Principle means across 24 non-negative cases (dots = full range)",fontsize=11,weight="bold",loc="left")
ax.legend(fontsize=7.5); ax.grid(axis="y",alpha=0.25)
save(fig,"fig3-principle-means")

# ---------- Fig 4: archetype profile heatmap ----------
archs=["Serenity","Desire","Participation","Euphoria","Care","Mastery-Play","Negative"]
mat=[]; ns=[]
for a in archs:
    grp=[r for r in rows if r["archetype_primary"]==a]; ns.append(len(grp))
    mat.append([statistics.mean(r[p] for r in grp) for p in PRINCIPLES])
fig, ax = plt.subplots(figsize=(8.8,4.4))
im=ax.imshow(mat,cmap="YlGnBu",vmin=0,vmax=5,aspect="auto")
ax.set_xticks(range(8)); ax.set_xticklabels([l.replace("\n"," ") for l in LABELS],fontsize=8,rotation=18,ha="left")
ax.set_yticks(range(len(archs)))
ax.set_yticklabels([f"{a} (n={n})" for a,n in zip(archs,ns)],fontsize=8.5)
for i in range(len(archs)):
    for j in range(8):
        ax.text(j,i,f"{mat[i][j]:.1f}",ha="center",va="center",fontsize=8.5,
                color="white" if mat[i][j]>3.4 else NAVY,weight="bold")
ax.set_title("Archetype profiles: mean principle score by primary archetype (descriptive, small n)",
             fontsize=11,weight="bold",loc="left")
cb=fig.colorbar(im,ax=ax,shrink=0.9); cb.set_label("Mean score /5",fontsize=8)
save(fig,"fig4-archetype-profiles")

# ---------- Fig 5: weighted vs equal weights ----------
fig, ax = plt.subplots(figsize=(6.8,5.2))
xs=[r["weighted_total_100"] for r in rows]; ys=[r["equal_weight_total_100"] for r in rows]
ax.fill_between([0,100],[ -3,97],[3,103],color="#eef2f7",label="±3 tier band")
ax.plot([0,100],[0,100],color=NAVY,lw=1.2,label="Equality")
for r in rows:
    neg=r["archetype_primary"]=="Negative"
    ax.scatter(r["weighted_total_100"],r["equal_weight_total_100"],s=62,
               color=RUST if neg else TEAL,edgecolors=NAVY,linewidths=0.6,zorder=3)
    label_offsets={"Fyre Festival":(5,4),"USAA":(-28,-11),"Don Don Donki":(5,5),
                   "Disney parks complexity":(5,-11),"7-Eleven Japan":(5,4),
                   "AMAN":(5,4),"Patagonia":(5,-10)}
    if r["case"] in label_offsets:
        ax.annotate(r["case"].replace(" complexity",""),(r["weighted_total_100"],r["equal_weight_total_100"]),
                    fontsize=6.8,xytext=label_offsets[r["case"]],textcoords="offset points")
ax.set_xlim(0,100); ax.set_ylim(0,100); ax.set_aspect("equal")
ax.set_xlabel("Weighted total /100 (15/10/15/15/10/10/15/10)")
ax.set_ylabel("Equal-weight total /100")
ax.set_title("Sensitivity: weighted vs equal-weight totals (n=26, max change 1.5)",
             fontsize=11,weight="bold",loc="left")
ax.legend(fontsize=7.5,loc="upper left"); ax.grid(alpha=0.25)
save(fig,"fig5-weight-sensitivity")

# ---------- Fig 6: ecommerce journey map ----------
stages=[("Discover /\nland","THRESHOLD\none feeling in\n5 seconds",NAVY),
        ("Browse /\ncompare","IDENTITY +\nCOHERENCE\ncurated, not\nendless",TEAL),
        ("Product\npage","RECOGNITION\nof the problem;\nhonest proof",TEAL),
        ("Cart &\ncheckout","FRICTION AUDIT\nremove humiliation,\nkeep meaning",RUST),
        ("Pay &\nconfirm","PEAK & ENDING\nrelief designed,\nnot a receipt",GOLD),
        ("Delivery /\nunbox","THRESHOLD 2\nthe box is the\ndoor",NAVY),
        ("Use, return,\nrecover","AFTERLIFE\nritual, community,\ngraceful recovery",TEAL)]
fig, ax = plt.subplots(figsize=(10.5,3.9)); ax.set_xlim(0,10.5); ax.set_ylim(0,3.9); ax.axis("off")
ax.add_patch(FancyBboxPatch((0.05,3.25),10.4,0.55,boxstyle="round,pad=0.03,rounding_size=0.1",fc=RUST,ec="none"))
ax.text(5.25,3.52,"GATES AT EVERY STAGE — safety · reliability · honesty · access · being seen  (fail any gate ⇒ cap 64)",
        ha="center",va="center",color="white",fontsize=9,weight="bold")
w=1.36
for i,(stage,note,c) in enumerate(stages):
    x=0.12+i*(w+0.13)
    tc=NAVY if c==GOLD else "white"
    box(x,1.75,w,1.25,stage,c,fs=9,tc=tc,bold=True)
    box(x,0.25,w,1.32,note,"#eef2f7",ec=c,fs=7.3,tc=NAVY)
    if i<6: arrow(x+w+0.01,2.35,x+w+0.12,2.35)
ax.text(5.25,0.02,"Sentence test at exit: “I am someone who chose well / was looked after / belongs here” — then behaviour: return, referral, retelling.",
        ha="center",fontsize=8.5,style="italic",color=GREY)
save(fig,"fig6-ecommerce-journey")
print("done", len(rows), "cases;", len(nonneg), "non-negative")
