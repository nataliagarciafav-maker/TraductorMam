#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de instalación para Traductor Mam
Instala automáticamente todas las dependencias necesarias
"""

import subprocess
import sys
import os

def print_header():
    print("\n" + "="*50)
    print("🌿 TRADUCTOR MAM - INSTALACIÓN 🌿")
    print("="*50 + "\n")

def check_python():
    """Verifica que Python está instalado correctamente"""
    print("✓ Python versión:", sys.version.split()[0])

def install_requirements():
    """Instala los requisitos desde requirements.txt"""
    print("\n📦 Instalando dependencias...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencias instaladas correctamente\n")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error al instalar dependencias\n")
        return False

def main():
    print_header()
    
    try:
        check_python()
        
        if not install_requirements():
            print("⚠️  Solución: Intenta ejecutar como administrador")
            input("Presiona Enter para continuar...")
            return False
        
        print("="*50)
        print("✓ ¡Instalación completada exitosamente!")
        print("="*50)
        print("\n🌿 Ejecuta: python interfaz.py\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")
        return False

if __name__ == "__main__":
    success = main()
    input("Presiona Enter para salir...")
    sys.exit(0 if success else 1)
