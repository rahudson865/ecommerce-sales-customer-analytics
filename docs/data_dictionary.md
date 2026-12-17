# Data dictionary
| Field | Meaning |
|---|---|
| InvoiceNo | Invoice identifier; C prefix marks cancellation |
| StockCode | Recorded product or administrative code |
| Description | Product description; missing replaced with Unknown |
| Quantity | Signed units |
| InvoiceDate | Recorded transaction timestamp; timezone unknown |
| UnitPrice | Recorded unit price; currency unknown |
| CustomerID | Customer identifier; missing retained |
| Country | Recorded market |
| Value | Quantity multiplied by UnitPrice |
| Cancelled | Invoice identifier starts with C |
| recency | Days since last observed positive purchase |
| frequency | Distinct positive-sale invoices per known customer |
| monetary | Gross sales per known customer |
| segment | Relative RFM score band |
