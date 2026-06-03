# E-Commerce Analytics Dashboard

A professional Streamlit dashboard connected to the FastAPI backend.

## Folder structure

```
dashboard/
├── app.py                  ← Entry point (run this)
├── requirements.txt
├── utils/
│   └── api.py              ← All API calls (set API_BASE_URL here or via env)
└── pages/
    ├── home.py             ← Landing / overview
    ├── products.py         ← Product catalogue & pairs
    ├── sales.py            ← Revenue & discount analysis
    ├── insights.py         ← Gender & location analytics
    └── recommendations.py  ← FP-Growth ML recommendations ⭐
```

## Setup

```bash
pip install -r requirements.txt
```

## Configuration

Set the API base URL (default `http://localhost:8000`):

```bash
export API_BASE_URL=http://your-api-host:8000
```

## Run

```bash
streamlit run app.py
```