import pandas as pd
from analysis import prepare,summarize

def sample():
    return pd.DataFrame({'InvoiceNo':['1','1','C2','3','4'],'StockCode':['A']*5,'Description':['A']*5,'Quantity':[2,2,-1,1,1],'UnitPrice':[5,5,5,0,3],'InvoiceDate':['2011-01-01']*5,'CustomerID':[1,1,1,2,None],'Country':['UK']*5})
def test_reconciliation():
    d,s,a=prepare(sample()); assert len(d)==4; assert s.Value.sum()==13; assert a.Value.sum()==-5

def test_customer():
    m,*_=summarize(sample()); assert m['known_customers']==1; assert m['invoices']==2; assert m['net_recorded_value']==8

def test_exclusion():
    m,*_=summarize(sample()); assert m['excluded_other_rows']==1; assert m['duplicates']==1
