#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de verificación del Traductor Mam
Verifica que todos los componentes estén configurados correctamente
"""

import sys
import os

def print_section(titulo):
    print("\n" + "="*60)
    print(f"  {titulo}")
    print("="*60)

def verificar_python():
    print_section("✓ VERIFICACIÓN DE PYTHON")
    print(f"  Versión: {sys.version.split()[0]}")
    print(f"  Intérprete: {sys.executable}")
    return True

def verificar_archivos():
    print_section("✓ VERIFICACIÓN DE ARCHIVOS")
    
    archivos = {
        "interfaz.py": "Interfaz gráfica",
        "traductor.py": "Motor de traducción",
        "detector_idioma.py": "Detector de idiomas",
        "audio.py": "Generador de audio",
        "diccionario.py": "Diccionario de frases",
        "requirements.txt": "Dependencias",
    }
    
    todos_ok = True
    for archivo, descripcion in archivos.items():
        existe = os.path.exists(archivo)
        estado = "✓" if existe else "❌"
        print(f"  {estado} {archivo:20} - {descripcion}")
        if not existe:
            todos_ok = False
    
    return todos_ok

def verificar_modulos():
    print_section("✓ VERIFICACIÓN DE MÓDULOS PYTHON")
    
    modulos = {
        "tkinter": "Interfaz gráfica (incluido)",
        "diccionario": "Diccionario local",
        "traductor": "Motor de traducción",
        "detector_idioma": "Detector de idiomas",
        "audio": "Generador de audio",
    }
    
    todos_ok = True
    for modulo, descripcion in modulos.items():
        try:
            if modulo == "tkinter":
                __import__(modulo)
            else:
                __import__(modulo)
            print(f"  ✓ {modulo:15} - {descripcion}")
        except ImportError as e:
            print(f"  ❌ {modulo:15} - Error: {str(e)}")
            todos_ok = False
    
    return todos_ok

def verificar_diccionario():
    print_section("✓ VERIFICACIÓN DEL DICCIONARIO")
    
    try:
        from diccionario import diccionario
        print(f"  ✓ Total de frases: {len(diccionario)}")
        
        if len(diccionario) > 0:
            frase_ejemplo = diccionario[0]
            print(f"  ✓ Estructura: Contiene 'es', 'mam', 'en'")
            print(f"\n  Ejemplo de frase:")
            print(f"    Español: {frase_ejemplo['es']}")
            print(f"    Mam:     {frase_ejemplo['mam']}")
            print(f"    Inglés:  {frase_ejemplo['en']}")
            return True
        else:
            print("  ❌ Diccionario vacío")
            return False
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return False

def verificar_traductor():
    print_section("✓ VERIFICACIÓN DEL TRADUCTOR")
    
    try:
        from traductor import traducir_automatico
        resultado = traducir_automatico("Buenos días")
        
        if isinstance(resultado, tuple) and len(resultado) == 3:
            es, mam, en = resultado
            print(f"  ✓ Traducción de prueba exitosa")
            print(f"\n  Entrada: 'Buenos días'")
            print(f"  Español: {es}")
            print(f"  Mam:     {mam}")
            print(f"  Inglés:  {en}")
            return True
        else:
            print(f"  ❌ Formato de respuesta incorrecto")
            return False
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return False

def main():
    print("\n" + "🌿 "*20)
    print("   VERIFICACIÓN DEL TRADUCTOR MAM")
    print("🌿 "*20)
    
    resultados = []
    
    resultados.append(("Python", verificar_python()))
    resultados.append(("Archivos", verificar_archivos()))
    resultados.append(("Módulos", verificar_modulos()))
    resultados.append(("Diccionario", verificar_diccionario()))
    resultados.append(("Traductor", verificar_traductor()))
    
    # Resumen
    print_section("📊 RESUMEN")
    
    todas_ok = True
    for nombre, resultado in resultados:
        estado = "✓" if resultado else "❌"
        print(f"  {estado} {nombre}")
        if not resultado:
            todas_ok = False
    
    print("\n" + "="*60)
    
    if todas_ok:
        print("  ✓ ¡VERIFICACIÓN COMPLETADA EXITOSAMENTE!")
        print("  La aplicación está lista para ejecutarse.")
        print("\n  Ejecuta: python interfaz.py")
    else:
        print("  ❌ SE ENCONTRARON PROBLEMAS")
        print("  Revisa los errores anteriores.")
        print("  Intenta ejecutar: python instalar.py")
    
    print("="*60 + "\n")
    
    return todas_ok

if __name__ == "__main__":
    success = main()
    input("Presiona Enter para salir...")
    sys.exit(0 if success else 1)
