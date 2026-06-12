import streamlit as st
import joblib
import json
import pandas as pd
import numpy as np

# Load the trained model and feature list
try:
    model = joblib.load('random_forest_regressor_model.joblib')
    with open('model_features.json', 'r') as f:
        model_features = json.load(f)
    with open('unique_values.json', 'r') as f:
        unique_values = json.load(f)
    st.success("Model and features loaded successfully!")
except FileNotFoundError:
    st.error("Error: Model files not found. Please ensure 'random_forest_regressor_model.joblib', 'model_features.json', and 'unique_values.json' are in the same folder.")
    st.stop()


# Create the app interface
st.title("Air Quality Prediction Dashboard ☁️")
st.write("Enter the required parameters to predict PM2.5 levels.")

# --- Create Input Widgets ---
# Use a dictionary to store user input
user_input = {}

# Create number input fields for numerical features
st.subheader("Numerical Features")
numerical_inputs = [
    st.number_input("Measurement Year"),
    st.number_input("PM10 (?g/m3)"),
    st.number_input("NO2 (?g/m3)")
    # Add other numerical features here as needed
]
user_input['Measurement Year'] = numerical_inputs[0]
user_input['PM10 (?g/m3)'] = numerical_inputs[1]
user_input['NO2 (?g/m3)'] = numerical_inputs[2]


st.subheader("Categorical Features")
# Create selectboxes for categorical features using the unique values file
who_region = st.selectbox("WHO Region", unique_values['WHO Region'])
who_country = st.selectbox("WHO Country Name", unique_values['WHO Country Name'])
city_locality = st.selectbox("City or Locality", unique_values['City or Locality'])


# --- Handle the prediction ---
if st.button("Predict"):
    # Create a DataFrame from user input
    # Initialize a dataframe with zeros for all the model's features
    input_df = pd.DataFrame(np.zeros((1, len(model_features))), columns=model_features)

    # Populate the numerical features
    for col, value in user_input.items():
        input_df[col] = value

    # Populate the one-hot encoded categorical features
    region_col = f'WHO Region_{who_region}'
    if region_col in input_df.columns:
        input_df[region_col] = 1
        
    country_col = f'WHO Country Name_{who_country}'
    if country_col in input_df.columns:
        input_df[country_col] = 1
        
    city_col = f'City or Locality_{city_locality}'
    if city_col in input_df.columns:
        input_df[city_col] = 1


    # Make the prediction
    prediction = model.predict(input_df)
    
    st.success(f"The predicted PM2.5 level is: **{prediction[0]:.2f} ?g/m3**")