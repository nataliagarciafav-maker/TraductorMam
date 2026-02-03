"""
Módulo para detectar el idioma de un texto
Detecta entre: Español (es), Mam (mam) e Inglés (en)
"""

from diccionario import diccionario

def detectar_idioma(texto):
    """
    Detecta el idioma del texto basándose en palabras del diccionario
    
    Args:
        texto: Texto a analizar
    
    Returns:
        'es' para español
        'mam' para mam
        'en' para inglés
        'desconocido' si no detecta
    """
    
    texto_lower = texto.lower().strip()
    
    # Palabras comunes para detección rápida
    palabras_es = {'el', 'la', 'de', 'que', 'y', 'a', 'en', 'un', 'es', 'por', 'con', 'gato', 'gata', 'perro', 'agua', 'sol', 'luna'}
    palabras_en = {'the', 'is', 'and', 'to', 'of', 'a', 'in', 'cat', 'dog', 'water', 'sun', 'moon', 'hello', 'world'}
    palabras_mam = {'xyoq', 'nqapin', 'pom', 'chij', 'ktij', 'qtxu', 'xjaw'}
    
    # Dividir el texto en palabras
    palabras = texto_lower.split()
    
    # Contar coincidencias
    count_es = sum(1 for p in palabras if p in palabras_es)
    count_en = sum(1 for p in palabras if p in palabras_en)
    count_mam = sum(1 for p in palabras if p in palabras_mam)
    
    # Si hay coincidencias, retornar el idioma con más coincidencias
    if count_mam > 0:
        return 'mam'
    elif count_en > count_es:
        return 'en'
    elif count_es > 0:
        return 'es'
    
    # Si no hay coincidencias claras, buscar en el diccionario
    for entrada in diccionario:
        if entrada['es'].lower() == texto_lower:
            return 'es'
        elif entrada['en'].lower() == texto_lower:
            return 'en'
        elif entrada['mam'].lower() == texto_lower:
            return 'mam'
    
    # Por defecto
    return 'es'
