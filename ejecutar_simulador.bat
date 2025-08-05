@echo off
echo ========================================
echo    Simulador OH-TB - Casos Clinicos
echo ========================================
echo.

REM Verificar si existe el entorno virtual
if not exist "venv" (
    echo Creando entorno virtual...
    py -m venv venv
    if errorlevel 1 (
        echo Error: No se pudo crear el entorno virtual
        pause
        exit /b 1
    )
)

REM Activar entorno virtual
echo Activando entorno virtual...
call venv\Scripts\activate.bat

REM Instalar dependencias si no están instaladas
if not exist "venv\Lib\site-packages\streamlit" (
    echo Instalando dependencias...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Error: No se pudieron instalar las dependencias
        pause
        exit /b 1
    )
)

REM Ejecutar la aplicación
echo.
echo Iniciando simulador...
echo La aplicacion se abrira en tu navegador automaticamente.
echo Si no se abre, ve a: http://localhost:8501
echo.
echo Presiona Ctrl+C para detener la aplicacion.
echo.

streamlit run app.py

pause 