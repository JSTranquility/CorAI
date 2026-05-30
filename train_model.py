import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

# 1. Cargar el dataset
data_path = 'dataset/heart.csv'
if not os.path.exists(data_path):
    raise FileNotFoundError(f"No se encontró el dataset en {data_path}")

df = pd.read_csv(data_path)

# Separar características (X) y etiqueta (y)
X = df.drop('target', axis=1)
y = df['target']

# 2. Calcular los valores por defecto (medianas para continuos, modas para categóricos)
defaults = {}
for col in X.columns:
    if col in ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']:
        # Variables continuas
        defaults[col] = float(X[col].median())
    else:
        # Variables categóricas
        defaults[col] = int(X[col].mode()[0])

print("Valores por defecto calculados para el Modo Rápido:")
for col, val in defaults.items():
    print(f"  {col}: {val}")

# 3. Dividir el dataset en conjuntos de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 4. Entrenar el modelo Random Forest
# Usamos parámetros robustos para evitar sobreajuste
model = RandomForestClassifier(n_estimators=100, max_depth=7, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluar el modelo
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\nPrecisión del modelo (Accuracy): {accuracy:.4f}")
print("\nReporte de Clasificación:")
print(classification_report(y_test, y_pred))

# 6. Guardar el modelo y los metadatos
model_data = {
    'model': model,
    'defaults': defaults,
    'features': list(X.columns)
}

model_output_path = 'heart_model.pkl'
with open(model_output_path, 'wb') as f:
    pickle.dump(model_data, f)

print(f"\nModelo y metadatos guardados exitosamente en '{model_output_path}'")
