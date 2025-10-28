# FacturIA 2.0 - Instrucciones del Dashboard

## 🚀 Cómo Ejecutar el Dashboard

### 1. Activar el entorno virtual

```bash
cd /mnt/c/Users/Samsung/Documents/Proyectos/FacturIA-2.0
source venv/bin/activate
```

### 2. Ejecutar Streamlit

```bash
streamlit run src/dashboard/app.py
```

El dashboard se abrirá automáticamente en tu navegador en: `http://localhost:8501`

## 📝 Nuevas Funcionalidades

### ✨ Interfaz de Revisión Manual

Ahora tienes una **nueva página** en el dashboard para revisar y editar transacciones:

1. En el sidebar del dashboard, verás: **"📝 Revisar Transacciones"**
2. Click en esa página para acceder a la interfaz de revisión
3. Aquí podrás:
   - ✅ Ver todas las transacciones procesadas
   - ✅ Filtrar por estado (Requieren revisión, Editadas, Solo IA)
   - ✅ Ver la imagen original del documento (cuando esté disponible)
   - ✅ Editar todos los campos de una transacción
   - ✅ Marcar transacciones como "Requiere revisión"
   - ✅ Filtrar por persona
   - ✅ Ver badges de estado (🤖 IA, ✏️ Editado, ⚠️ Revisar)

### 🆕 Soporte Multi-Persona

El sistema ahora soporta múltiples personas:

- **Campo "Persona"** en todas las transacciones (ej: "General", "Juan Perez", "Maria Rodriguez")
- **Filtro por persona** en el dashboard principal y en la interfaz de revisión
- **Historial de ediciones** - se registra fecha de última edición y si fue editado manualmente

### 📊 Dashboard Principal Mejorado

- La tabla de transacciones ahora incluye la columna **"Persona"**
- Nuevo filtro en el sidebar para buscar por persona
- Todos los datos actualizados con el nuevo esquema

## 🎲 Datos de Prueba

Ya se crearon **10 transacciones de prueba** con el nuevo esquema:

- **4 Ingresos**: Sueldo, Cobro servicios, Depósito, Ventas
- **6 Egresos**: Luz, Supermercado, Combustible, Salud, Alquiler, Entretenimiento
- **3 Personas diferentes**: Juan Perez, Maria Rodriguez, General
- **2 transacciones marcadas** para revisión

## 🔍 Cómo Probar la Interfaz de Revisión

1. Ejecuta el dashboard: `streamlit run src/dashboard/app.py`
2. En el sidebar, click en **"📝 Revisar Transacciones"**
3. Verás las 10 transacciones en la tabla
4. Prueba los filtros:
   - Filtrar por "Requieren revisión" (2 transacciones)
   - Filtrar por persona: escribe "Juan" o "Maria"
5. Para editar una transacción:
   - Ingresa el ID en el campo de número (ej: 1, 2, 3...)
   - Click en **"🔍 Cargar Transacción"**
   - Aparecerá el formulario de edición
   - Modifica los campos que quieras
   - Click en **"💾 Guardar Cambios"**
   - ¡La transacción se actualizará con la marca de "editado_manualmente"!

## 📈 Próximas Mejoras Planeadas

1. ✅ **Interfaz de revisión manual** - ¡COMPLETADA!
2. 🚧 **Dashboard v2 profesional** - Con time series, predicciones, heat maps
3. 🚧 **Filtros avanzados** - Rangos de montos, fechas personalizadas
4. 🚧 **Exportar a Excel/PDF** - Con gráficos y formato profesional
5. 🚧 **Reportes automáticos por email** - Configurables por período
6. 🚧 **Modo oscuro** - Toggle en el sidebar
7. 🚧 **OCR mejorado** - Pre-procesamiento de imágenes

## 🆘 Solución de Problemas

### El dashboard no inicia
```bash
# Verificar que el venv esté activado
source venv/bin/activate

# Verificar instalación de paquetes
pip list | grep streamlit

# Si falta algo, reinstalar
pip install -r requirements.txt
```

### No aparece la página de revisión
- Verifica que exista el archivo: `src/dashboard/pages/1_📝_Revisar_Transacciones.py`
- Reinicia Streamlit (Ctrl+C y volver a ejecutar)

### No hay datos
```bash
# Ejecutar el script de datos de prueba
python crear_datos_prueba.py
```

## 📝 Notas Importantes

- Todas las transacciones editadas manualmente se marcan con `editado_manualmente = True`
- Se registra la `fecha_ultima_edicion` automáticamente
- Los filtros se aplican en tiempo real
- El dashboard se actualiza automáticamente al guardar cambios
- La base de datos SQLite está en: `facturia2.db`

---

**FacturIA 2.0** - Sistema de Gestión Financiera Automatizado con IA
