import streamlit as st

# ---------------- Datos ----------------
CATEGORIES = {
    "Cumplimiento de objetivos": [
        "¿El colaborador cumple con los objetivos establecidos en su plan de trabajo?",
        "¿Entrega los proyectos o tareas dentro de los plazos definidos?",
        "¿Alcanza los indicadores clave de desempeño (KPI) asignados a su rol?",
        "¿Demuestra constancia en el cumplimiento de metas a corto y mediano plazo?",
        "¿Contribuye al logro de objetivos del equipo o área en la que participa?",
        "¿Supera o mejora los resultados esperados en su puesto?",
        "¿Adapta sus esfuerzos cuando hay cambios en las prioridades o metas?"
    ],
    "Calidad de trabajo": [
        "¿El colaborador demuestra desempeño sólido en la calidad de trabajo?",
        "¿Cumple con los estándares esperados?",
        "¿Muestra iniciativa para mejorar?",
        "¿Mantiene consistencia y calidad?",
        "¿Recibe retroalimentación y actúa para mejorar?"
    ],
    "Colaboración y trabajo en equipo": [
        "¿Participa activamente en el equipo?",
        "¿Respeta ideas y opiniones de otros?",
        "¿Contribuye al ambiente positivo de trabajo?",
        "¿Apoya a compañeros cuando lo necesitan?",
        "¿Fomenta cooperación y confianza?"
    ],
    "Innovación y mejora continua": [
        "¿Propone nuevas ideas?",
        "¿Busca mejorar procesos?",
        "¿Implementa soluciones creativas?",
        "¿Se adapta a nuevas tecnologías?",
        "¿Promueve la innovación?"
    ],
    "Liderazgo y gestión efectiva": [
        "¿Motiva al equipo?",
        "¿Asigna tareas de forma clara?",
        "¿Supervisa y acompaña adecuadamente?",
        "¿Toma decisiones responsables?",
        "¿Resuelve conflictos de forma justa?"
    ],
    "Comunicación": [
        "¿Expresa ideas con claridad?",
        "¿Escucha activamente?",
        "¿Mantiene comunicación abierta?",
        "¿Usa canales adecuados?",
        "¿Retroalimenta de forma constructiva?"
    ]
}

RESPUESTAS = ["Excelente", "Neutral", "Malo"]

# ---------------- Estado ----------------
if "logueado" not in st.session_state:
    st.session_state.logueado = False
if "usuario" not in st.session_state:
    st.session_state.usuario = ""
if "categoria_index" not in st.session_state:
    st.session_state.categoria_index = 0
if "respuestas" not in st.session_state:
    st.session_state.respuestas = {cat: [""]*len(ques) for cat, ques in CATEGORIES.items()}
if "finalizado" not in st.session_state:
    st.session_state.finalizado = False

# ---------------- Login simbólico ----------------
if not st.session_state.logueado:
    st.title("Formulario de Evaluación")
    usuario = st.text_input("Ingresa tu nombre para continuar")
    if st.button("Iniciar Evaluación"):
        if usuario.strip() == "":
            st.warning("Por favor ingresa tu nombre")
        else:
            st.session_state.usuario = usuario.strip()
            st.session_state.logueado = True
            st.rerun()

# ---------------- Evaluación ----------------
elif st.session_state.logueado and not st.session_state.finalizado:
    st.header(f"Bienvenido/a: {st.session_state.usuario}")
    categorias = list(CATEGORIES.keys())
    cat_actual = categorias[st.session_state.categoria_index]
    preguntas = CATEGORIES[cat_actual]

    st.subheader(f"Categoría {st.session_state.categoria_index + 1}/{len(categorias)}: {cat_actual}")

    # Mostrar todas las preguntas de la categoría
    for i, pregunta in enumerate(preguntas):
        key = f"{cat_actual}_{i}"
        st.session_state.respuestas[cat_actual][i] = st.radio(
            pregunta,
            RESPUESTAS,
            key=key,
            index=RESPUESTAS.index(st.session_state.respuestas[cat_actual][i])
            if st.session_state.respuestas[cat_actual][i] else 0
        )

    # Botón Siguiente / Finalizar
    col1, col2 = st.columns(2)
    with col1:
        if st.session_state.categoria_index > 0:
            if st.button("Anterior"):
                st.session_state.categoria_index -= 1
                st.rerun()
    with col2:
        if st.session_state.categoria_index < len(categorias) - 1:
            if st.button("Siguiente"):
                st.session_state.categoria_index += 1
                st.rerun()
        else:
            if st.button("Finalizar Evaluación"):
                st.session_state.finalizado = True
                st.rerun()

# ---------------- Resultados ----------------
elif st.session_state.finalizado:
    st.header(f"Resultados de la Evaluación: {st.session_state.usuario}")

    for cat, respuestas in st.session_state.respuestas.items():
        counts = {r: respuestas.count(r) for r in RESPUESTAS}
        st.subheader(cat)
        st.table(counts)

    st.info(
        "Interpretación:\n"
        "- Excelente: Desempeño sobresaliente y consistente.\n"
        "- Neutral: Áreas de mejora que requieren acompañamiento.\n"
        "- Malo: Bajo nivel de cumplimiento que debe atenderse con plan específico."
    )

    if st.button("Reiniciar Evaluación"):
        st.session_state.categoria_index = 0
        st.session_state.respuestas = {cat: [""]*len(ques) for cat, ques in CATEGORIES.items()}
        st.session_state.finalizado = False
        st.session_state.usuario = ""
        st.session_state.logueado = False
        st.rerun()
