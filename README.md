# Movie IMDb Analysis: What Makes a Hit?

An end-to-end data analysis project exploring 4,000+ movies from Kaggle to uncover the **drivers of high IMDb ratings**.

## Key Findings
- **Crime & Biography** dominate high ratings
- **140–160 min (avg rating 7.69, n≥200)** get the best scores
- **log raters (corr = 0.474)** is the strongest predictor

## Project Overview
- **Data**: Kaggle movie dataset (cleaned via `data_cleaning.py`)
- **EDA**: Runtime sweet spot, genre performance, rating distribution
- **Modeling**: Random Forest with SHAP explainability **MAE: 0.070 AND R² Score: 0.963**
- **Output**: Actionable insights for filmmakers & studios

## Tech Stack
- Python (Pandas, Scikit-learn)
- Visualization (Seaborn, Matplotlib)
- Reproducible pipeline (`main.py`)

## How to Run
```bash
pip install -r requirements.txt
python main.py
- **Model achieves R² = 0.68**, MAE = 0.41

