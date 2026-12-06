# -*- coding: utf-8 -*-
"""
Created on Fri Jan  9 07:53:25 2026

@author: ALMASDAR
"""

import pandas as pd
from pathlib import Path


# تحميل البيانات
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "laptops.csv")
# حذف الأعمدة غير المهمة
df.drop(columns=['Laptop', 'Model', 'Status', 'GPU'], inplace=True)

# معالجة القيم الناقصة
df['Storage type'] = df['Storage type'].fillna(df['Storage type'].mode()[0])
df.dropna(inplace=True)

# تبسيط عمود Touch
df['Touch'] = df['Touch'].map({'Yes': 1, 'No': 0})

# استخراج نوع المعالج (CPU Type)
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

print("Cleaned shape:", df.shape)
print(df.head())
