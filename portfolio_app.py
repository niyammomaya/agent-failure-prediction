"""Explore the published aggregate research results without raw traces or models."""
from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title='Agent failure prediction',layout='wide')
st.title('Doomed in the First Steps?')
st.caption('Rutgers Massive Data Mining · Fall 2026 · Aggregate results explorer')
st.write('Can observed action prefixes predict coding-agent failure early enough to avoid unnecessary work?')
fixed = pd.read_csv(ROOT/'results/fixed_cohort_metrics.csv')
policy = pd.read_csv(ROOT/'results/early_stop.csv').query("model == 'lightgbm' and policy == 'multi'")
transfer = pd.read_csv(ROOT/'results/transfer_metrics.csv').query("model == 'lightgbm'")
alpha = st.radio('False-stop target (alpha)', sorted(policy.alpha.unique()), format_func=lambda x:f'{x:.0%}',index=1,horizontal=True)
r = policy.loc[policy.alpha.eq(alpha)].iloc[0]
c=st.columns(4)
step40 = fixed.loc[fixed.model.eq('lightgbm') & fixed.checkpoint.eq(40), 'auroc_mean'].iloc[0]
c[0].metric('Step 40 AUROC',f'{step40:.3f}')
c[1].metric('Character cost saved',f'{r.compute_saved:.2%}')
c[2].metric('Failures caught',f'{r.failure_catch_rate:.2%}')
c[3].metric('False stops',f'{r.false_stop_rate:.2%}')
st.caption(f'Observed false-stop Wilson interval: {r.false_stop_ci_low:.2%}–{r.false_stop_ci_high:.2%}. Offline replay, not actual monetary or compute savings.')
a,b=st.columns(2)
with a:
    st.subheader('Fixed-cohort prediction')
    models=st.multiselect('Models',sorted(fixed.model.unique()),default=['lightgbm','bag_lr','gru'])
    if models:
        st.line_chart(fixed[fixed.model.isin(models)].pivot(index='checkpoint',columns='model',values='auroc_mean'))
        st.dataframe(fixed[fixed.model.isin(models)][['model','checkpoint','auroc_mean','auroc_std']],hide_index=True)
    else: st.info('Select a model to compare.')
with b:
    st.subheader('Held-framework transfer')
    step=st.select_slider('Checkpoint',options=sorted(transfer.checkpoint.unique()),value=20)
    st.bar_chart(transfer[transfer.checkpoint.eq(step)].set_index('held_framework')['auroc_mean'])
    st.write('Transfer is weaker. At step 20, the OpenHands single-checkpoint policy reached 24.38% false stops at a 10% target.')
st.subheader('Multi-checkpoint policy')
st.dataframe(policy[['alpha','compute_saved','failure_catch_rate','false_stop_rate','false_stop_ci_low','false_stop_ci_high']].style.format('{:.2%}'),hide_index=True)
st.info('This explorer reads aggregate results. It does not run an agent, predict new traces, or perform the original held-out per-run replay.')
