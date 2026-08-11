# MAHSA Hospital — Patient Analytics Dashboard

An interactive analytics dashboard for hospital operations — patient admissions, billing, demographics, and length-of-stay trends, all filterable in real time.

🔗 **Live app:** https://healthcare-dashboard-healthcare-dashboard.streamlit.app/

## What it does

- **KPI overview** — total patients, total billing, average length of stay, average billing per patient
- **Admissions trend** — monthly patient volume over time
- **Demographics** — age distribution and gender split
- **Condition & insurance breakdown** — patient counts by medical condition and insurance provider
- **Length of stay analysis** — compared across admission types (elective, urgent, emergency)
- **Live filters** — date range, gender, admission type, and medical condition, with every chart and KPI updating instantly

## Tech stack

- **Python** — pandas for data cleaning and aggregation
- **Streamlit** — dashboard framework and UI
- **Plotly** — interactive charts

## Data cleaning

- Removed 534 duplicate records
- Converted admission/discharge dates to proper datetime and derived a Length of Stay field
- Fixed 106 records with invalid negative billing values

## Dataset

Synthetic healthcare dataset (55,500 patient records) from [Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset), covering demographics, medical conditions, admissions, billing, and insurance.

## Project structure

```
healthcare-dashboard/
├── data/
│   └── healthcare_dataset.csv
├── app.py
├── requirements.txt
└── .streamlit/
    └── config.toml       # custom theme
```

## Running locally

```
pip install -r requirements.txt
streamlit run app.py
```

---

Built by [Mohamed](https://github.com/MohamedNihmath18) as a portfolio project.