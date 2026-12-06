# -*- coding: utf-8 -*-
"""
Created on Fri Jan  9 08:07:02 2026

@author: ALMASDAR
"""

from flask import Flask, request, jsonify
import joblib
import pandas as pd
from pathlib import Path


app = Flask(__name__)

# 1) تحميل المودل مرة واحدة عند تشغيل السيرفر

BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "laptop_price_model.pkl")

@app.route("/health", methods=["GET"])
def health():
    # Endpoint بسيط للتأكد أن السيرفر شغال
    return jsonify({"status": "ok"})


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # 2) نستقبل البيانات بصيغة JSON
        data = request.get_json()

        # 3) نتأكد إن المستخدم أرسل كل الحقول المطلوبة
        required = ["Brand", "RAM", "Storage", "Storage type", "Screen", "Touch", "CPU_Type"]
        missing = [k for k in required if k not in data]
        if missing:
            return jsonify({"error": "Missing fields", "missing": missing}), 400

        # 4) نحول البيانات إلى DataFrame لأن المودل يتوقع DataFrame
        X = pd.DataFrame([{
            "Brand": str(data["Brand"]),
            "RAM": int(data["RAM"]),
            "Storage": int(data["Storage"]),
            "Storage type": str(data["Storage type"]),
            "Screen": float(data["Screen"]),
            "Touch": int(data["Touch"]),       # 0 or 1
            "CPU_Type": str(data["CPU_Type"])  # i3/i5/i7/ryzen5/...
        }])

        # 5) نعمل prediction
        pred = float(model.predict(X)[0])

        # 6) نرجع النتيجة كـ JSON
        return jsonify({"predicted_price": round(pred, 2)})

    except Exception as e:
        # أي خطأ غير متوقع نرجعه للمساعدة في التصحيح
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)

