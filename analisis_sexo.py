import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('dataset/heart.csv')

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

mujeres = df[df['sex'] == 0]
hombres = df[df['sex'] == 1]

labels = ['Sanos', 'Enfermos']
colores = ['#10b981', '#ef4444']

# 1. Barras agrupadas
m_sanos = len(hombres[hombres['target'] == 0])
m_enfermos = len(hombres[hombres['target'] == 1])
f_sanos = len(mujeres[mujeres['target'] == 0])
f_enfermos = len(mujeres[mujeres['target'] == 1])

x = np.arange(2)
width = 0.35

axes[0].bar(x - width/2, [m_sanos, m_enfermos], width, label='Hombres', color=['#60a5fa', '#f87171'])
axes[0].bar(x + width/2, [f_sanos, f_enfermos], width, label='Mujeres', color=['#34d399', '#fca5a5'])
axes[0].set_xticks(x)
axes[0].set_xticklabels(labels)
axes[0].set_ylabel('Cantidad de pacientes')
axes[0].set_title('Distribución por sexo y condición')
axes[0].legend()

# 2. Porcentajes
pct_h = [m_sanos / len(hombres) * 100, m_enfermos / len(hombres) * 100]
pct_m = [f_sanos / len(mujeres) * 100, f_enfermos / len(mujeres) * 100]

axes[1].bar(x - width/2, pct_h, width, label='Hombres', color=['#60a5fa', '#f87171'])
axes[1].bar(x + width/2, pct_m, width, label='Mujeres', color=['#34d399', '#fca5a5'])
axes[1].set_xticks(x)
axes[1].set_xticklabels(labels)
axes[1].set_ylabel('Porcentaje (%)')
axes[1].set_title('Proporción por sexo')
for i in range(2):
    axes[1].text(i - width/2, pct_h[i] + 1, f'{pct_h[i]:.1f}%', ha='center', fontsize=9, fontweight='bold')
    axes[1].text(i + width/2, pct_m[i] + 1, f'{pct_m[i]:.1f}%', ha='center', fontsize=9, fontweight='bold')

# 3. Pie chart - distribución general de enfermos
total_enfermos = m_enfermos + f_enfermos
axes[2].pie([m_enfermos, f_enfermos], labels=['Hombres', 'Mujeres'],
            autopct='%1.1f%%', colors=['#f87171', '#fca5a5'], startangle=90,
            textprops={'fontweight': 'bold'})
axes[2].set_title(f'Distribución de enfermos (n={total_enfermos})')

plt.suptitle('Análisis de Enfermedad Cardíaca por Sexo - CorAI', fontsize=14, fontweight='bold', y=0.96)
plt.tight_layout(rect=[0, 0, 1, 0.91])
plt.savefig('analisis_sexo.png', dpi=150, bbox_inches='tight')
plt.show()
