# 🚀 Guía de Despliegue - Simulador OH-TB

## 📋 Opciones de Despliegue

### **Opción 1: Streamlit Cloud (Recomendado)**

#### **Paso 1: Preparar el Repositorio**
```bash
# Inicializar Git (si no está inicializado)
git init

# Agregar todos los archivos
git add .

# Hacer commit inicial
git commit -m "Primer commit: Simulador OH-TB con casos clínicos"

# Crear repositorio en GitHub y conectar
git remote add origin https://github.com/TU_USUARIO/simulador-oh-tb.git
git branch -M main
git push -u origin main
```

#### **Paso 2: Desplegar en Streamlit Cloud**
1. **Ir a [share.streamlit.io](https://share.streamlit.io)**
2. **Iniciar sesión con GitHub**
3. **Seleccionar el repositorio** `simulador-oh-tb`
4. **Configurar:**
   - **Main file path:** `app.py`
   - **Python version:** 3.9+
5. **Hacer clic en "Deploy"**
6. **Esperar a que termine el despliegue**
7. **Compartir la URL** con los estudiantes

**URL resultante:** `https://simulador-oh-tb-XXXXX.streamlit.app`

---

### **Opción 2: Heroku**

#### **Paso 1: Instalar Heroku CLI**
```bash
# Windows
# Descargar desde: https://devcenter.heroku.com/articles/heroku-cli

# macOS
brew tap heroku/brew && brew install heroku

# Linux
curl https://cli-assets.heroku.com/install.sh | sh
```

#### **Paso 2: Desplegar**
```bash
# Iniciar sesión en Heroku
heroku login

# Crear aplicación
heroku create simulador-oh-tb

# Subir código
git push heroku main

# Abrir aplicación
heroku open
```

---

### **Opción 3: Google Cloud Platform**

#### **Paso 1: Configurar GCP**
```bash
# Instalar Google Cloud SDK
# Descargar desde: https://cloud.google.com/sdk/docs/install

# Inicializar proyecto
gcloud init

# Habilitar Cloud Run
gcloud services enable run.googleapis.com
```

#### **Paso 2: Desplegar**
```bash
# Construir y desplegar
gcloud run deploy simulador-oh-tb \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

---

## 📱 **Compartir con Estudiantes**

### **Información para los Estudiantes:**

```
🏥 Simulador OH-TB - Casos Clínicos Interactivos

📚 URL: [INSERTAR_URL_AQUI]

🎯 Objetivos:
• Practicar el modelo biopsicosocial
• Desarrollar habilidades de comunicación
• Trabajar en equipo interdisciplinario
• Aprender sobre consumo de alcohol y tabaco

📋 Casos Disponibles:
1. El Sr. Carlos - Consumo de alcohol (Intermedio)
2. La Sra. María - Consumo de tabaco (Intermedio)  
3. El Joven Diego - Consumo mixto (Avanzado)

💡 Instrucciones:
1. Abrir la URL en cualquier navegador
2. Seleccionar un caso clínico
3. Leer la información del paciente
4. Progresar por las etapas respondiendo las preguntas
5. Revisar la retroalimentación y puntuación final

🔄 Compatibilidad:
• Funciona en computadoras, tablets y celulares
• Navegadores: Chrome, Firefox, Safari, Edge
• No requiere instalación de software
```

---

## 🔧 **Mantenimiento y Actualizaciones**

### **Agregar Nuevos Casos:**
1. **Editar** `casos_clinicos.py`
2. **Agregar** nuevo caso al diccionario `CASOS_CLINICOS`
3. **Hacer commit y push:**
   ```bash
   git add .
   git commit -m "Agregar nuevo caso clínico"
   git push
   ```
4. **Streamlit Cloud se actualiza automáticamente**

### **Monitoreo:**
- **Streamlit Cloud:** Dashboard automático
- **Heroku:** `heroku logs --tail`
- **GCP:** Cloud Console

---

## 🆘 **Solución de Problemas**

### **Error: "Module not found"**
- Verificar que `requirements.txt` incluya todas las dependencias
- Revisar que `casos_clinicos.py` esté en el repositorio

### **Error: "Port already in use"**
- Verificar configuración en `Procfile` o `Dockerfile`
- Asegurar que use `$PORT` (Heroku) o `8501` (otros)

### **Error: "Streamlit not found"**
- Verificar que `streamlit` esté en `requirements.txt`
- Revisar versión de Python (3.8+)

---

## 📞 **Soporte**

Para problemas técnicos:
- **Streamlit Cloud:** [forums.streamlit.io](https://forums.streamlit.io)
- **Heroku:** [devcenter.heroku.com](https://devcenter.heroku.com)
- **GCP:** [cloud.google.com/support](https://cloud.google.com/support)

---

## 🎉 **¡Listo para Usar!**

Una vez desplegado, el simulador estará disponible 24/7 para que los estudiantes practiquen desde cualquier dispositivo con conexión a internet. 