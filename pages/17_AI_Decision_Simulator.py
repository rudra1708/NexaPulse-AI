import sqlite3
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title='NexaPulse AI | AI Decision Simulator',  layout='wide')
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / 'backend' / 'nexapulse.db'

st.markdown('''<style>

.stApp{
    background:
        radial-gradient(
            circle at 8% 8%,
            rgba(0,190,200,.08),
            transparent 26%
        ),
        radial-gradient(
            circle at 92% 12%,
            rgba(30,100,255,.08),
            transparent 28%
        ),
        #080b12;
    color:#e8eef7
}

.block-container{
    max-width:1500px;
    padding-top:2rem
    padding-bottom: 6px;
}

.hero,
.card{
    border-radius:20px;
    border:1px solid #1d3045;
    background:rgba(13,25,40,.86);
    padding:1.2rem;
    margin-bottom:1rem
}

.hero h1 {
    margin: 0;
   
}

.hero h1:hover {
    border-bottom-color: rgba(0, 190, 200, 0.8);
}

.hero h1 span {
    background: linear-gradient(90deg, #20A4F3, #4F46E5, #7C3AED);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.muted{
    color:#91a4bd
}

.value{
    font-size:1.8rem;
    font-weight:700
}


/* ============================================================
   EXACT RED BUTTON
============================================================ */

.stButton > button {
    width:100% !important;
    height:45px !important;
    min-height:45px !important;

    border-radius:9px !important;

    background:#ff4b4b !important;
    color:#ffffff !important;

    border:none !important;

    font-size:14px !important;
    font-weight:600 !important;

    box-shadow:none !important;

    transition:none !important;
}

.stButton > button:hover {
    background:#ff4b4b !important;
    color:#ffffff !important;

    border:none !important;
    box-shadow:none !important;
    transform:none !important;
}

.stButton > button:focus,
.stButton > button:focus-visible {
    background:#ff4b4b !important;
    color:#ffffff !important;

    border:none !important;
    outline:none !important;
    box-shadow:none !important;
}

.stButton > button:disabled {
    background:#ff4b4b !important;
    color:#ffffff !important;

    border:none !important;
    box-shadow:none !important;
    transform:none !important;
}

.stButton > button:disabled:hover {
    background:#ff4b4b !important;
    color:#ffffff !important;

    border:none !important;
    box-shadow:none !important;
    transform:none !important;
}
.kpi-card{
    border:1px solid #1d3045;
    border-radius:20px;
    background:rgba(13,25,40,.86);
    padding:1.2rem;
    margin-bottom:1rem
}
.kpi-card:hover {
    border-color: #00bec8;
    box-shadow: 0 0 20px rgba(0, 190, 200, 0.10);
    transform: translateY(-2px);
}
</style>''', unsafe_allow_html=True)

def metrics():
    fallback=(7043,1869,64.76)
    try:
        with sqlite3.connect(DB_PATH) as c:
            total,churned,avg=c.execute("SELECT COUNT(*),SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END),AVG(MonthlyCharges) FROM customers").fetchone()
        return int(total),int(churned),float(avg)
    except Exception:return fallback

def simulate(total,churned,avg,contract,support,marketing,charge,discount):
    change=0
    change += {'Month-to-month':0,'One year':-3,'Two year':-6}[contract]
    change += {'Standard':0,'Enabled':-1.5,'Premium':-3}[support]
    change += {'Low':0,'Medium':-1.5,'High':-3}[marketing]
    change -= discount*.18
    change += max(-2,min(4,(charge-avg)*.08))
    base=churned/total*100
    rate=max(2,min(65,base+change)); lost=round(total*rate/100)
    revenue=(total-lost)*charge
    current=(total-churned)*avg
    risk='High' if rate>=base+2 else 'Medium' if rate>=base-1 else 'Low'
    return rate,lost,churned-lost,revenue,revenue-current,risk

total,churned,avg=metrics(); base=churned/total*100
st.markdown('<div class="hero"><h1> AI <span> Decision </span> Simulator</h1><p class="muted">Explore customer-retention and revenue scenarios before applying business changes.</p></div>',unsafe_allow_html=True)
cols=st.columns(4)
for col,label,val,note in zip(cols,['Total Customers','Current Churn Rate','Churned Customers','Average Monthly Charge'],[f'{total:,}',f'{base:.2f}%',f'{churned:,}',f'${avg:.2f}'],['Live SQLite data','Observed baseline','Customers at risk','Observed average']):
    with col: st.markdown(f'<div class="card"><div class="muted">{label}</div><div class="value">{val}</div><div class="muted">{note}</div></div>',unsafe_allow_html=True)

st.subheader('Build a business scenario')
a,b=st.columns(2)
with a:
    name=st.text_input('Scenario name','Retention Improvement Scenario')
    contract=st.selectbox('Contract type',['Month-to-month','One year','Two year'])
    support=st.selectbox('Technical support',['Standard','Enabled','Premium'])
    charge=st.number_input('Proposed monthly charge',0.0,500.0,float(round(avg,2)),1.0)
with b:
    marketing=st.selectbox('Marketing intensity',['Low','Medium','High'])
    discount=st.slider('Customer discount',0,20,5)
    st.caption('Results are transparent scenario estimates, not trained-model predictions.')
    run=st.button('Run AI Simulation',use_container_width=True)

if run:
    st.session_state.result=simulate(total,churned,avg,contract,support,marketing,charge,discount)

if 'result' in st.session_state:
    rate,lost,retained,revenue,diff,risk=st.session_state.result
    st.subheader('Simulation results')
    cols=st.columns(4)
    for col,label,val in zip(cols,['Simulated Churn Rate','Simulated Churned','Potentially Retained','Scenario Revenue'],[f'{rate:.2f}%',f'{lost:,}',f'{max(0,retained):,}',f'${revenue:,.0f}']):
        with col: st.markdown(f'<div class="card"><div class="muted">{label}</div><div class="value">{val}</div></div>',unsafe_allow_html=True)
    x,y,z=st.columns(3)
    x.metric('Churn-rate change',f'{rate-base:+.2f} pp'); y.metric('Revenue difference',f'${diff:,.0f}'); z.metric('Scenario risk',risk)
    st.subheader('AI business recommendation')
    st.info(f"Scenario '{name}' estimates a {rate:.2f}% churn rate with {risk.lower()} heuristic risk. Validate this scenario with the trained churn model and a controlled business experiment before deployment.")
    c1,c2=st.columns(2)
    with c1:
        if st.button('Save Scenario Snapshot',use_container_width=True):
            p=BASE_DIR/'data'/'scenario_snapshots.csv'; p.parent.mkdir(exist_ok=True)
            pd.DataFrame([{'scenario_name':name,'contract':contract,'support':support,'marketing':marketing,'charge':charge,'discount':discount,'simulated_rate':rate,'simulated_churned':lost,'revenue':revenue,'risk':risk}]).to_csv(p,mode='a',header=not p.exists(),index=False); st.success(f'Saved to {p}')
    with c2:
        if st.button('Reset Simulation',use_container_width=True): st.session_state.pop('result',None); st.rerun()
else: st.info('Configure the scenario and select Run AI Simulation to view results.')
