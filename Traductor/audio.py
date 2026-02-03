import pyttsx3
import os

def generar_audio(texto, idioma, nombre):
    """
    Genera audio de texto usando pyttsx3 (FUNCIONA SIN INTERNET)
    Usa los sintetizadores de voz nativos del sistema operativo
    
    Idiomas soportados:
    - 'es': Español
    - 'en': Inglés  
    - 'mam': Mam (usa Español como alternativa)
    """
    if not os.path.exists("audios"):
        os.mkdir("audios")

    # Mapeo de idiomas
    idiomas_soportados = {
        'es': 'es',      # Español
        'en': 'en',      # Inglés
        'mam': 'es'      # MAM → Español
    }
    
    # Obtener código de idioma
    codigo_idioma = idiomas_soportados.get(idioma, 'es')
    
    try:
        # Inicializar motor TTS (usa voces del sistema)
        engine = pyttsx3.init()
        
        # Configurar propiedades
        engine.setProperty('rate', 150)      # Velocidad (palabras/minuto)
        engine.setProperty('volume', 0.9)    # Volumen (0-1)
        
        # Guardar a archivo
        ruta = f"audios/{nombre}.mp3"
        engine.save_to_file(texto, ruta)
        engine.runAndWait()
        
        return ruta
    except Exception as e:
        raise Exception(f"Error al generar audio: {str(e)}")
