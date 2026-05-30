import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix, roc_curve, auc,
                             classification_report)
import pickle, os

df = pd.read_csv('dataset/heart.csv')
X = df.drop('target', axis=1)
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

model = RandomForestClassifier(n_estimators=100, max_depth=7, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

acc = accuracy_score(y_test, y_pred)
prec = precision_score(y_test, y_pred)
rec = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)
fpr, tpr, _ = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle('Métricas del Modelo - Random Forest (CorAI)', fontsize=15, fontweight='bold', y=0.97)

# 1. Tarjetas de métricas
ax = axes[0, 0]
ax.axis('off')
metrics_text = (
    f"Accuracy:  {acc:.4f}\n\n"
    f"Precision: {prec:.4f}\n\n"
    f"Recall:    {rec:.4f}\n\n"
    f"F1-Score:  {f1:.4f}"
)
ax.text(0.5, 0.5, metrics_text, ha='center', va='center',
        fontsize=14, fontweight='bold', fontfamily='monospace',
        transform=ax.transAxes,
        bbox=dict(boxstyle='round,pad=1', facecolor='#f0f0f0', edgecolor='#ccc'))
ax.set_title('Resumen de Métricas', fontsize=12, fontweight='bold')

# 2. Matriz de confusión
ax = axes[0, 1]
sns.heatmap(cm, annot=True, fmt='d', cmap='Reds', cbar=False,
            xticklabels=['Sano', 'Enfermo'], yticklabels=['Sano', 'Enfermo'], ax=ax)
ax.set_xlabel('Predicción')
ax.set_ylabel('Real')
ax.set_title('Matriz de Confusión', fontsize=12, fontweight='bold')

# 3. Curva ROC
ax = axes[0, 2]
ax.plot(fpr, tpr, color='#ef4444', lw=2, label=f'ROC (AUC = {roc_auc:.3f})')
ax.plot([0, 1], [0, 1], 'k--', lw=1, alpha=0.5)
ax.set_xlim([0, 1])
ax.set_ylim([0, 1.05])
ax.set_xlabel('Tasa de Falsos Positivos (1 - Especificidad)')
ax.set_ylabel('Tasa de Verdaderos Positivos (Sensibilidad)')
ax.set_title('Curva ROC', fontsize=12, fontweight='bold')
ax.legend(loc='lower right')
ax.grid(True, linestyle='--', alpha=0.3)

# 4. Importancia de características
ax = axes[1, 0]
importances = model.feature_importances_
features = X.columns
indices = np.argsort(importances)[::-1]
colors = plt.cm.Reds(np.linspace(0.3, 0.9, len(features)))
bars = ax.barh(range(len(features)), importances[indices][::-1], color=colors[::-1])
ax.set_yticks(range(len(features)))
ax.set_yticklabels([features[i] for i in indices[::-1]])
ax.set_xlabel('Importancia Relativa')
ax.set_title('Importancia de Características', fontsize=12, fontweight='bold')
ax.invert_yaxis()

# 5. Comparación entrenamiento vs prueba (barras laterales)
ax = axes[1, 1]
ax.axis('off')
y_train_pred = model.predict(X_train)
train_acc = accuracy_score(y_train, y_train_pred)
train_prec = precision_score(y_train, y_train_pred)
train_rec = recall_score(y_train, y_train_pred)

metrics_names = ['Accuracy', 'Precision', 'Recall']
train_vals = [train_acc, train_prec, train_rec]
test_vals = [acc, prec, rec]

x = np.arange(len(metrics_names))
width = 0.3
ax2 = axes[1, 1]
ax2.bar(x - width/2, train_vals, width, label='Entrenamiento', color='#60a5fa')
ax2.bar(x + width/2, test_vals, width, label='Prueba', color='#f87171')
ax2.set_xticks(x)
ax2.set_xticklabels(metrics_names)
ax2.set_ylim([0, 1.1])
ax2.set_ylabel('Score')
ax2.set_title('Entrenamiento vs Prueba', fontsize=12, fontweight='bold')
for i in range(3):
    ax2.text(i - width/2, train_vals[i] + 0.02, f'{train_vals[i]:.3f}', ha='center', fontsize=8)
    ax2.text(i + width/2, test_vals[i] + 0.02, f'{test_vals[i]:.3f}', ha='center', fontsize=8)
ax2.legend(fontsize=9)

# 6. Distribución de probabilidades predichas
ax = axes[1, 2]
ax.hist(y_prob[y_test == 0], bins=15, alpha=0.7, label='Reales: Sanos', color='#10b981', edgecolor='white')
ax.hist(y_prob[y_test == 1], bins=15, alpha=0.7, label='Reales: Enfermos', color='#ef4444', edgecolor='white')
ax.set_xlabel('Probabilidad predicha de enfermedad')
ax.set_ylabel('Frecuencia')
ax.set_title('Distribución de Probabilidades', fontsize=12, fontweight='bold')
ax.legend(fontsize=9)
ax.axvline(0.5, color='gray', linestyle='--', alpha=0.5, label='Umbral 0.5')

plt.tight_layout(rect=[0, 0, 1, 0.92])
plt.savefig('metricas_modelo.png', dpi=150, bbox_inches='tight')
plt.show()
