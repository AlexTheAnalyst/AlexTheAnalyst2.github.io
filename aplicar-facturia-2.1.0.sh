#!/bin/bash
# Script para aplicar FacturIA 2.1.0 mejoras
# Ejecuta esto en tu repositorio local de FacturIA-2.0

set -e  # Salir si hay error

echo "🚀 Aplicando mejoras de FacturIA 2.1.0"
echo ""

# Verificar que estamos en un repositorio FacturIA-2.0
if [ ! -f "main.py" ] || [ ! -d "src/database" ]; then
    echo "❌ Error: No estás en el directorio de FacturIA-2.0"
    echo "   Ve al directorio correcto y ejecuta este script de nuevo"
    exit 1
fi

echo "📦 Descargando patch..."
curl -L -o /tmp/facturia-v2.1.0.patch "https://raw.githubusercontent.com/SilvanoPuccini/SilvanoPucciniTheAnalyst.github.io/main/facturia-v2.1.0.patch"

if [ ! -f "/tmp/facturia-v2.1.0.patch" ]; then
    echo "❌ Error: No se pudo descargar el patch"
    echo ""
    echo "📝 ALTERNATIVA: Descarga manualmente desde:"
    echo "   https://github.com/SilvanoPuccini/SilvanoPucciniTheAnalyst.github.io/raw/main/facturia-v2.1.0.patch"
    echo ""
    echo "   Luego ejecuta:"
    echo "   git apply /ruta/al/facturia-v2.1.0.patch"
    exit 1
fi

echo "✅ Patch descargado"
echo ""
echo "📝 Aplicando cambios..."

# Aplicar el patch
git apply /tmp/facturia-v2.1.0.patch

if [ $? -eq 0 ]; then
    echo "✅ Patch aplicado correctamente"
    echo ""
    echo "📁 Archivos modificados:"
    git status --short | head -15
    echo ""
    echo "🎯 Próximos pasos:"
    echo ""
    echo "1. Revisa los cambios:"
    echo "   git status"
    echo ""
    echo "2. Haz commit:"
    echo "   git add -A"
    echo "   git commit -m 'Agregar interfaz de revisión manual y soporte multi-persona v2.1.0'"
    echo ""
    echo "3. Push a GitHub:"
    echo "   git push origin main"
    echo ""
    echo "4. Prueba el dashboard:"
    echo "   bash run_dashboard.sh"
    echo ""
else
    echo "❌ Error al aplicar el patch"
    echo "   Puede haber conflictos. Revisa manualmente."
fi
