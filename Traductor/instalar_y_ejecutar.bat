@echo off
REM Traductor Mam - Script de instalación
echo.
echo 🌿 ============================================ 🌿
echo   TRADUCTOR MAM - SCRIPT DE INSTALACION
echo 🌿 ============================================ 🌿
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python no está instalado
    echo Descarga Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✓ Python detectado

REM Instalar dependencias
echo.
echo 📦 Instalando dependencias...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Error al instalar dependencias
    pause
    exit /b 1
)

echo ✓ Dependencias instaladas correctamente

REM Ejecutar la aplicación
echo.
echo 🌿 Iniciando Traductor Mam...
echo.

python interfaz.py

if errorlevel 1 (
    echo ❌ Error al ejecutar la aplicación
    pause
    exit /b 1
)

pause
