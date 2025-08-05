import streamlit as st
import json
from datetime import datetime
from casos_clinicos import obtener_casos_disponibles, obtener_caso, obtener_casos_por_categoria, obtener_casos_por_dificultad

# Configuración de la página
st.set_page_config(
    page_title="Simulador OH-TB - Casos Clínicos",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Obtener casos disponibles
CASOS_DISPONIBLES = obtener_casos_disponibles()

def inicializar_session_state():
    """Inicializa las variables de estado de la sesión"""
    if 'caso_seleccionado' not in st.session_state:
        st.session_state.caso_seleccionado = None
    if 'etapa_actual' not in st.session_state:
        st.session_state.etapa_actual = 0
    if 'puntuacion_total' not in st.session_state:
        st.session_state.puntuacion_total = 0
    if 'respuestas' not in st.session_state:
        st.session_state.respuestas = []
    if 'simulacion_completada' not in st.session_state:
        st.session_state.simulacion_completada = False
    if 'mostrar_seleccion' not in st.session_state:
        st.session_state.mostrar_seleccion = True

def mostrar_seleccion_caso():
    """Muestra la pantalla de selección de casos"""
    st.title("🏥 Simulador OH-TB")
    st.subheader("Casos Clínicos Interactivos")
    st.markdown("---")
    
    st.markdown("### 📚 Selecciona un Caso Clínico")
    st.markdown("Elige uno de los siguientes casos para practicar tus habilidades en el modelo biopsicosocial y trabajo interdisciplinario:")
    
    # Mostrar casos disponibles
    for caso_id, caso in CASOS_DISPONIBLES.items():
        with st.container():
            col1, col2, col3 = st.columns([3, 1, 1])
            
            with col1:
                st.markdown(f"**{caso['titulo']}**")
                st.markdown(f"*{caso['datos_paciente']['nombre']}, {caso['datos_paciente']['edad']} años, {caso['datos_paciente']['sexo']}*")
                st.markdown(f"**Contexto:** {caso['datos_paciente']['contexto'][:100]}...")
            
            with col2:
                st.markdown(f"**Categoría:** {caso['categoria']}")
                st.markdown(f"**Dificultad:** {caso['dificultad']}")
            
            with col3:
                if st.button(f"🎯 Seleccionar", key=f"btn_{caso_id}"):
                    st.session_state.caso_seleccionado = caso_id
                    st.session_state.mostrar_seleccion = False
                    st.session_state.etapa_actual = 0
                    st.session_state.puntuacion_total = 0
                    st.session_state.respuestas = []
                    st.session_state.simulacion_completada = False
                    st.rerun()
            
            st.markdown("---")

def mostrar_sidebar():
    """Muestra la barra lateral con información adicional"""
    st.sidebar.title("🏥 Simulador OH-TB")
    st.sidebar.markdown("---")
    
    if st.session_state.caso_seleccionado:
        caso_actual = obtener_caso(st.session_state.caso_seleccionado)
        
        st.sidebar.subheader("📚 Información del Caso")
        st.sidebar.markdown(f"**Título:** {caso_actual['titulo']}")
        st.sidebar.markdown(f"**Categoría:** {caso_actual['categoria']}")
        st.sidebar.markdown(f"**Dificultad:** {caso_actual['dificultad']}")
        st.sidebar.markdown(f"**Etapas:** {len(caso_actual['etapas'])}")
        
        if not st.session_state.simulacion_completada:
            progreso_actual = st.session_state.etapa_actual + 1
            st.sidebar.progress(progreso_actual / len(caso_actual['etapas']))
            st.sidebar.markdown(f"**Progreso:** {progreso_actual}/{len(caso_actual['etapas'])}")
            
            if st.session_state.respuestas:
                puntuacion_actual = sum(r['puntuacion'] for r in st.session_state.respuestas)
                puntuacion_maxima_actual = len(st.session_state.respuestas) * 3
                st.sidebar.metric(
                    "Puntuación Actual",
                    f"{puntuacion_actual}/{puntuacion_maxima_actual}"
                )
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("🎯 Objetivos de Aprendizaje")
    st.sidebar.markdown("""
    • Modelo biopsicosocial
    • Trabajo interdisciplinario
    • Comunicación efectiva
    • Promoción de salud integral
    • Coordinación con equipo de salud
    """)
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("💡 Consejos")
    st.sidebar.markdown("""
    • Lee cuidadosamente cada opción
    • Considera el contexto biopsicosocial
    • Piensa en el trabajo en equipo
    • Reconoce el rol de diferentes profesionales
    • No hay respuestas perfectas, pero sí mejores enfoques
    """)
    
    # Botón para volver a la selección
    if st.sidebar.button("🔄 Cambiar Caso"):
        st.session_state.mostrar_seleccion = True
        st.session_state.caso_seleccionado = None
        st.rerun()

def mostrar_header():
    """Muestra el encabezado de la aplicación"""
    if st.session_state.caso_seleccionado:
        caso_actual = obtener_caso(st.session_state.caso_seleccionado)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.title("🏥 Simulador OH-TB")
            st.subheader(f"Caso: {caso_actual['titulo']}")
            st.markdown("---")

def mostrar_informacion_paciente():
    """Muestra la información del paciente"""
    caso_actual = obtener_caso(st.session_state.caso_seleccionado)
    
    st.subheader("📋 Información del Paciente")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Nombre:** {caso_actual['datos_paciente']['nombre']}")
        st.markdown(f"**Edad:** {caso_actual['datos_paciente']['edad']} años")
        st.markdown(f"**Sexo:** {caso_actual['datos_paciente']['sexo']}")
        st.markdown(f"**Categoría:** {caso_actual['categoria']}")
        st.markdown(f"**Dificultad:** {caso_actual['dificultad']}")
    
    with col2:
        st.markdown("**Contexto Social:**")
        st.info(caso_actual['datos_paciente']['contexto'])
    
    st.markdown("**Motivo de Consulta:**")
    st.warning(caso_actual['motivo_consulta'])
    st.markdown("---")

def mostrar_etapa():
    """Muestra la etapa actual de la simulación"""
    caso_actual = obtener_caso(st.session_state.caso_seleccionado)
    etapa = caso_actual['etapas'][st.session_state.etapa_actual]
    
    st.subheader(f"🎯 Etapa {st.session_state.etapa_actual + 1}: {etapa['titulo']}")
    
    # Mostrar progreso
    progreso = (st.session_state.etapa_actual + 1) / len(caso_actual['etapas'])
    st.progress(progreso)
    
    # Diálogo del paciente o equipo de salud
    if 'dialogo_equipo' in etapa:
        st.markdown("**👥 Equipo de Salud:**")
        st.markdown(f"*{etapa['dialogo_equipo']}*")
        st.markdown("---")
        st.markdown("**💬 Paciente:**")
        st.markdown("*¿Cómo responderías como paciente?*")
    else:
        st.markdown("**💬 Paciente:**")
        st.markdown(f"*{etapa['dialogo_paciente']}*")
        st.markdown("---")
        st.markdown("**👥 Equipo de Salud:**")
        st.markdown("*¿Cómo responderías como profesional de salud?*")
    
    st.markdown("---")
    
    # Opciones de respuesta
    if 'dialogo_equipo' in etapa:
        st.markdown("**🤔 ¿Cómo responderías como paciente?**")
    else:
        st.markdown("**🤔 ¿Cómo responderías como profesional de salud?**")
    
    opcion_seleccionada = st.radio(
        "Selecciona tu respuesta:",
        [f"Opción {i+1}: {opcion['texto']}" for i, opcion in enumerate(etapa['opciones'])],
        key=f"etapa_{st.session_state.etapa_actual}"
    )
    
    # Botón para continuar
    if st.button("✅ Confirmar respuesta", key=f"btn_etapa_{st.session_state.etapa_actual}"):
        # Obtener índice de la opción seleccionada
        indice_seleccionado = int(opcion_seleccionada.split(":")[0].split(" ")[1]) - 1
        
        # Guardar respuesta
        st.session_state.respuestas.append({
            'etapa': st.session_state.etapa_actual,
            'opcion': indice_seleccionado,
            'puntuacion': etapa['opciones'][indice_seleccionado]['puntuacion'],
            'retroalimentacion': etapa['opciones'][indice_seleccionado]['retroalimentacion']
        })
        
        # Actualizar puntuación
        st.session_state.puntuacion_total += etapa['opciones'][indice_seleccionado]['puntuacion']
        
        # Mostrar retroalimentación
        st.success("**Retroalimentación:**")
        st.info(etapa['opciones'][indice_seleccionado]['retroalimentacion'])
        
        # Avanzar a la siguiente etapa
        if st.session_state.etapa_actual < len(caso_actual['etapas']) - 1:
            st.session_state.etapa_actual += 1
            st.rerun()
        else:
            st.session_state.simulacion_completada = True
            st.rerun()

def mostrar_resultados():
    """Muestra los resultados finales de la simulación"""
    caso_actual = obtener_caso(st.session_state.caso_seleccionado)
    
    st.subheader("🎉 ¡Simulación Completada!")
    
    # Calcular puntuación máxima posible
    puntuacion_maxima = len(caso_actual['etapas']) * 3
    
    # Mostrar puntuación
    col1, col2, col3 = st.columns(3)
    with col2:
        st.metric(
            label="Puntuación Final",
            value=f"{st.session_state.puntuacion_total}/{puntuacion_maxima}",
            delta=f"{st.session_state.puntuacion_total - puntuacion_maxima//2}"
        )
    
    # Mostrar respuestas del usuario
    st.subheader("📝 Tus Respuestas:")
    for i, respuesta in enumerate(st.session_state.respuestas):
        etapa = caso_actual['etapas'][respuesta['etapa']]
        with st.expander(f"Etapa {respuesta['etapa'] + 1}: {etapa['titulo']}"):
            st.markdown("**Tu respuesta:**")
            st.info(etapa['opciones'][respuesta['opcion']]['texto'])
            st.markdown("**Retroalimentación:**")
            st.success(etapa['opciones'][respuesta['opcion']]['retroalimentacion'])
    
    # Mostrar resumen del caso
    st.subheader("📊 Resumen del Caso")
    st.markdown(caso_actual['resumen']['descripcion'])
    
    st.markdown("**Aprendizajes Clave:**")
    for aprendizaje in caso_actual['resumen']['aprendizajes']:
        st.markdown(f"• {aprendizaje}")
    
    st.markdown("**Sugerencias para Mejorar:**")
    for sugerencia in caso_actual['resumen']['sugerencias']:
        st.markdown(f"• {sugerencia}")
    
    # Botones de acción
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🔄 Reiniciar Caso"):
            st.session_state.etapa_actual = 0
            st.session_state.puntuacion_total = 0
            st.session_state.respuestas = []
            st.session_state.simulacion_completada = False
            st.rerun()
    
    with col2:
        if st.button("📚 Nuevo Caso"):
            st.session_state.mostrar_seleccion = True
            st.session_state.caso_seleccionado = None
            st.rerun()
    
    with col3:
        if st.button("🏠 Volver al Inicio"):
            st.session_state.mostrar_seleccion = True
            st.session_state.caso_seleccionado = None
            st.rerun()

def main():
    """Función principal de la aplicación"""
    inicializar_session_state()
    
    if st.session_state.mostrar_seleccion:
        mostrar_seleccion_caso()
    else:
        mostrar_sidebar()
        mostrar_header()
        
        if not st.session_state.simulacion_completada:
            mostrar_informacion_paciente()
            mostrar_etapa()
        else:
            mostrar_resultados()

if __name__ == "__main__":
    main() 