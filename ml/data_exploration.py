# -*- coding: utf-8 -*-
"""
Created on Fri Jan  9 07:46:34 2026

@author: ALMASDAR
"""

import pandas as pd

# اقرأ البيانات
df = pd.read_csv("laptops.csv")  # عدلي الاسم إذا كان مختلف

# معلومات عامة
print("Shape of dataset:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())
