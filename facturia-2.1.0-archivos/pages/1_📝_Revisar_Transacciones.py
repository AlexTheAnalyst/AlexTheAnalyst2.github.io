"""
Interfaz de Revisión Manual de Transacciones
Permite revisar y editar transacciones procesadas por IA
"""
import streamlit as st
import pandas as pd
from datetime import datetime
from pathlib import Path
import sys
from PIL import Image

# Agregar el directorio raíz al path
BASE_DIR = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.database import (
    get_database,
    obtener_transacciones,
    obtener_transaccion,
    actualizar_transaccion
)
from src.config import CATEGORIAS_INGRESOS, CATEGORIAS_EGRESOS
from src.database.models import TipoTransaccion

# Configuración de la página
st.set_page_config(
    page_title="FacturIA 2.0 - Revisar Transacciones",
    page_icon="📝",
    layout="wide"
)

# CSS personalizado
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
    }
    .edited-badge {
        background-color: #FFA500;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.8em;
    }
    .ai-badge {
        background-color: #4CAF50;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.8em;
    }
    .review-badge {
        background-color: #FF5252;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.8em;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def inicializar_db():
    """Inicializa la conexión a la base de datos"""
    try:
        db = get_database()
        return db
    except Exception as e:
        st.error(f"Error al conectar con la base de datos: {e}")
        return None


def formatear_monto(monto):
    """Formatea un monto con separadores de miles"""
    return f"${monto:,.2f}".replace(",", ".")


def obtener_imagen_documento(ruta_archivo):
    """
    Obtiene la imagen del documento desde su ruta
    """
    if not ruta_archivo:
        return None

    try:
        ruta = Path(ruta_archivo)
        if ruta.exists() and ruta.suffix.lower() in ['.png', '.jpg', '.jpeg']:
            return Image.open(ruta)
    except Exception as e:
        st.warning(f"No se pudo cargar la imagen: {e}")

    return None


def mostrar_tabla_transacciones(transacciones, filtro_estado):
    """
    Muestra tabla de transacciones con opciones de selección
    """
    if not transacciones:
        st.info("No hay transacciones para mostrar")
        return None

    # Convertir a DataFrame para mostrar
    data = []
    for t in transacciones:
        # Determinar badges
        badges = []
        if t.procesado_por_ia:
            badges.append("🤖 IA")
        if t.editado_manualmente:
            badges.append("✏️ Editado")
        if t.requiere_revision:
            badges.append("⚠️ Revisar")

        badges_str = " ".join(badges) if badges else ""

        data.append({
            "ID": t.id,
            "Estado": badges_str,
            "Fecha": t.fecha_transaccion.strftime('%Y-%m-%d') if t.fecha_transaccion else "N/A",
            "Tipo": t.tipo.value.upper() if t.tipo else "N/A",
            "Categoría": t.categoria,
            "Monto": formatear_monto(t.monto),
            "Descripción": (t.descripcion[:40] + "...") if t.descripcion and len(t.descripcion) > 40 else (t.descripcion or ""),
            "Persona": t.persona or "General"
        })

    df = pd.DataFrame(data)

    # Mostrar tabla
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        height=400
    )

    # Selector de transacción para editar
    col1, col2 = st.columns([3, 1])

    with col1:
        id_seleccionado = st.number_input(
            "ID de transacción a revisar/editar",
            min_value=1,
            max_value=max([t.id for t in transacciones]),
            value=transacciones[0].id,
            step=1
        )

    with col2:
        if st.button("🔍 Cargar Transacción", type="primary"):
            return id_seleccionado

    return None


def formulario_edicion(transaccion):
    """
    Formulario para editar una transacción
    """
    st.markdown("---")
    st.subheader(f"📝 Editando Transacción #{transaccion.id}")

    # Layout en dos columnas: imagen y formulario
    col_imagen, col_form = st.columns([1, 2])

    with col_imagen:
        st.markdown("**Documento Original**")

        # Intentar mostrar la imagen
        imagen = obtener_imagen_documento(transaccion.ruta_archivo)

        if imagen:
            st.image(imagen, use_container_width=True)
        else:
            st.info(f"📄 {transaccion.archivo_origen or 'Sin archivo'}")
            if transaccion.ruta_archivo:
                st.caption(f"Ruta: {transaccion.ruta_archivo}")

        # Información adicional
        st.markdown("**Información del Archivo**")
        st.caption(f"**Origen:** {transaccion.origen.value if transaccion.origen else 'N/A'}")
        st.caption(f"**Archivo:** {transaccion.archivo_origen or 'N/A'}")

        if transaccion.email_from:
            st.caption(f"**Email de:** {transaccion.email_from}")

        if transaccion.procesado_por_ia:
            st.caption(f"🤖 Procesado por IA")
            if transaccion.confianza_clasificacion:
                confianza_pct = int(transaccion.confianza_clasificacion * 100)
                st.caption(f"Confianza: {confianza_pct}%")

        if transaccion.editado_manualmente:
            st.caption(f"✏️ Editado manualmente")
            if transaccion.fecha_ultima_edicion:
                st.caption(f"Última edición: {transaccion.fecha_ultima_edicion.strftime('%Y-%m-%d %H:%M')}")

    with col_form:
        with st.form(key=f"edit_form_{transaccion.id}"):
            st.markdown("**Datos de la Transacción**")

            # Tipo
            tipo_actual = transaccion.tipo.value if transaccion.tipo else "ingreso"
            tipo = st.selectbox(
                "Tipo de Transacción",
                options=["ingreso", "egreso"],
                index=0 if tipo_actual == "ingreso" else 1,
                key=f"tipo_{transaccion.id}"
            )

            # Categoría (actualizar según tipo)
            categorias_disponibles = CATEGORIAS_INGRESOS if tipo == "ingreso" else CATEGORIAS_EGRESOS

            # Índice de categoría actual
            try:
                idx_categoria = categorias_disponibles.index(transaccion.categoria)
            except ValueError:
                idx_categoria = 0

            categoria = st.selectbox(
                "Categoría",
                options=categorias_disponibles,
                index=idx_categoria,
                key=f"categoria_{transaccion.id}"
            )

            # Monto
            monto = st.number_input(
                "Monto",
                min_value=0.0,
                value=float(transaccion.monto),
                step=100.0,
                format="%.2f",
                key=f"monto_{transaccion.id}"
            )

            # Fecha
            fecha_actual = transaccion.fecha_transaccion.date() if transaccion.fecha_transaccion else datetime.now().date()
            fecha = st.date_input(
                "Fecha de Transacción",
                value=fecha_actual,
                key=f"fecha_{transaccion.id}"
            )

            # Persona
            persona = st.text_input(
                "Persona",
                value=transaccion.persona or "General",
                max_chars=100,
                key=f"persona_{transaccion.id}"
            )

            # Emisor/Receptor
            emisor_receptor = st.text_input(
                "Emisor/Receptor",
                value=transaccion.emisor_receptor or "",
                max_chars=200,
                key=f"emisor_{transaccion.id}"
            )

            # Descripción
            descripcion = st.text_area(
                "Descripción",
                value=transaccion.descripcion or "",
                max_chars=500,
                height=100,
                key=f"desc_{transaccion.id}"
            )

            # Número de comprobante
            numero_comprobante = st.text_input(
                "Número de Comprobante (opcional)",
                value=transaccion.numero_comprobante or "",
                max_chars=100,
                key=f"comprobante_{transaccion.id}"
            )

            # Flags de control
            col_check1, col_check2 = st.columns(2)

            with col_check1:
                requiere_revision = st.checkbox(
                    "Requiere revisión adicional",
                    value=transaccion.requiere_revision,
                    key=f"revision_{transaccion.id}"
                )

            # Botones
            col_btn1, col_btn2, col_btn3 = st.columns([2, 1, 1])

            with col_btn1:
                guardar = st.form_submit_button("💾 Guardar Cambios", type="primary")

            with col_btn2:
                cancelar = st.form_submit_button("❌ Cancelar")

            if guardar:
                return {
                    "tipo": tipo,
                    "categoria": categoria,
                    "monto": monto,
                    "fecha_transaccion": datetime.combine(fecha, datetime.min.time()),
                    "persona": persona,
                    "emisor_receptor": emisor_receptor,
                    "descripcion": descripcion,
                    "numero_comprobante": numero_comprobante if numero_comprobante else None,
                    "requiere_revision": requiere_revision,
                    "editado_manualmente": True,
                    "fecha_ultima_edicion": datetime.now()
                }

            if cancelar:
                st.rerun()

    return None


def main():
    """Función principal"""
    st.title("📝 Revisar y Editar Transacciones")
    st.markdown("Revisa las transacciones procesadas por IA y edita cuando sea necesario")

    # Inicializar DB
    db = inicializar_db()

    if db is None:
        st.error("No se pudo conectar a la base de datos")
        return

    # Sidebar con filtros
    st.sidebar.title("⚙️ Filtros")

    filtro_estado = st.sidebar.radio(
        "Filtrar por estado",
        options=["Todas", "Requieren revisión", "Editadas manualmente", "Solo IA"],
        index=0
    )

    filtro_tipo = st.sidebar.selectbox(
        "Tipo",
        options=["Todas", "Ingresos", "Egresos"],
        index=0
    )

    filtro_persona = st.sidebar.text_input(
        "Filtrar por persona",
        placeholder="General"
    )

    limite = st.sidebar.slider(
        "Cantidad de transacciones",
        min_value=10,
        max_value=500,
        value=50,
        step=10
    )

    # Botón refrescar
    if st.sidebar.button("🔄 Refrescar"):
        st.rerun()

    st.markdown("---")

    # Obtener transacciones con filtros
    with db.get_session() as session:
        tipo_map = {
            "Todas": None,
            "Ingresos": "ingreso",
            "Egresos": "egreso"
        }

        transacciones = obtener_transacciones(
            session,
            tipo=tipo_map[filtro_tipo],
            limite=limite
        )

        # Aplicar filtros adicionales
        if filtro_estado != "Todas":
            if filtro_estado == "Requieren revisión":
                transacciones = [t for t in transacciones if t.requiere_revision]
            elif filtro_estado == "Editadas manualmente":
                transacciones = [t for t in transacciones if t.editado_manualmente]
            elif filtro_estado == "Solo IA":
                transacciones = [t for t in transacciones if t.procesado_por_ia and not t.editado_manualmente]

        if filtro_persona:
            transacciones = [t for t in transacciones if t.persona and filtro_persona.lower() in t.persona.lower()]

        # Mostrar estadísticas
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Transacciones", len(transacciones))

        with col2:
            requieren_revision = sum(1 for t in transacciones if t.requiere_revision)
            st.metric("Requieren Revisión", requieren_revision)

        with col3:
            editadas = sum(1 for t in transacciones if t.editado_manualmente)
            st.metric("Editadas Manualmente", editadas)

        with col4:
            solo_ia = sum(1 for t in transacciones if t.procesado_por_ia and not t.editado_manualmente)
            st.metric("Solo IA", solo_ia)

        st.markdown("---")

        # Tabla de transacciones
        st.subheader("📋 Lista de Transacciones")
        id_para_editar = mostrar_tabla_transacciones(transacciones, filtro_estado)

        # Si se seleccionó una transacción, mostrar formulario de edición
        if id_para_editar or 'transaccion_editando' in st.session_state:
            if id_para_editar:
                st.session_state.transaccion_editando = id_para_editar

            transaccion = obtener_transaccion(session, st.session_state.transaccion_editando)

            if transaccion:
                datos_actualizados = formulario_edicion(transaccion)

                if datos_actualizados:
                    # Guardar cambios
                    try:
                        # Convertir tipo a TipoTransaccion
                        datos_actualizados['tipo'] = TipoTransaccion(datos_actualizados['tipo'])

                        exito = actualizar_transaccion(
                            session,
                            st.session_state.transaccion_editando,
                            datos_actualizados
                        )

                        if exito:
                            session.commit()
                            st.success(f"✅ Transacción #{st.session_state.transaccion_editando} actualizada correctamente")
                            del st.session_state.transaccion_editando
                            st.rerun()
                        else:
                            st.error("❌ No se pudo actualizar la transacción")

                    except Exception as e:
                        st.error(f"❌ Error al guardar: {e}")
                        session.rollback()
            else:
                st.error(f"No se encontró la transacción #{st.session_state.transaccion_editando}")

    # Footer
    st.markdown("---")
    st.caption(f"FacturIA 2.0 - Manual Review Interface | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()
