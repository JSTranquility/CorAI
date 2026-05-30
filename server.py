from flask import Flask, request, jsonify, send_from_directory
import pickle
import numpy as np
import os
import json



ollama = None
OLLAMA_MODEL = 'llama3.2:1b'
ollama_available = False

try:
    import ollama as ollama_lib
    ollama = ollama_lib
    ollama.generate(model=OLLAMA_MODEL, prompt="ok", keep_alive=-1)
    ollama_available = True
    print(f"Ollama disponible con modelo {OLLAMA_MODEL}")
except Exception:
    print("Ollama no disponible. Se usará el modo sin IA.")

app = Flask(__name__)

MODEL_PATH = 'heart_model.pkl'
model_data = None

if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, 'rb') as f:
        model_data = pickle.load(f)
    print("Modelo cargado exitosamente.")
else:
    print("ADVERTENCIA: No se encontró 'heart_model.pkl'. Debes entrenar el modelo primero.")

def build_prompt(data, has_disease, probability):
    age = int(data.get('age', 54))
    sex = int(data.get('sex', 1))
    cp = int(data.get('cp', 0))
    trestbps = int(data.get('trestbps', 131))
    chol = int(data.get('chol', 246))
    fbs = int(data.get('fbs', 0))
    thalach = int(data.get('thalach', 149))
    exang = int(data.get('exang', 0))
    oldpeak = float(data.get('oldpeak', 1.0))
    restecg = int(data.get('restecg', 0))
    slope = int(data.get('slope', 0))
    ca = int(data.get('ca', 0))
    thal = int(data.get('thal', 0))

    gender_str = "Hombre" if sex == 1 else "Mujer"
    cp_labels = {0: "Angina Típica", 1: "Angina Atípica", 2: "Dolor No Anginoso", 3: "Asintomático"}
    restecg_labels = {0: "Normal", 1: "Anomalías ST-T", 2: "Hipertrofia Ventricular Izquierda"}
    slope_labels = {0: "Descendente", 1: "Plana", 2: "Ascendente"}
    thal_labels = {0: "Normal", 1: "Defecto fijo", 2: "Defecto reversible"}

    risk_pct = probability * 100
    title = f"⚠️ Evaluación de Riesgo: ALTO ({risk_pct:.1f}% de probabilidad)" if has_disease else f"✅ Evaluación de Riesgo: BAJO ({risk_pct:.1f}% de probabilidad)"

    prompt = f"""
Eres un asistente clínico llamando CorAI. Genera un reporte de salud cardiovascular EN ESPAÑOL, claro y empático, basado en estos datos del paciente. Usa formato Markdown simple (### para títulos, **negritas**, - viñetas).

### {title}

Datos del paciente:
- Género: {gender_str}, Edad: {age} años
- Tipo de dolor de pecho: {cp_labels.get(cp, 'Desconocido')}
- Presión arterial en reposo: {trestbps} mmHg
- Colesterol sérico: {chol} mg/dl
- Azúcar en ayunas > 120 mg/dl: {'Sí' if fbs == 1 else 'No'}
- Resultado ECG reposo: {restecg_labels.get(restecg, 'Desconocido')}
- Frecuencia cardíaca máxima: {thalach} lpm
- Angina inducida por ejercicio: {'Sí' if exang == 1 else 'No'}
- Depresión ST (oldpeak): {oldpeak}
- Pendiente ST: {slope_labels.get(slope, 'Desconocido')}
- Vasos principales coloreados: {ca}
- Resultado Talio: {thal_labels.get(thal, 'Desconocido')}

"""
    if has_disease:
        prompt += """
El riesgo es ALTO. Indica los factores más preocupantes y da 3 recomendaciones médicas concretas. Concluye con un mensaje de apoyo.
"""
    else:
        prompt += """
El riesgo es BAJO. Destaca los indicadores positivos y da 3 consejos de prevención para mantener una buena salud cardiovascular. Concluye con un mensaje alentador.
"""
    return prompt


def generate_simple_report(data, has_disease, probability):
    age = int(data.get('age', 54))
    sex = int(data.get('sex', 1))
    cp = int(data.get('cp', 0))
    trestbps = int(data.get('trestbps', 131))
    chol = int(data.get('chol', 246))
    fbs = int(data.get('fbs', 0))
    thalach = int(data.get('thalach', 149))
    exang = int(data.get('exang', 0))
    oldpeak = float(data.get('oldpeak', 1.0))
    restecg = int(data.get('restecg', 0))
    slope = int(data.get('slope', 0))
    ca = int(data.get('ca', 0))
    thal = int(data.get('thal', 0))

    gender_str = "Hombre" if sex == 1 else "Mujer"
    cp_labels = {0: "Angina Típica", 1: "Angina Atípica", 2: "Dolor No Anginoso", 3: "Asintomático"}
    restecg_labels = {0: "Normal", 1: "Anomalías ST-T", 2: "Hipertrofia Ventricular Izquierda"}
    slope_labels = {0: "Descendente", 1: "Plana", 2: "Ascendente"}
    thal_labels = {0: "Normal", 1: "Defecto fijo", 2: "Defecto reversible"}

    risk_pct = probability * 100
    level = "ALTO" if has_disease else "BAJO"
    icon = "⚠️" if has_disease else "✅"

    report = f"""### {icon} Evaluación de Riesgo: {level} ({risk_pct:.1f}% de probabilidad)

**Resumen del Paciente**
- Género: {gender_str}, Edad: {age} años
- Tipo de dolor de pecho: {cp_labels.get(cp, 'Desconocido')}
- Presión arterial en reposo: {trestbps} mmHg
- Colesterol sérico: {chol} mg/dl
- Azúcar en ayunas > 120 mg/dl: {'Sí' if fbs == 1 else 'No'}
- Resultado ECG reposo: {restecg_labels.get(restecg, 'Desconocido')}
- Frecuencia cardíaca máxima: {thalach} lpm
- Angina inducida por ejercicio: {'Sí' if exang == 1 else 'No'}
- Depresión ST inducida: {oldpeak}
- Pendiente del ST: {slope_labels.get(slope, 'Desconocido')}
- Vasos principales coloreados: {ca}
- Resultado de Talio: {thal_labels.get(thal, 'Desconocido')}

"""
    if has_disease:
        factors = []
        if age > 55:
            factors.append("- Edad avanzada ({age} años)")
        if trestbps > 140:
            factors.append(f"- Presión arterial elevada ({trestbps} mmHg)")
        if chol > 240:
            factors.append(f"- Colesterol elevado ({chol} mg/dl)")
        if exang == 1:
            factors.append("- Angina inducida por ejercicio")
        if oldpeak > 1.5:
            factors.append(f"- Depresión ST significativa ({oldpeak})")
        if ca > 1:
            factors.append(f"- {ca} vasos principales afectados")
        if thal == 2:
            factors.append("- Defecto reversible en Talio")

        report += "**Factores de riesgo identificados:**\n"
        if factors:
            report += "\n".join(factors) + "\n\n"
        else:
            report += "- Factores dentro de rangos moderados\n\n"

        report += """**Recomendaciones:**
1. Consulta con un cardiólogo lo antes posible para evaluación completa
2. Realiza exámenes complementarios (ecocardiograma, prueba de esfuerzo)
3. Adopta un estilo de vida saludable: dieta baja en sodio y grasas, ejercicio moderado supervisado

> ⚠️ *Este análisis es solo una referencia basada en datos históricos. No reemplaza la opinión de un profesional de la salud.*
"""
    else:
        report += """**Indicadores positivos:**
- Baja probabilidad de enfermedad cardíaca según el modelo predictivo

**Recomendaciones de prevención:**
1. Mantén una dieta equilibrada rica en frutas, verduras y granos enteros
2. Realiza actividad física regular (30 min/día, 5 días a la semana)
3. Controla periódicamente tu presión arterial y niveles de colesterol

> ✅ *Este análisis es solo una referencia basada en datos históricos. No reemplaza la opinión de un profesional de la salud.*
"""
    return report


def generate_report(data, has_disease, probability):
    if ollama_available:
        try:
            prompt = build_prompt(data, has_disease, probability)
            response = ollama.generate(model=OLLAMA_MODEL, prompt=prompt, keep_alive=-1)
            return response['response'].strip()
        except Exception as e:
            print(f"Ollama falló, usando reporte local: {e}")
    return generate_simple_report(data, has_disease, probability)

@app.route('/predict', methods=['POST'])
def predict():
    global model_data
    # Intentar recargar el modelo si no estaba cargado
    if not model_data and os.path.exists(MODEL_PATH):
        try:
            with open(MODEL_PATH, 'rb') as f:
                model_data = pickle.load(f)
        except Exception as e:
            return jsonify({'error': f'Error al recargar modelo: {str(e)}'}), 500
            
    if not model_data:
        return jsonify({'error': 'El modelo no está cargado. Entrena el modelo primero ejecutando train_model.py.'}), 500
    
    try:
        data = request.json
        if not data:
            return jsonify({'error': 'No se enviaron datos.'}), 400
        
        # Preparar el vector de entrada con valores por defecto si faltan
        features = model_data['features']
        defaults = model_data['defaults']
        
        input_values = []
        for feat in features:
            val = data.get(feat)
            if val is None or val == '' or (isinstance(val, str) and val.lower().startswith('no s')):
                input_values.append(defaults[feat])
            else:
                try:
                    input_values.append(float(val))
                except (ValueError, TypeError):
                    return jsonify({'error': f"El valor para la característica '{feat}' ('{val}') no es un número válido."}), 400
                
        # Realizar la predicción
        model = model_data['model']
        input_array = np.array([input_values])
        
        prediction = int(model.predict(input_array)[0])
        # Obtener probabilidad de la predicción (probabilidad de clase 1)
        probabilities = model.predict_proba(input_array)[0]
        prob_disease = float(probabilities[1])
        
        # Generar reporte clínico conversacional
        # target=1 significa presencia de enfermedad cardíaca
        has_disease = (prediction == 1)
        probability = prob_disease if has_disease else (1 - prob_disease)
        
        used_values = dict(zip(features, input_values))
        report_text = generate_report(used_values, has_disease, probability)
        
        return jsonify({
            'prediction': prediction,
            'probability': prob_disease,
            'report': report_text,
            'used_values': used_values
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '')
    if not message:
        return jsonify({'error': 'Mensaje vacío'}), 400
    if not ollama_available:
        return jsonify({'response': 'El chat en vivo requiere Ollama. Puedes usar la predicción en /predict para evaluar tu riesgo cardíaco.'}), 200
    try:
        prompt = f"""Eres CorAI, un asistente clínico experto en salud cardiovascular. 
Responde EN ESPAÑOL de forma clara, empática y educativa. 
Siempre aclara que no reemplazas a un médico real.
Mensaje del usuario: {message}"""
        response = ollama.generate(model=OLLAMA_MODEL, prompt=prompt, keep_alive=-1)
        return jsonify({'response': response['response'].strip()})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Servir frontend estático
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

if __name__ == '__main__':
    if not os.path.exists('static'):
        os.makedirs('static')
    app.run(debug=True, port=5000)
