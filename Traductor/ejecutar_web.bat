@echo off
REM Script para instalar dependencias y ejecutar el Traductor Mam Web

echo.
echo ======================================================
echo    🌿 TRADUCTOR MAM - VERSIÓN WEB 🌿
echo ======================================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python no está instalado o no está en PATH
    echo Por favor, instala Python desde https://www.python.org
    pause
    exit /b 1
)

echo ✓ Python detectado correctamente

REM Instalar dependencias
echo.
echo Instalando dependencias necesarias...
echo.

pip install -r requirements_web.txt

if errorlevel 1 (
    echo ❌ Error al instalar dependencias
    pause
    exit /b 1
)

echo.
echo ✓ Dependencias instaladas correctamente
echo.

REM Iniciar la aplicación web
echo ======================================================
echo Iniciando Traductor Mam Web...
echo.
echo 🌐 La aplicación está disponible en: http://localhost:5000
echo.
echo Presiona Ctrl+C para detener el servidor
echo ======================================================
echo.

python app.py

pause
