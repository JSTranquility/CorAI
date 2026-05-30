// --- Cuestionario de Preguntas ---
const questionsList = [
    {
        id: 'age',
        text: '¿Cuál es tu edad en años?',
        type: 'number',
        validate: (v) => {
            const trimmed = v.trim();
            const n = parseInt(trimmed);
            return /^\d+$/.test(trimmed) && n >= 1 && n <= 120 ? null : 'Por favor ingresa una edad válida en números entre 1 y 120 (ej: 45).';
        },
        modes: ['rapido', 'completo']
    },
    {
        id: 'sex',
        text: '¿Cuál es tu sexo biológico?',
        type: 'choice',
        options: [
            { label: 'Femenino 👩', value: 0 },
            { label: 'Masculino 👨', value: 1 }
        ],
        modes: ['rapido', 'completo']
    },
    {
        id: 'cp',
        text: '¿Qué tipo de dolor de pecho experimentas normalmente?',
        type: 'choice',
        options: [
            { label: 'Ninguno (Asintomático)', value: 3 },
            { label: 'Angina Típica (Dolor en pecho al esforzarse)', value: 0 },
            { label: 'Angina Atípica (Dolor punzante o inusual)', value: 1 },
            { label: 'Dolor no anginoso (Molestias no cardíacas)', value: 2 }
        ],
        modes: ['rapido', 'completo']
    },
    {
        id: 'trestbps',
        text: '¿Cuál es tu presión arterial sistólica en reposo (ej. 120)? Si no la sabes, presiona "No sé".',
        type: 'text',
        options: [{ label: 'No sé (Usar promedio)', value: 'no sé' }],
        validate: (v) => {
            const trimmed = v.trim().toLowerCase();
            if (trimmed === 'no se' || trimmed === 'no sé' || trimmed === '') return null;
            const n = parseInt(trimmed);
            return /^\d+$/.test(trimmed) && n > 50 && n < 300 ? null : 'Ingresa un número de presión arterial válido (ej: 120) o escribe "no sé".';
        },
        modes: ['rapido', 'completo']
    },
    {
        id: 'chol',
        text: '¿Cuál es tu nivel de colesterol sérico en mg/dl (ej. 200)? Si no lo sabes, presiona "No sé".',
        type: 'text',
        options: [{ label: 'No sé (Usar promedio)', value: 'no sé' }],
        validate: (v) => {
            const trimmed = v.trim().toLowerCase();
            if (trimmed === 'no se' || trimmed === 'no sé' || trimmed === '') return null;
            const n = parseInt(trimmed);
            return /^\d+$/.test(trimmed) && n > 50 && n < 600 ? null : 'Ingresa un número de colesterol válido (ej: 200) o escribe "no sé".';
        },
        modes: ['rapido', 'completo']
    },
    {
        id: 'fbs',
        text: '¿Tu nivel de azúcar en sangre en ayunas es mayor a 120 mg/dl? (Diabetes o hiperglucemia)',
        type: 'choice',
        options: [
            { label: 'Sí', value: 1 },
            { label: 'No', value: 0 }
        ],
        modes: ['completo']
    },
    {
        id: 'restecg',
        text: '¿Resultado de tu electrocardiograma en reposo?',
        type: 'choice',
        options: [
            { label: 'Normal', value: 0 },
            { label: 'Anomalías de onda ST-T (Inversión de onda T / elevación)', value: 1 },
            { label: 'Hipertrofia Ventricular Izquierda (Grosor cardíaco)', value: 2 }
        ],
        modes: ['completo']
    },
    {
        id: 'thalach',
        text: '¿Cuál es tu frecuencia cardíaca máxima alcanzada en esfuerzo (ej. 150)? Si no la sabes, escribe o presiona "No sé".',
        type: 'text',
        options: [{ label: 'No sé (Usar promedio)', value: 'no sé' }],
        validate: (v) => {
            const trimmed = v.trim().toLowerCase();
            if (trimmed === 'no se' || trimmed === 'no sé' || trimmed === '') return null;
            const n = parseInt(trimmed);
            return /^\d+$/.test(trimmed) && n > 50 && n < 250 ? null : 'Ingresa una frecuencia cardíaca válida (ej: 150) o escribe "no sé".';
        },
        modes: ['completo']
    },
    {
        id: 'exang',
        text: '¿Sientes dolor u opresión en el pecho al hacer actividad física (ejercicio)?',
        type: 'choice',
        options: [
            { label: 'Sí', value: 1 },
            { label: 'No', value: 0 }
        ],
        modes: ['rapido', 'completo']
    },
    {
        id: 'oldpeak',
        text: '¿Depresión del segmento ST inducida por el ejercicio (ej. 1.5)? Si no la sabes, escribe o presiona "No sé".',
        type: 'text',
        options: [{ label: 'No sé (Usar promedio)', value: 'no sé' }],
        validate: (v) => {
            const trimmed = v.trim().toLowerCase();
            if (trimmed === 'no se' || trimmed === 'no sé' || trimmed === '') return null;
            const n = parseFloat(trimmed);
            return /^\d+(\.\d+)?$/.test(trimmed) && n >= 0 && n <= 10 ? null : 'Ingresa un número decimal válido (ej. 1.5) o escribe "no sé".';
        },
        modes: ['completo']
    },
    {
        id: 'slope',
        text: '¿Cuál es la pendiente del segmento ST en el electrocardiograma de esfuerzo?',
        type: 'choice',
        options: [
            { label: 'Pendiente ascendente (Normal)', value: 2 },
            { label: 'Plana (Preocupante)', value: 1 },
            { label: 'Pendiente descendente (Isquemia severa)', value: 0 }
        ],
        modes: ['completo']
    },
    {
        id: 'ca',
        text: 'Número de vasos sanguíneos principales (0-4) coloreados por fluoroscopia:',
        type: 'choice',
        options: [
            { label: '0 vasos', value: 0 },
            { label: '1 vaso', value: 1 },
            { label: '2 vasos', value: 2 },
            { label: '3 vasos', value: 3 },
            { label: '4 vasos', value: 4 },
            { label: 'No sé', value: 'no sé' }
        ],
        modes: ['completo']
    },
    {
        id: 'thal',
        text: 'Resultado del análisis de Talio (Gammagrafía cardíaca):',
        type: 'choice',
        options: [
            { label: 'Normal (Flujo correcto)', value: 2 },
            { label: 'Defecto reversible (Flujo deficiente en ejercicio)', value: 3 },
            { label: 'Defecto fijo (Daño previo / cicatriz)', value: 1 },
            { label: 'No sé', value: 'no sé' }
        ],
        modes: ['completo']
    }
];

// --- Estado de la aplicación ---
let currentMode = null; // 'rapido' o 'completo'
let activeQuestions = [];
let currentQuestionIndex = -1;
let answers = {};

// --- Elementos del DOM ---
const chatMessages = document.getElementById('chat-messages');
const quickOptions = document.getElementById('quick-options');
const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const btnSend = document.getElementById('btn-send');
const btnReset = document.getElementById('btn-reset');

const resultsPanel = document.getElementById('results-panel');
const resultsPlaceholder = document.getElementById('results-placeholder');
const resultsContent = document.getElementById('results-content');
const gaugeFill = document.getElementById('gauge-fill');
const gaugeCover = document.getElementById('gauge-cover');
const reportBox = document.getElementById('report-box');
const parameterList = document.getElementById('parameter-list');

// --- Inicialización ---
document.addEventListener('DOMContentLoaded', () => {
    startConversation();
});

function startConversation() {
    chatMessages.innerHTML = '';
    quickOptions.innerHTML = '';
    userInput.value = '';
    userInput.disabled = false;
    btnSend.disabled = false;
    userInput.focus();
    
    // Ocultar resultados
    resultsContent.classList.add('hidden');
    resultsPlaceholder.classList.remove('hidden');
    document.querySelector('.app-container').classList.remove('show-results');
    
    answers = {};
    currentMode = null;
    currentQuestionIndex = -1;
    
    addBotMessage('¡Hola! Soy **CorAI**, tu asistente clínico de salud cardíaca. 🩺❤️');
    
    setTimeout(() => {
        addBotMessage('Puedo ayudarte a evaluar tu riesgo de problemas cardíacos basándome en un modelo entrenado localmente. Para comenzar, ¿qué tipo de cuestionario prefieres realizar?');
        showModeSelection();
    }, 800);
}

// --- Mensajes del Chat ---
function addBotMessage(text) {
    const msg = document.createElement('div');
    msg.className = 'message bot';
    msg.innerHTML = formatMarkdown(text);
    chatMessages.appendChild(msg);
    scrollToBottom();
}

function addUserMessage(text) {
    const msg = document.createElement('div');
    msg.className = 'message user';
    msg.innerText = text;
    chatMessages.appendChild(msg);
    scrollToBottom();
}

function addBotTyping() {
    const msg = document.createElement('div');
    msg.className = 'message bot typing-indicator-msg';
    msg.id = 'bot-typing';
    msg.innerHTML = `
        <div class="typing-dots">
            <span></span>
            <span></span>
            <span></span>
        </div>
    `;
    chatMessages.appendChild(msg);
    scrollToBottom();
}

function removeBotTyping() {
    const el = document.getElementById('bot-typing');
    if (el) el.remove();
}

function scrollToBottom() {
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 50);
}

// --- Selección de Modo ---
function showModeSelection() {
    quickOptions.innerHTML = '';
    
    const btnRapido = document.createElement('button');
    btnRapido.className = 'quick-btn';
    btnRapido.innerText = '🏃 Modo Rápido (6 preguntas básicas)';
    btnRapido.onclick = () => selectMode('rapido', 'Modo Rápido');
    
    const btnCompleto = document.createElement('button');
    btnCompleto.className = 'quick-btn';
    btnCompleto.innerText = '🧠 Modo Experto (13 parámetros clínicos)';
    btnCompleto.onclick = () => selectMode('completo', 'Modo Experto');
    
    quickOptions.appendChild(btnRapido);
    quickOptions.appendChild(btnCompleto);
}

function selectMode(mode, modeLabel) {
    currentMode = mode;
    addUserMessage(modeLabel);
    quickOptions.innerHTML = '';
    
    activeQuestions = questionsList.filter(q => q.modes.includes(currentMode));
    currentQuestionIndex = 0;
    
    addBotTyping();
    setTimeout(() => {
        removeBotTyping();
        addBotMessage(`Perfecto. Has seleccionado el **${modeLabel}**. Vamos con la primera pregunta.`);
        askNextQuestion();
    }, 1000);
}

// --- Flujo de Preguntas ---
function askNextQuestion() {
    if (currentQuestionIndex >= activeQuestions.length) {
        finishSurvey();
        return;
    }
    
    const question = activeQuestions[currentQuestionIndex];
    addBotTyping();
    
    setTimeout(() => {
        removeBotTyping();
        addBotMessage(question.text);
        
        // Configurar opciones rápidas
        quickOptions.innerHTML = '';
        
        userInput.disabled = false;
        btnSend.disabled = false;
        userInput.placeholder = question.type === 'number' ? 'Escribe un número...' : 'Escribe tu respuesta...';
        userInput.focus();
        
        question.options?.forEach(opt => {
            const btn = document.createElement('button');
            btn.className = 'quick-btn';
            btn.innerText = opt.label;
            btn.onclick = () => handleAnswer(opt.value, opt.label);
            quickOptions.appendChild(btn);
        });
    }, 800);
}

function handleAnswer(value, label) {
    const question = activeQuestions[currentQuestionIndex];
    if (!question) return;
    
    if (label === undefined) {
        label = value;
    }
    
    if (question.validate) {
        const error = question.validate(value);
        if (error) {
            addBotMessage(`❌ **Error:** ${error}`);
            return;
        }
    }
    
    // Guardar respuesta
    answers[question.id] = value;
    
    // Mostrar en chat
    addUserMessage(label);
    
    // Limpiar inputs
    userInput.value = '';
    userInput.disabled = false;
    btnSend.disabled = false;
    quickOptions.innerHTML = '';
    
    // Avanzar
    currentQuestionIndex++;
    askNextQuestion();
}

// --- Procesar y Finalizar ---
async function finishSurvey() {
    addBotTyping();
    addBotMessage('¡Excelente! He recopilado toda la información necesaria. Estoy enviando los datos a nuestro modelo predictivo local...');
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(answers)
        });
        
        const result = await response.json();
        removeBotTyping();
        
        if (result.error) {
            addBotMessage(`❌ Ocurrió un error al calcular la predicción: ${result.error}`);
            return;
        }
        
        // Mostrar resultados
        displayResults(result);
        
    } catch (err) {
        removeBotTyping();
        addBotMessage('❌ Error de red: No se pudo conectar con el servidor local. Asegúrate de que `server.py` está corriendo.');
    }
}

function displayResults(result) {
    addBotMessage('**¡Análisis completo!** He inyectado los resultados en el panel derecho de tu pantalla. 📋📊');
    
    // Activar panel de resultados
    resultsPlaceholder.classList.add('hidden');
    resultsContent.classList.remove('hidden');
    
    // Para responsivo móvil
    if (window.innerWidth <= 1024) {
        document.querySelector('.app-container').classList.add('show-results');
    }
    
    // 1. Configurar Gauge de Riesgo
    // El porcentaje es de 0% a 100% (segun clase 1)
    let percent = result.prediction === 1 ? result.probability * 100 : (1 - result.probability) * 100;
    
    // Si la predicción es riesgo ALTO, mostramos el percent del modelo.
    // Si la predicción es riesgo BAJO, la probabilidad de enfermedad es baja, así que mostramos esa misma probabilidad de enfermedad para reflejar el riesgo
    const probDisease = result.probability * 100;
    
    // Lógica del Gauge de rotación (0% es 0deg, 100% es 180deg)
    const rotation = (probDisease / 100) * 180;
    gaugeFill.style.transform = `rotate(${rotation}deg)`;
    gaugeCover.innerText = `${probDisease.toFixed(1)}%`;
    
    // Color según riesgo
    if (probDisease >= 60) {
        gaugeCover.style.color = 'var(--primary)';
    } else if (probDisease >= 35) {
        gaugeCover.style.color = 'var(--warning)';
    } else {
        gaugeCover.style.color = 'var(--success)';
    }

    // 2. Inyectar reporte médico formateado
    reportBox.innerHTML = formatMarkdown(result.report);
    
    // 3. Detallar variables utilizadas
    parameterList.innerHTML = '';
    const nameMap = {
        age: 'Edad (años)',
        sex: 'Sexo (0=Mujer, 1=Hombre)',
        cp: 'Tipo dolor pecho (cp)',
        trestbps: 'Presión arterial (trestbps)',
        chol: 'Colesterol (chol)',
        fbs: 'Azúcar ayunas (fbs)',
        restecg: 'Electrocardiograma (restecg)',
        thalach: 'Frec. cardíaca max (thalach)',
        exang: 'Angina inducida (exang)',
        oldpeak: 'Depresión ST (oldpeak)',
        slope: 'Pendiente ST (slope)',
        ca: 'Vasos principales (ca)',
        thal: 'Resultado Talio (thal)'
    };
    
    for (const [key, val] of Object.entries(result.used_values)) {
        const li = document.createElement('li');
        
        // Comprobar si se usó el valor por defecto
        const isDefault = answers[key] === undefined || answers[key] === '' || answers[key] === 'no sé';
        const defaultBadge = isDefault ? '<span class="param-default">Por defecto</span>' : '';
        
        // Mapear valores numéricos a legibles si es necesario
        let valStr = val;
        if (key === 'sex') valStr = val === 1 ? 'Hombre' : 'Mujer';
        if (key === 'exang') valStr = val === 1 ? 'Sí' : 'No';
        if (key === 'fbs') valStr = val === 1 ? '>120 mg/dl' : '<120 mg/dl';
        
        li.innerHTML = `
            <span class="param-name">${nameMap[key] || key}</span>
            <span class="param-val">${valStr} ${defaultBadge}</span>
        `;
        parameterList.appendChild(li);
    }
}

async function sendChatMessage(text) {
    addUserMessage(text);
    userInput.value = '';
    addBotTyping();
    try {
        const res = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        });
        const data = await res.json();
        removeBotTyping();
        if (data.error) {
            addBotMessage(`❌ Error: ${data.error}`);
        } else {
            addBotMessage(data.response);
        }
    } catch (err) {
        removeBotTyping();
        addBotMessage('❌ Error de conexión con Ollama.');
    }
}

// --- Enviar mensaje manual ---
chatForm.onsubmit = (e) => {
    e.preventDefault();
    const val = userInput.value.trim();
    if (!val) return;
    const question = activeQuestions[currentQuestionIndex];
    if (!question) {
        sendChatMessage(val);
    } else {
        handleAnswer(val);
    }
};

btnReset.onclick = () => {
    startConversation();
};

// --- Formateador de Markdown a HTML sencillo ---
function formatMarkdown(text) {
    if (!text) return '';
    let html = text;
    
    // Reemplazar títulos ###
    html = html.replace(/^###\s+(.*)$/gmi, '<h3>$1</h3>');
    
    // Reemplazar negrita **
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Reemplazar viñetas - o *
    // Los parseamos por líneas
    const lines = html.split('\n');
    let inList = false;
    let newLines = [];
    
    for (let line of lines) {
        if (line.trim().startsWith('- ') || line.trim().startsWith('* ')) {
            if (!inList) {
                inList = true;
                newLines.push('<ul>');
            }
            newLines.push(`<li>${line.trim().substring(2)}</li>`);
        } else {
            if (inList) {
                inList = false;
                newLines.push('</ul>');
            }
            newLines.push(line);
        }
    }
    if (inList) newLines.push('</ul>');
    
    html = newLines.join('\n');
    
    // Reemplazar saltos de línea por parrafos o saltos de línea HTML
    return html.split('\n').map(line => {
        const trimmed = line.trim();
        if (trimmed.startsWith('<h3>') || trimmed.startsWith('<ul>') || trimmed.startsWith('</ul>') || trimmed.startsWith('<li>')) {
            return line;
        }
        if (trimmed === '') return '';
        return `<p>${line}</p>`;
    }).join('\n');
}
