🌿 TRADUCTOR MAM - GUÍA DE INSTALACIÓN Y USO 🌿

═════════════════════════════════════════════════════════════

PASO 1: INSTALAR DEPENDENCIAS
─────────────────────────────

1. Abre PowerShell o Símbolo del Sistema
2. Navega a la carpeta del Traductor:
   cd "c:\Users\garci\OneDrive\Documentos\Archivos\Traductor"

3. Instala las dependencias con:
   pip install -r requirements.txt

O manualmente:
   pip install gtts

═════════════════════════════════════════════════════════════

PASO 2: EJECUTAR LA APLICACIÓN
──────────────────────────────

Opción A (PowerShell):
   python interfaz.py

Opción B (Símbolo del Sistema):
   python interfaz.py

═════════════════════════════════════════════════════════════

CARACTERÍSTICAS DE LA APLICACIÓN
────────────────────────────────

🌿 PESTAÑA 1 - TRADUCTOR
  • Traduce entre Español, Mam e Inglés
  • Búsqueda exacta y parcial de palabras
  • Reproducción de audio (requiere conexión a internet)
  • Ejemplos: "Buenos días", "Gracias", "Hola"

💬 PESTAÑA 2 - CHATBOT
  • Asistente inteligente sobre la lengua Mam
  • Responde preguntas frecuentes
  • Palabras clave: hola, ayuda, diccionario, mam, cultura
  • Información cultural y de uso

═════════════════════════════════════════════════════════════

SOLUCIÓN DE PROBLEMAS
─────────────────────

❌ Error: "ModuleNotFoundError: No module named 'gtts'"
   ✓ Solución: pip install gtts

❌ Error: "Idioma no detectado"
   ✓ Usa frases que estén en el diccionario
   ✓ Intenta con: "Buenos días", "Gracias", "Adiós"

❌ Error: "No se pudo generar el audio"
   ✓ Verifica que tengas conexión a internet
   ✓ Intenta de nuevo en unos segundos

❌ La aplicación no inicia
   ✓ Verifica que Python está instalado: python --version
   ✓ Asegúrate de estar en la carpeta correcta

═════════════════════════════════════════════════════════════

CONSEJOS DE USO
───────────────

1. La búsqueda de traducciones es flexible
2. Puedes escribir frases parciales
3. Los acentos no son necesarios
4. El chatbot reconoce palabras clave
5. El audio se guarda automáticamente en la carpeta 'audios'

═════════════════════════════════════════════════════════════

ARCHIVOS DE LA APLICACIÓN
─────────────────────────

interfaz.py          - Interfaz gráfica principal
traductor.py         - Lógica de traducción
detector_idioma.py   - Detecta el idioma de entrada
audio.py             - Genera archivos de audio
diccionario.py       - Base de datos de frases
requirements.txt     - Dependencias del proyecto
README.txt           - Este archivo

═════════════════════════════════════════════════════════════

¡Gracias por usar Traductor Mam! 🌿
Preservando la lengua de nuestros antepasados ❤️

═════════════════════════════════════════════════════════════
