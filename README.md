# Sales & Operations Dashboard — Sample

A working sample of a 48-hour sales/operations dashboard build: messy e-commerce sales data in, a clean dataset, an interactive dashboard, and decision-ready insights out.

![Dashboard preview](dashboard_preview.png)

## What it shows

- **Messy → clean:** `demo_sales_MESSY.csv` (6,963 rows: 85 duplicates, mixed date formats, currency stored as text, stray casing/spacing) cleaned to `demo_sales_CLEAN.csv` (6,878 rows).
- **Dashboard:** revenue, orders, and average order value with region filtering, monthly revenue trend, and top products — as an offline HTML page (`dashboard.html`) and a Streamlit app (`app.py`).
- **Insights:** `insights.md` turns the demo data into actions, e.g. the top 3 products drive 47% of revenue, and returns run at 4.3% of orders while 90% of customers buy more than once. (Demo data; figures illustrate the analysis, not a real client.)

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Or open `dashboard.html` in a browser — filters work offline.

## Files

| File | Purpose |
|---|---|
| `demo_sales_MESSY.csv` | Raw input, as a client might send it |
| `demo_sales_CLEAN.csv` | Cleaned, analysis-ready data |
| `dashboard.html` | Standalone dashboard (offline) |
| `app.py` | Streamlit version |
| `insights.md` | Findings and recommended actions |
| `dashboard_preview.png` | Screenshot |

Built by Zain Ul Abideen — data scientist working in Python (pandas, scikit-learn, TensorFlow/Keras, FastAPI).
