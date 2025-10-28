#!/bin/bash
# Script para ejecutar el dashboard de FacturIA 2.0

echo "🚀 Iniciando Dashboard de FacturIA 2.0..."
echo ""

# Ir al directorio del proyecto
cd /mnt/c/Users/Samsung/Documents/Proyectos/FacturIA-2.0

# Activar entorno virtual
echo "📦 Activando entorno virtual..."
source venv/bin/activate

# Verificar que streamlit esté instalado
if ! command -v streamlit &> /dev/null; then
    echo "⚠️  Streamlit no está instalado. Instalando..."
    pip install -q streamlit
fi

# Ejecutar dashboard
echo "🎯 Ejecutando dashboard..."
echo ""
echo "✅ Dashboard iniciándose en: http://localhost:8501"
echo "📝 Página de revisión disponible en el sidebar"
echo ""
echo "Para detener: presiona Ctrl+C"
echo ""

streamlit run src/dashboard/app.py
