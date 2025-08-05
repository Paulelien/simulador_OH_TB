#!/usr/bin/env python3
"""
Script de configuración para el Simulador OH-TB
"""

import os
import sys
import subprocess
import platform

def verificar_python():
    """Verifica que Python esté instalado y sea compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Se requiere Python 3.8 o superior")
        print(f"   Versión actual: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detectado")
    return True

def crear_entorno_virtual():
    """Crea un entorno virtual para el proyecto"""
    if os.path.exists("venv"):
        print("✅ Entorno virtual ya existe")
        return True
    
    print("🔧 Creando entorno virtual...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Entorno virtual creado exitosamente")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error al crear el entorno virtual")
        return False

def instalar_dependencias():
    """Instala las dependencias del proyecto"""
    print("📦 Instalando dependencias...")
    
    # Determinar el comando de pip según el sistema operativo
    if platform.system() == "Windows":
        pip_cmd = os.path.join("venv", "Scripts", "pip")
    else:
        pip_cmd = os.path.join("venv", "bin", "pip")
    
    try:
        subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencias instaladas exitosamente")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error al instalar dependencias")
        return False

def mostrar_instrucciones():
    """Muestra las instrucciones para ejecutar la aplicación"""
    print("\n" + "="*50)
    print("🎉 ¡Configuración completada!")
    print("="*50)
    
    print("\n📋 Para ejecutar la aplicación:")
    
    if platform.system() == "Windows":
        print("1. Activar el entorno virtual:")
        print("   venv\\Scripts\\activate")
        print("\n2. Ejecutar Streamlit:")
        print("   streamlit run app.py")
    else:
        print("1. Activar el entorno virtual:")
        print("   source venv/bin/activate")
        print("\n2. Ejecutar Streamlit:")
        print("   streamlit run app.py")
    
    print("\n3. Abrir en el navegador:")
    print("   http://localhost:8501")
    
    print("\n" + "="*50)

def main():
    """Función principal del script de configuración"""
    print("🏥 Configurando Simulador OH-TB")
    print("="*50)
    
    # Verificar Python
    if not verificar_python():
        sys.exit(1)
    
    # Crear entorno virtual
    if not crear_entorno_virtual():
        sys.exit(1)
    
    # Instalar dependencias
    if not instalar_dependencias():
        sys.exit(1)
    
    # Mostrar instrucciones
    mostrar_instrucciones()

if __name__ == "__main__":
    main() 