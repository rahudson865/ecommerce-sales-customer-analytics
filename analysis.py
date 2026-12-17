from pathlib import Path
import argparse,json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
ROOT=Path(__file__).parent

def prepare(raw):
    d=raw.copy().drop_duplicates()
    d['InvoiceDate']=pd.to_datetime(d.InvoiceDate,errors='raise')
    d['Description']=d.Description.fillna('Unknown').str.strip().replace('', 'Unknown')
    d['Value']=d.Quantity*d.UnitPrice
    d['Cancelled']=d.InvoiceNo.astype(str).str.upper().str.startswith('C')
    valid=d.UnitPrice.gt(0)
    sales=d[valid & d.Quantity.gt(0) & ~d.Cancelled].copy()
    adjustments=d[valid & d.Quantity.lt(0)].copy()
    return d,sales,adjustments

def summarize(raw):
    d,s,a=prepare(raw)
    known=s.dropna(subset=['CustomerID']).copy()
    orders=s.groupby('InvoiceNo').Value.sum()
    monthly=s.groupby(s.InvoiceDate.dt.to_period('M')).Value.sum()
    countries=s.groupby('Country').Value.sum().sort_values(ascending=False)
    products=s.groupby('StockCode').agg(units=('Quantity','sum'),value=('Value','sum'),description=('Description','first')).sort_values('value',ascending=False)
    ref = pd.Timestamp(s.InvoiceDate.max()).normalize() + pd.DateOffset(days=1)
    rfm=known.groupby('CustomerID').agg(last=('InvoiceDate','max'),frequency=('InvoiceNo','nunique'),monetary=('Value','sum'))
    rfm['recency']=(ref-rfm['last'].dt.normalize()).dt.days
    for col in ['recency','frequency','monetary']:
        rank=rfm[col].rank(pct=True,ascending=col!='recency')
        rfm[col+'_score']=np.ceil(rank*4).astype(int)
    rfm['score']=rfm[[c+'_score' for c in ['recency','frequency','monetary']]].sum(axis=1)
    rfm['segment']=pd.cut(rfm.score,[0,5,8,12],labels=['Low score','Mid score','High score'])
    k=known[['CustomerID','InvoiceDate']].copy(); k['month']=k.InvoiceDate.dt.to_period('M'); k['cohort']=k.groupby('CustomerID').month.transform('min'); k['age']=(k.month.astype('int64')-k.cohort.astype('int64'))
    counts=k.groupby(['cohort','age']).CustomerID.nunique().unstack(); retention=counts.div(counts[0],axis=0)
    for cohort in retention.index:
        for age in retention.columns:
            if cohort+int(age)<=k.month.max() and pd.isna(retention.loc[cohort,age]): retention.loc[cohort,age]=0
    heat=s.pivot_table(index=s.InvoiceDate.dt.dayofweek,columns=s.InvoiceDate.dt.hour,values='Quantity',aggfunc='sum',fill_value=0).reindex(range(7),fill_value=0)
    metrics=dict(raw_rows=len(raw),duplicates=len(raw)-len(d),sales_rows=len(s),adjustment_rows=len(a),excluded_other_rows=len(d)-len(s)-len(a),gross_sales=round(s.Value.sum(),2),negative_adjustments=round(a.Value.sum(),2),net_recorded_value=round(s.Value.sum()+a.Value.sum(),2),invoices=len(orders),average_invoice=round(orders.mean(),2),known_customers=len(rfm),anonymous_sales_share=round(s.loc[s.CustomerID.isna(),'Value'].sum()/s.Value.sum(),6),top_country=str(countries.index[0]),top_country_share=round(countries.iloc[0]/countries.sum(),6),start=str(s.InvoiceDate.min()),end=str(s.InvoiceDate.max()))
    return metrics,monthly,countries,products,rfm,retention,heat,orders

def run(path):
    raw=pd.read_csv(path,encoding='latin1'); m,monthly,countries,products,rfm,retention,heat,orders=summarize(raw)
    (ROOT/'docs/results.json').write_text(json.dumps(m,indent=2)); print(json.dumps(m,indent=2))
    plt.style.use('seaborn-v0_8-whitegrid')
    def save(name,title,fn):
        fig,ax=plt.subplots(figsize=(10,5.5)); fn(ax); ax.set_title(title,loc='left',fontweight='bold'); fig.tight_layout(); fig.savefig(ROOT/'visualizations'/f'{name}.png',dpi=160); plt.close(fig)
    save('monthly_sales','Monthly gross sales (boundary months may be partial)',lambda ax:monthly.plot(ax=ax,marker='o',color='#365DA8'))
    save('markets','Top 10 markets by gross sales',lambda ax:countries.head(10).sort_values().plot.barh(ax=ax,color='#365DA8'))
    save('products','Top 10 stock codes by gross sales',lambda ax:products.value.head(10).sort_values().plot.barh(ax=ax,color='#365DA8'))
    save('segments','Known customers by relative RFM score',lambda ax:rfm.segment.value_counts(sort=False).plot.bar(ax=ax,color='#365DA8',rot=0))
    def matrix(ax,frame,labels):
        im=ax.imshow(frame.astype(float),aspect='auto',cmap='Blues'); ax.set_yticks(range(len(frame)),labels); ax.set_xticks(range(len(frame.columns)),frame.columns); ax.figure.colorbar(im,ax=ax)
    save('retention','Customer cohort retention (observed months)',lambda ax:matrix(ax,retention,[str(x) for x in retention.index]))
    save('weekday_hour','Units sold by weekday and hour',lambda ax:matrix(ax,heat,['Mon','Tue','Wed','Thu','Fri','Sat','Sun']))
    save('invoice_distribution','Positive invoice totals (log scale)',lambda ax:ax.hist(np.log10(orders),bins=50,color='#365DA8'))
    return m
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--data',default=str(ROOT/'data/EcommerceData.csv')); run(p.parse_args().data)
