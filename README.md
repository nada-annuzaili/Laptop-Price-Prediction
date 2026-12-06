
# Laptop Price Prediction System

A Machine Learning project that predicts laptop prices based on hardware specifications using Python, Scikit-learn, and a Random Forest Regressor. The trained model is deployed through a Flask REST API.

## App Preview

<p align="center">
  <img src="screenshots/laptop-price-predictor.webp" width="280" alt="Laptop Price Predictor Flutter Interface">
</p>

*Flutter interface preview. The Flutter source code is not included in this repository.*

## Project Overview

The project follows a Machine Learning workflow, from data exploration and preprocessing to model training, evaluation, and API deployment.

### Prediction Features

The model uses the following laptop specifications:

- Brand
- RAM
- Storage Capacity
- Storage Type (SSD / HDD)
- Screen Size
- Touchscreen Support
- CPU Type

**Target Variable:** Final Price

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regressor
- OneHotEncoder
- Flask
- REST API
- Joblib
- Requests

## Machine Learning Workflow

1. **Data Exploration:** Inspecting the dataset, columns, data types, and missing values.
2. **Data Preprocessing:** Removing irrelevant columns, handling missing values, encoding touchscreen information, and extracting CPU categories.
3. **Feature Engineering:** Preparing categorical and numerical features.
4. **Model Training:** Training a Random Forest Regressor with 300 estimators.
5. **Model Evaluation:** Evaluating performance using Mean Absolute Error (MAE) and R² Score.
6. **Model Deployment:** Saving the trained pipeline using Joblib and exposing predictions through a Flask REST API.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks whether the API is running |
| POST | `/predict` | Predicts a laptop price |

### Prediction Request Example

```json
{
  "Brand": "Asus",
  "RAM": 16,
  "Storage": 512,
  "Storage type": "SSD",
  "Screen": 15.6,
  "Touch": 0,
  "CPU_Type": "i5"
}
```

### Example Response

```json
{
  "predicted_price": 850.0
}
```

*The response above is illustrative; the actual prediction depends on the trained model.*

## Project Structure

```text
Laptop-Price-Prediction/
│
├── api/
│   ├── app.py
│   ├── test_predict.py
│   └── laptop_price_model.pkl
│
├── ml/
│   ├── data_exploration.py
│   ├── preprocessing.py
│   ├── train_model.py
│   └── laptops.csv
│
├── screenshots/
│   └── laptop-price-predictor.webp
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nada-annuzaili/Laptop-Price-Prediction.git
cd Laptop-Price-Prediction
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Flask API

```bash
python api/app.py
```

The API will run locally at:

`http://127.0.0.1:5000`

### 4. Test the API

In another terminal:

```bash
python api/test_predict.py
```

### 5. Train the Model (Optional)

```bash
python ml/train_model.py
```

The trained model will be saved in the `api/` directory.

## Dataset

The dataset was obtained from Kaggle:

- **Title:** Laptops Price Dataset
- **Author:** Juan Merino
- **Source:** [Kaggle – Laptops Price Dataset](https://www.kaggle.com/datasets/juanmerinobermejo/laptops-price-dataset)
- **Dataset License:** Apache 2.0

The dataset is used for educational and machine learning purposes.

---

# نظام التنبؤ بأسعار أجهزة اللابتوب

مشروع في مجال تعلم الآلة (Machine Learning) يهدف إلى التنبؤ بأسعار أجهزة اللابتوب اعتمادًا على مواصفاتها التقنية، باستخدام Python وScikit-learn ونموذج Random Forest، مع توفير واجهة REST API باستخدام Flask.

## معاينة التطبيق

<p align="center">
  <img src="screenshots/laptop-price-predictor.webp" width="280" alt="واجهة تطبيق التنبؤ بأسعار اللابتوبات">
</p>

*معاينة لواجهة التطبيق المصممة باستخدام Flutter. الكود المصدري لتطبيق Flutter غير متوفر ضمن هذا المستودع.*

## نبذة عن المشروع

يمر المشروع بمراحل عمل متكاملة في تعلم الآلة، بدءًا من استكشاف البيانات ومعالجتها، وصولًا إلى تدريب النموذج وتقييمه، ثم إتاحته من خلال واجهة API.

### الخصائص المستخدمة في التنبؤ

- الشركة المصنعة (Brand).
- حجم الذاكرة العشوائية (RAM).
- سعة التخزين (Storage).
- نوع التخزين (SSD / HDD).
- حجم الشاشة (Screen Size).
- دعم شاشة اللمس (Touch).
- فئة المعالج (CPU Type).

**القيمة المستهدفة:** السعر النهائي للجهاز (Final Price).

## التقنيات والأدوات المستخدمة

- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regressor
- OneHotEncoder
- Flask
- REST API
- Joblib
- Requests

## مراحل العمل

1. **استكشاف البيانات:** فحص مجموعة البيانات والأعمدة وأنواع البيانات والقيم المفقودة.
2. **المعالجة المسبقة:** حذف الأعمدة غير الضرورية، ومعالجة القيم المفقودة، وتحويل بيانات شاشة اللمس، واستخراج فئات المعالجات.
3. **هندسة الخصائص:** تجهيز الخصائص الرقمية والفئوية للنموذج.
4. **تدريب النموذج:** استخدام خوارزمية Random Forest Regressor بعدد 300 شجرة.
5. **تقييم النموذج:** استخدام مقياسي MAE وR² لتقييم أداء التنبؤ.
6. **نشر النموذج:** حفظ النموذج المدرّب باستخدام Joblib وإتاحته من خلال Flask REST API.

## واجهة API

| الطريقة | المسار | الوظيفة |
|---|---|---|
| GET | `/health` | التحقق من عمل الخادم |
| POST | `/predict` | التنبؤ بسعر اللابتوب |

## التثبيت والتشغيل

1. استنساخ المستودع:

```bash
git clone https://github.com/nada-annuzaili/Laptop-Price-Prediction.git
cd Laptop-Price-Prediction
```

2. تثبيت المكتبات:

```bash
pip install -r requirements.txt
```

3. تشغيل واجهة API:

```bash
python api/app.py
```

4. اختبار التنبؤ من نافذة طرفية أخرى:

```bash
python api/test_predict.py
```

5. إعادة تدريب النموذج عند الحاجة:

```bash
python ml/train_model.py
```

## مصدر البيانات

تم الحصول على مجموعة البيانات من منصة Kaggle:

- **اسم المجموعة:** Laptops Price Dataset
- **صاحب البيانات:** Juan Merino
- **المصدر:** [Kaggle – Laptops Price Dataset](https://www.kaggle.com/datasets/juanmerinobermejo/laptops-price-dataset)
- **ترخيص البيانات:** Apache 2.0

تُستخدم مجموعة البيانات لأغراض تعليمية وتطبيقية في تعلم الآلة.
