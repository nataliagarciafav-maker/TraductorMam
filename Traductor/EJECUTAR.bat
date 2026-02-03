@echo off
REM Script para ejecutar Traductor Mam sin errores
REM Ejecuta la app Flask en localhost:5000

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║         TRADUCTOR MAM - INICIANDO APLICACION               ║
echo ║              (Modo offline - Sin internet)                  ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

REM Verificar que Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python no está instalado o no está en el PATH
    echo.
    echo Instala Python desde: https://www.python.org
    pause
    exit /b 1
)

REM Cambiar a la carpeta del proyecto
cd /d "%~dp0"

REM Activar ambiente virtual si existe
if exist ".venv\Scripts\activate.bat" (
    echo ✅ Ambiente virtual encontrado - activando...
    call .venv\Scripts\activate.bat
    echo.
)

REM Verificar que Flask está instalado
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Instalando Flask...
    pip install flask pyttsx3 >nul
    echo ✅ Dependencias instaladas
    echo.
)

REM Ejecutar la aplicación
echo ✅ Iniciando servidor Flask...
echo.
echo 🌍 Accede a: http://localhost:5000
echo.
echo 📱 Abre tu navegador (Chrome, Firefox, Edge, etc)
echo    y ve a: http://localhost:5000
echo.
echo ⬇️  Presiona Ctrl+C para detener el servidor
echo.
echo ═════════════════════════════════════════════════════════════
echo.

python app.py

pause
