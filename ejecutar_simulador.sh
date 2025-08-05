#!/bin/bash

echo "========================================"
echo "   Simulador OH-TB - Casos Clínicos"
echo "========================================"
echo

# Verificar si existe el entorno virtual
if [ ! -d "venv" ]; then
    echo "Creando entorno virtual..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Error: No se pudo crear el entorno virtual"
        exit 1
    fi
fi

# Activar entorno virtual
echo "Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias si no están instaladas
if [ ! -d "venv/lib/python*/site-packages/streamlit" ]; then
    echo "Instalando dependencias..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "Error: No se pudieron instalar las dependencias"
        exit 1
    fi
fi

# Ejecutar la aplicación
echo
echo "Iniciando simulador..."
echo "La aplicación se abrirá en tu navegador automáticamente."
echo "Si no se abre, ve a: http://localhost:8501"
echo
echo "Presiona Ctrl+C para detener la aplicación."
echo

streamlit run app.py 