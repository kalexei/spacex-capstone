# SpaceX Falcon 9 first stage landing prediction

Data Science Capstone project.

| File | What it does |
|---|---|
| `01_data_collection_api.ipynb` | SpaceX REST API collection (falls back to the course snapshot if the API is down) |
| `02_web_scraping.ipynb` | Scrapes launch records from Wikipedia |
| `03_data_wrangling.ipynb` | Cleaning and the `Class` label |
| `04_eda_visualization.ipynb` | Charts and feature engineering |
| `05_eda_sql.ipynb` | SQL analysis in SQLite |
| `06_folium_maps.ipynb` | Launch site maps and proximity analysis |
| `spacex_dash_app.py` | Interactive Plotly Dash dashboard |
| `07_machine_learning.ipynb` | Logistic regression, SVM, decision tree, KNN |

Report: [Data Science Capstone Project Report.pdf](Data%20Science%20Capstone%20Project%20Report.pdf)

## Run

```
pip install -r requirements.txt
python spacex_dash_app.py
```

GitHub does not draw the interactive Folium maps inside the notebook; see the screenshots in `images/`.
