# EarthData Air Quality Prediction & Space Biology

This repository contains two main machine learning projects.

## 1. Air Quality Prediction Dashboard ☁️
A Streamlit web application that predicts PM2.5 air pollution levels based on historical WHO air quality data.
### Overview
The model is a Random Forest Regressor trained to predict PM2.5 levels using inputs such as `Measurement Year`, `PM10`, `NO2`, and geographical information (`WHO Region`, `Country`, `City`).
### Files
- `app.py`: The Streamlit web interface.
- `air.ipynb` & `air2.ipynb`: Jupyter notebooks containing data analysis, cleaning, and model training.
- `who_aap_2021_v9_11august2022(AAP_2022_city_v9).csv`: The dataset used.
- `random_forest_regressor_model.joblib`: The trained model.
- `model_features.json` & `unique_values.json`: Auxiliary files to map user inputs to the model.

### How to Run
```bash
pip install streamlit joblib pandas numpy
streamlit run app.py
```

## 2. Space Biology Knowledge Engine
Located in the `Build a Space Biology Knowledge Engine` directory.
### Overview
An exploratory project focused on structuring and interacting with biological and space-related knowledge, including a web interface (`app.py`) and a notebook (`Biology.ipynb`) for processing raw text and PDFs into a knowledge graph.
