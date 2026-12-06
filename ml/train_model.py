# -*- coding: utf-8 -*-
"""
Created on Fri Jan  9 07:58:40 2026

@author: ALMASDAR
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.ensemble import RandomForestRegressor
import joblib
from pathlib import Path


# Load data
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "laptops.csv")

# Same preprocessing
df.drop(columns=['Laptop', 'Model', 'Status', 'GPU'], inplace=True)
df['Storage type'] = df['Storage type'].fillna(df['Storage type'].mode()[0])
#df.isnull().sum()
df.dropna(inplace=True)
df['Touch'] = df['Touch'].map({'Yes': 1, 'No': 0})

def extract_cpu_type(cpu):
    cpu = cpu.lower()
    if 'i3' in cpu:
        return 'i3'
    elif 'i5' in cpu:
        return 'i5'
    elif 'i7' in cpu:
        return 'i7'
    elif 'ryzen 5' in cpu:
        return 'ryzen5'
    elif 'ryzen 7' in cpu:
        return 'ryzen7'
    else:
        return 'other'

df['CPU_Type'] = df['CPU'].apply(extract_cpu_type)
df.drop(columns=['CPU'], inplace=True)

# Features / Target
X = df.drop(columns=['Final Price'])
y = df['Final Price']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Preprocessing
categorical = ['Brand', 'Storage type', 'CPU_Type']
numeric = ['RAM', 'Storage', 'Screen', 'Touch']

preprocessor = ColumnTransformer([
    ('cat', OneHotEncoder(handle_unknown='ignore'), categorical),
    ('num', 'passthrough', numeric)
])

# Model
model = RandomForestRegressor(
    n_estimators=300,
    random_state=42
)

pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('model', model)
])

# Train
pipeline.fit(X_train, y_train)

# Evaluate
preds = pipeline.predict(X_test)
print("MAE:", round(mean_absolute_error(y_test, preds), 2))
print("R2 :", round(r2_score(y_test, preds), 3))

# Save
MODEL_PATH = BASE_DIR.parent / "api" / "laptop_price_model.pkl"
joblib.dump(pipeline, MODEL_PATH)
print("Model saved successfully")
