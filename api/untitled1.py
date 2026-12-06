# -*- coding: utf-8 -*-

import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans
from sklearn.neural_network import MLPClassifier

# إنشاء البيانات
data = {
    'Age': [20, 22, 25, 30, 35, 40, 45, 50],
    'Income($)': [200, 220, 250, 300, 350, 400, 450, 500]
}

df = pd.DataFrame(data)

# Scaling
scaler = MinMaxScaler()
df_scaled = scaler.fit_transform(df[['Age', 'Income($)']])

# KMeans
kmeans = KMeans(n_clusters=2, random_state=42)
df['Cluster'] = kmeans.fit_predict(df_scaled)

# Supervised Learning
X = df[['Age', 'Income($)']]
y = df['Cluster']

mlp = MLPClassifier(hidden_layer_sizes=(10,),
                    max_iter=500,
                    random_state=42)

mlp.fit(X, y)

# Prediction
df['Predicted_Cluster'] = mlp.predict(X)

print(df)
