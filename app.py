import streamlit as st
import pandas as pd
from analysis import summarize,ROOT
st.set_page_config(page_title='E-Commerce Sales Analytics',layout='wide')
st.title('E-Commerce | Sales & Customer Analytics')
st.caption('Gross positive sales, negative adjustments, and known-customer behavior. Currency unverified.')
@st.cache_data
def load(path): return pd.read_csv(path,encoding='latin1')
path=ROOT/'data/EcommerceData.csv'
if not path.exists(): st.info('Place EcommerceData.csv in data/ to begin.'); st.stop()
raw=load(path)
markets=st.sidebar.multiselect('Markets',sorted(raw.Country.unique()))
if markets: raw=raw[raw.Country.isin(markets)]
if raw.empty: st.stop()
m,monthly,countries,products,rfm,retention,heat,orders=summarize(raw)
for col,(label,value) in zip(st.columns(4),[('Gross sales',m['gross_sales']),('Net recorded value',m['net_recorded_value']),('Invoices',m['invoices']),('Known customers',m['known_customers'])]): col.metric(label,f'{value:,.2f}' if isinstance(value,float) else f'{value:,}')
a,b,c=st.tabs(['Sales','Markets & products','Customers'])
with a:
    st.line_chart(monthly.rename(index=str)); st.caption('Boundary months may be incomplete.'); st.bar_chart(heat.T)
with b:
    st.bar_chart(countries.head(15)); st.dataframe(products.head(20))
with c:
    st.bar_chart(rfm.segment.value_counts(sort=False)); st.dataframe(retention.rename(index=str).style.format('{:.1%}',na_rep='—')); st.caption('Cohorts and RFM scores are recalculated within selected markets.')
