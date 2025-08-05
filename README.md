# 🏥 Simulador OH-TB - Casos Clínicos Interactivos

## Descripción

Simulador educativo interactivo desarrollado en Streamlit para estudiantes de técnico en enfermería y carreras del área de la salud. El simulador presenta casos clínicos realistas sobre pacientes con consumo problemático de alcohol o tabaco, permitiendo a los estudiantes practicar habilidades de comunicación y intervención en salud.

## Características

- **Casos clínicos realistas**: Basados en situaciones reales de la práctica clínica
- **Interacción paso a paso**: El estudiante debe tomar decisiones en cada etapa del caso
- **Retroalimentación inmediata**: Cada respuesta incluye retroalimentación pedagógica
- **Sistema de puntuación**: Evalúa el desempeño del estudiante
- **Interfaz intuitiva**: Diseño moderno y fácil de usar
- **Múltiples opciones de respuesta**: Cada etapa ofrece 3 opciones con diferentes niveles de adecuación

## Caso Clínico Incluido

### "El Sr. Carlos y su relación con el alcohol"
- **Paciente**: Carlos Mendoza, 45 años, conductor de camión
- **Situación**: Consumo regular de alcohol para manejar el estrés laboral
- **Objetivos de aprendizaje**: 
  - Establecer relación terapéutica
  - Explorar consumo de alcohol sin juzgar
  - Identificar consecuencias para la salud
  - Promover cambios de hábitos de forma constructiva

## Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   git clone [URL_DEL_REPOSITORIO]
   cd Simulador-OH-TB
   ```

2. **Crear un entorno virtual (recomendado)**
   ```bash
   python -m venv venv
   
   # En Windows:
   venv\Scripts\activate
   
   # En macOS/Linux:
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

## Uso

### Ejecutar la Aplicación

1. **Activar el entorno virtual** (si se creó uno)
   ```bash
   # En Windows:
   venv\Scripts\activate
   
   # En macOS/Linux:
   source venv/bin/activate
   ```

2. **Ejecutar Streamlit**
   ```bash
   streamlit run app.py
   ```

3. **Abrir en el navegador**
   - La aplicación se abrirá automáticamente en `http://localhost:8501`
   - Si no se abre automáticamente, copia y pega la URL en tu navegador

### Cómo Usar el Simulador

1. **Leer la información del paciente**: Revisa los datos demográficos y el contexto social
2. **Analizar el motivo de consulta**: Entiende por qué el paciente acude al centro de salud
3. **Progresar por etapas**: En cada etapa, lee el diálogo del paciente
4. **Seleccionar respuesta**: Elige una de las 3 opciones disponibles
5. **Recibir retroalimentación**: Lee la retroalimentación pedagógica
6. **Continuar**: Avanza a la siguiente etapa hasta completar el caso
7. **Revisar resultados**: Al final, revisa tu puntuación y aprendizajes

## Estructura del Proyecto

```
Simulador-OH-TB/
├── app.py              # Aplicación principal de Streamlit
├── requirements.txt    # Dependencias del proyecto
├── README.md          # Documentación del proyecto
└── venv/              # Entorno virtual (se crea al instalar)
```

## Personalización

### Agregar Nuevos Casos

Para agregar nuevos casos clínicos, modifica la variable `CASO_CLINICO` en `app.py`:

1. **Datos del paciente**: Nombre, edad, sexo, contexto social
2. **Motivo de consulta**: Descripción de la situación actual
3. **Etapas**: Array de etapas con diálogos y opciones de respuesta
4. **Resumen**: Descripción, aprendizajes y sugerencias

### Estructura de una Etapa

```python
{
    "titulo": "Título de la etapa",
    "dialogo_paciente": "Texto del diálogo del paciente",
    "opciones": [
        {
            "texto": "Opción de respuesta 1",
            "retroalimentacion": "Retroalimentación para esta opción",
            "puntuacion": 3  # 1-3 puntos
        },
        # ... más opciones
    ]
}
```

## Tecnologías Utilizadas

- **Streamlit**: Framework para aplicaciones web interactivas
- **Python**: Lenguaje de programación principal
- **Pandas**: Manipulación de datos (para futuras expansiones)
- **NumPy**: Operaciones numéricas (para futuras expansiones)

## Contribuciones

Las contribuciones son bienvenidas. Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaFuncionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/NuevaFuncionalidad`)
5. Crea un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Contacto

Para preguntas o sugerencias sobre el simulador, contacta al equipo de desarrollo.

---

**Nota**: Este simulador está diseñado para fines educativos y no reemplaza la formación práctica supervisada en entornos clínicos reales. 