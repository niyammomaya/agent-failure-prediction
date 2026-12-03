"""Generate portfolio results graphic from the retained aggregate CSV files."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#334155','text.color':'#17233b','axes.titleweight':'bold','axes.edgecolor':'#cbd5e1','xtick.color':'#475569','ytick.color':'#475569'})
fig, axes = plt.subplots(1,3,figsize=(15,5.1),gridspec_kw={'width_ratios':[1.25,1,1]})
fig.patch.set_facecolor('white')
fixed = pd.read_csv(ROOT/'results/fixed_cohort_metrics.csv')
for model,label,color in [('lightgbm','LightGBM','#4f46e5'),('bag_lr','Bag LR','#0891b2'),('gru','GRU','#94a3b8')]:
    d=fixed[fixed.model.eq(model)].sort_values('checkpoint')
    axes[0].errorbar(d.checkpoint,d.auroc_mean,yerr=d.auroc_std,label=label,color=color,marker='o',markersize=4,linewidth=2,capsize=3)
axes[0].axhline(.5,color='#94a3b8',ls='--',lw=1)
axes[0].set(title='01  |  Predictive discrimination',xlabel='Observed steps',ylabel='AUROC',xticks=[5,10,15,20,30,40],ylim=(.45,.8))
axes[0].legend(frameon=False,fontsize=9,loc='lower right')
p=pd.read_csv(ROOT/'results/early_stop.csv').query("model == 'lightgbm' and policy == 'multi'").sort_values('alpha')
x=np.arange(len(p)); w=.23
for i,(col,label,c) in enumerate([('compute_saved','Character cost saved','#4f46e5'),('failure_catch_rate','Failures caught','#0891b2'),('false_stop_rate','False stops','#e59a33')]):
    bars=axes[1].bar(x+(i-1)*w,100*p[col],w,color=c,label=label)
    axes[1].bar_label(bars,fmt='%.1f',fontsize=8,padding=3)
axes[1].set(title='02  |  Early-stop trade-off',ylabel='Percent',xticks=x,xticklabels=[f'{a:.0%} target' for a in p.alpha],ylim=(0,21))
axes[1].legend(frameon=False,fontsize=8,loc='upper left')
t=pd.read_csv(ROOT/'results/transfer_metrics.csv').query("model == 'lightgbm' and checkpoint == 20").sort_values('auroc_mean')
bars=axes[2].barh(t.held_framework,t.auroc_mean,color=['#94a3b8','#818cf8','#4f46e5']); axes[2].bar_label(bars,fmt='%.3f',padding=4,fontsize=9)
axes[2].axvline(.5,color='#64748b',ls='--',lw=1)
axes[2].set(title='03  |  Held-framework transfer',xlabel='AUROC at step 20',xlim=(0,.76))
for a in axes: a.grid(axis='y' if a!=axes[2] else 'x',alpha=.15); a.set_axisbelow(True)
fig.suptitle('Early failure prediction  /  Offline evaluation',x=.05,y=.98,ha='left',fontsize=18,fontweight='bold')
fig.text(.05,.90,'SWE-bench Verified • Fixed cohort: 2,018 runs • Multi-checkpoint policy: 4,965 runs',fontsize=10,color='#475569')
fig.text(.05,.025,'Fold variability: ±1 SD. Savings are character-count estimates, not measured compute cost. Transfer results use unseen frameworks.',fontsize=9,color='#475569')
fig.subplots_adjust(left=.065,right=.975,top=.79,bottom=.15,wspace=.47)
fig.savefig(ROOT/'assets/results.png',dpi=180,bbox_inches='tight',pad_inches=.2)
fig.savefig(ROOT/'assets/results.svg',bbox_inches='tight',pad_inches=.2)
