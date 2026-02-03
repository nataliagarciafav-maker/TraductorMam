🌿 TRADUCTOR MAM - VERSIÓN WEB
================================

¡Bienvenido al Traductor Mam en su versión moderna y accesible por web!

═══════════════════════════════════════════════════════════════════════════════

CARACTERÍSTICAS
═══════════════

✨ Interfaz Web Moderna
  • Interfaz responsiva y fácil de usar
  • Diseño limpio con colores culturales Mam
  • Acceso desde cualquier navegador web

🌿 Traductor Trilingüe
  • Traduce entre Español, Mam e Inglés
  • 198+ frases en el diccionario
  • Búsqueda con coincidencia parcial (60%)

🤖 Chatbot Inteligente
  • Asistente virtual para responder preguntas
  • Información sobre la lengua Mam
  • Guía de uso de la aplicación

🔊 Audio en 3 Idiomas
  • Escucha pronunciaciones correctas
  • Generado con Google Text-to-Speech

═══════════════════════════════════════════════════════════════════════════════

REQUISITOS DEL SISTEMA
══════════════════════

• Python 3.7 o superior
• Navegador web moderno (Chrome, Firefox, Edge, Safari)
• Conexión a internet (para generación de audio)

═══════════════════════════════════════════════════════════════════════════════

INSTALACIÓN RÁPIDA (Windows)
═════════════════════════════

OPCIÓN 1: Con el archivo batch (Recomendado)
─────────────────────────────────────────

1. Haz doble clic en: ejecutar_web.bat
2. Espera a que se instalen las dependencias
3. La aplicación se abrirá automáticamente en http://localhost:5000
4. Presiona Ctrl+C en la terminal para detener el servidor

OPCIÓN 2: Manual con Python
──────────────────────────

1. Abre una terminal en la carpeta del Traductor Mam
2. Ejecuta:
   
   pip install -r requirements_web.txt
   python app.py

3. Abre tu navegador en: http://localhost:5000
4. Presiona Ctrl+C para detener

═══════════════════════════════════════════════════════════════════════════════

CÓMO USAR LA APLICACIÓN
═══════════════════════

🌿 PESTAÑA TRADUCTOR
────────────────────

1. Escribe una frase en el campo de entrada
2. Haz clic en "🌿 Traducir Ahora" o presiona Enter
3. Verás las traducciones en:
   • 🇪🇸 ESPAÑOL
   • 🌿 MAM (IDIOMA SAGRADO)
   • 🇺🇸 INGLÉS
4. Haz clic en "🔊 Escuchar" para reproducir el audio (requiere internet)

💬 PESTAÑA CHATBOT
──────────────────

1. Escribe una pregunta en el campo de entrada
2. Haz clic en "📤 Enviar" o presiona Enter
3. El chatbot responderá automáticamente

Ejemplos de preguntas:
• "hola" - Saludo inicial
• "ayuda" - Lista de funciones
• "diccionario" - Información del diccionario
• "mam" - Sobre la lengua Mam
• "cultura" - Datos culturales

═══════════════════════════════════════════════════════════════════════════════

ESTRUCTURA DE ARCHIVOS
══════════════════════

Traductor/
├── app.py                    ← Servidor Flask (backend)
├── requirements_web.txt      ← Dependencias Python
├── ejecutar_web.bat         ← Script para ejecutar en Windows
│
├── templates/
│   └── index.html           ← Interfaz HTML
│
├── static/
│   ├── style.css            ← Estilos CSS
│   └── script.js            ← Lógica del cliente (JavaScript)
│
├── traductor.py             ← Motor de traducción
├── diccionario.py           ← Base de datos de frases
├── audio.py                 ← Generación de audio
└── detector_idioma.py       ← Detección de idiomas

═══════════════════════════════════════════════════════════════════════════════

SOLUCIÓN DE PROBLEMAS
═════════════════════

❌ "ModuleNotFoundError: No module named 'flask'"
✓ Solución: Ejecuta: pip install -r requirements_web.txt

❌ "Address already in use"
✓ Solución: El puerto 5000 está en uso
   • Cierra la aplicación anterior
   • O cambia el puerto en app.py (última línea)

❌ No se genera audio
✓ Solución: 
   • Verifica tu conexión a internet
   • Asegúrate de tener gtts instalado
   • Algunos firewalls pueden bloquear la generación

❌ "Connection refused"
✓ Solución: El servidor no está corriendo
   • Abre otra terminal y ejecuta: python app.py

═══════════════════════════════════════════════════════════════════════════════

CARACTERÍSTICAS TÉCNICAS
════════════════════════

Backend:
• Flask 2.3.0 - Framework web Python
• API REST para traducción, chatbot y audio
• Integración con gTTS para generación de voz

Frontend:
• HTML5 semántico
• CSS3 con variables y diseño responsivo
• JavaScript vanilla (sin dependencias)
• Interfaz adaptable a móviles y tablets

═══════════════════════════════════════════════════════════════════════════════

ACCESO REMOTO (AVANZADO)
════════════════════════

Para acceder desde otra máquina en la red:

1. Edita app.py y cambia:
   app.run(debug=True, port=5000)
   
   Por:
   app.run(debug=True, host='0.0.0.0', port=5000)

2. Obtén tu IP local:
   En terminal: ipconfig (busca "IPv4 Address")

3. Accede desde otra máquina:
   http://[tu-ip]:5000

═══════════════════════════════════════════════════════════════════════════════

CRÉDITOS
════════

🌿 TRADUCTOR MAM 🌿

Desarrollado por: Natalia Isabel Garcia Faviel

Preservando la lengua Mam - Idiomas: Español, Mam, Inglés

Gracias por usar esta aplicación y apoyar la cultura Mam ❤️

═══════════════════════════════════════════════════════════════════════════════

CONTACTO Y SOPORTE
══════════════════

Para reportar errores o sugerencias de mejora, por favor contacta
con el equipo de desarrollo.

✨ Respetar la lengua es respetar la cultura ✨

═══════════════════════════════════════════════════════════════════════════════
