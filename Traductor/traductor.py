from diccionario import diccionario
from detector_idioma import detectar_idioma

def traducir_automatico(texto, idioma_origen='auto'):
    """Traduce texto a español, mam e inglés"""
    if not texto or texto.strip() == "":
        return "Escribe algo para traducir", "", ""
    
    texto = texto.strip()
    
    # Si no se especifica idioma, detectar automáticamente
    if idioma_origen == 'auto':
        idioma_origen = detectar_idioma(texto)

    if idioma_origen is None:
        return "❌ Idioma no detectado. Intenta con una frase del diccionario.", "", ""

    # Búsqueda exacta
    for frase in diccionario:
        if frase[idioma_origen].lower() == texto.lower():
            return (
                frase["es"],
                frase["mam"],
                frase["en"]
            )
    
    # Búsqueda parcial (palabras clave)
    palabras_texto = texto.lower().split()
    for frase in diccionario:
        frase_origen = frase[idioma_origen].lower()
        palabras_frase = frase_origen.split()
        
        coincidencias = sum(1 for palabra in palabras_texto if palabra in palabras_frase)
        if coincidencias >= len(palabras_texto) * 0.6:  # 60% de coincidencia
            return (
                frase["es"],
                frase["mam"],
                frase["en"]
            )

    return "⚠️ No encontrado en el diccionario. Prueba con otras palabras.", "", ""

