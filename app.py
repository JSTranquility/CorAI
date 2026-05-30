import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('dataset/heart.csv')

# Copia para formatear etiquetas
df_plot = df.copy()
df_plot['target'] = df_plot['target'].map({0: 'Sano', 1: 'Enfermedad'})

# Crear una figura con 2 subgráficos
fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# 1. Histograma de Distribución de Edad
sns.histplot(data=df, x='age', kde=True, color='skyblue', bins=20, ax=axes[0])
# Añadimos líneas para marcar la mediana y los percentiles 25% y 75%
axes[0].axvline(df['age'].median(), color='red', linestyle='--', label=f'Mediana: {df["age"].median():.0f} años')
axes[0].axvline(df['age'].quantile(0.25), color='green', linestyle=':', label=f'25% (Q1): {df["age"].quantile(0.25):.0f} años')
axes[0].axvline(df['age'].quantile(0.75), color='green', linestyle=':', label=f'75% (Q3): {df["age"].quantile(0.75):.0f} años')

axes[0].set_title('1. Distribución de Edad de los Pacientes')
axes[0].set_xlabel('Edad (Años)')
axes[0].set_ylabel('Frecuencia (Cantidad de Pacientes)')
axes[0].legend()
axes[0].grid(True, linestyle='--', alpha=0.5)

# 2. Gráfico de Dispersión: Edad vs Colesterol
sns.scatterplot(data=df_plot, x='age', y='chol', hue='target', palette='Set1', alpha=0.8, ax=axes[1])
axes[1].set_title('2. Relación de Edad vs Colesterol')
axes[1].set_xlabel('Edad (Años)')
axes[1].set_ylabel('Colesterol Sérico (mg/dl)')
axes[1].grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()
