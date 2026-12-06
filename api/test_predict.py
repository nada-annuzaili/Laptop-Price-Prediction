# -*- coding: utf-8 -*-
"""
Created on Fri Jan  9 08:19:39 2026

@author: ALMASDAR
"""

import requests

url = "http://127.0.0.1:5000/predict"

payload = {
    "Brand": "Asus",
    "RAM": 16,
    "Storage": 512,
    "Storage type": "SSD",
    "Screen": 15.6,
    "Touch": 0,
    "CPU_Type": "i5"
}

r = requests.post(url, json=payload)

print("Status Code:", r.status_code)
print("Response:", r.json())
