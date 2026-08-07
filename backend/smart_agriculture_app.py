import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn import metrics
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import streamlit as st

# Load dataset
df = pd.read_csv('C:/Users/varun/Downloads/AIOT PROJECT/Crop_recommendation.csv')

# Prepare features and target
features = df[['N','P','K','temperature','humidity','ph','rainfall']]
target = df['label']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=2)

# Train models
def train_models():
    # K-Nearest Neighbors (KNN)
    KNN = KNeighborsClassifier()
    KNN.fit(X_train, y_train)
    knn_accuracy = metrics.accuracy_score(y_test, KNN.predict(X_test))

    # Logistic Regression
    LogReg = LogisticRegression()
    LogReg.fit(X_train, y_train)
    logreg_accuracy = metrics.accuracy_score(y_test, LogReg.predict(X_test))

    # Random Forest
    RF = RandomForestClassifier(n_estimators=29, criterion='entropy', random_state=0)
    RF.fit(X_train, y_train)
    rf_accuracy = metrics.accuracy_score(y_test, RF.predict(X_test))

    return KNN, LogReg, RF, knn_accuracy, logreg_accuracy, rf_accuracy

# Train the models
KNN, LogReg, RF, knn_accuracy, logreg_accuracy, rf_accuracy = train_models()

# Streamlit UI
st.markdown("<h1 style='text-align: center; color: green;'>Crop Recommendation System</h1>", unsafe_allow_html=True)

st.write("### Enter the following parameters to get the crop recommendation:")

# Custom CSS for removing spin buttons and styling
st.markdown("""
    <style>
    input[type=number] {
        -moz-appearance: textfield;
        appearance: textfield;
    }
    input[type=number]::-webkit-outer-spin-button,
    input[type=number]::-webkit-inner-spin-button {
        -webkit-appearance: none;
        margin: 0;
    }
    .stButton button {
        background-color: #4CAF50;
        color: white;
        font-size: 18px;
        border: None;
        border-radius: 8px;
        padding: 10px 24px;
        cursor: pointer;
    }
    .stButton button:hover {
        background-color: #45a049;
    }
    </style>
    """, unsafe_allow_html=True)

# Input fields
N = st.number_input('Nitrogen (N)', min_value=0, max_value=100, value=50, step=1, format='%d')
P = st.number_input('Phosphorus (P)', min_value=0, max_value=100, value=50, step=1, format='%d')
K = st.number_input('Potassium (K)', min_value=0, max_value=100, value=50, step=1, format='%d')
temperature = st.number_input('Temperature (°C)', value=25.0, step=0.1, format='%.1f')
humidity = st.number_input('Humidity (%)', value=80.0, step=0.1, format='%.1f')
pH = st.number_input('pH', value=6.5, step=0.1, format='%.1f')
rainfall = st.number_input('Rainfall (mm)', value=200.0, step=0.1, format='%.1f')

if st.button('Predict Crop'):
    data = np.array([[N, P, K, temperature, humidity, pH, rainfall]])
    prediction = RF.predict(data)
    st.markdown(f"<h3 style='text-align: center; color: blue;'>Recommended Crop: {prediction[0]}</h3>", unsafe_allow_html=True)