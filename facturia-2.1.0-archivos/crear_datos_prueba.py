#!/usr/bin/env python3
"""
Script para crear datos de prueba en FacturIA 2.0
"""
import sys
from pathlib import Path
from datetime import datetime, timedelta
import random

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent))

from src.database import get_database, crear_transaccion
from src.database.models import TipoTransaccion, OrigenArchivo
from loguru import logger

logger.remove()
logger.add(sys.stderr, level="INFO")


def crear_datos_prueba():
    """Crea transacciones de prueba en la base de datos"""

    print("\n" + "="*60)
    print("🎲 Creando Datos de Prueba - FacturIA 2.0")
    print("="*60 + "\n")

    db = get_database()

    # Datos de prueba - Ingresos
    ingresos_prueba = [
        {
            "tipo": TipoTransaccion.INGRESO,
            "categoria": "sueldo",
            "monto": 500000.00,
            "fecha_transaccion": datetime.now() - timedelta(days=25),
            "emisor_receptor": "EMPRESA SA",
            "descripcion": "Sueldo octubre 2025",
            "numero_comprobante": "REC-001-2025-10",
            "origen": OrigenArchivo.PDF,
            "archivo_origen": "recibo_sueldo_oct.pdf",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.95,
            "persona": "Juan Perez"
        },
        {
            "tipo": TipoTransaccion.INGRESO,
            "categoria": "cobro_servicios",
            "monto": 35000.00,
            "fecha_transaccion": datetime.now() - timedelta(days=20),
            "emisor_receptor": "CLIENTE PACIENTE",
            "descripcion": "Atención médica consulta externa",
            "numero_comprobante": "00123",
            "origen": OrigenArchivo.IMAGEN,
            "archivo_origen": "comprobante_atencion.jpg",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.88,
            "requiere_revision": True,
            "persona": "Maria Rodriguez"
        },
        {
            "tipo": TipoTransaccion.INGRESO,
            "categoria": "deposito",
            "monto": 15200.50,
            "fecha_transaccion": datetime.now() - timedelta(days=15),
            "emisor_receptor": "BANCO NACION",
            "descripcion": "Depósito en cuenta",
            "numero_comprobante": None,
            "origen": OrigenArchivo.IMAGEN,
            "archivo_origen": "deposito_banco.jpg",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.92,
            "persona": "General"
        },
        {
            "tipo": TipoTransaccion.INGRESO,
            "categoria": "ventas",
            "monto": 48000.00,
            "fecha_transaccion": datetime.now() - timedelta(days=10),
            "emisor_receptor": "CLIENTE EMPRESA XYZ",
            "descripcion": "Venta de productos",
            "numero_comprobante": "FAC-A-0001-00125",
            "origen": OrigenArchivo.PDF,
            "archivo_origen": "factura_venta.pdf",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.97,
            "persona": "Juan Perez"
        }
    ]

    # Datos de prueba - Egresos
    egresos_prueba = [
        {
            "tipo": TipoTransaccion.EGRESO,
            "categoria": "factura_servicios",
            "monto": 29850.50,
            "fecha_transaccion": datetime.now() - timedelta(days=18),
            "emisor_receptor": "EDENOR S.A.",
            "descripcion": "Factura de luz octubre 2025",
            "numero_comprobante": "0025-12345678",
            "origen": OrigenArchivo.PDF,
            "archivo_origen": "factura_edenor.pdf",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.99,
            "persona": "General"
        },
        {
            "tipo": TipoTransaccion.EGRESO,
            "categoria": "supermercado",
            "monto": 12450.00,
            "fecha_transaccion": datetime.now() - timedelta(days=12),
            "emisor_receptor": "CARREFOUR",
            "descripcion": "Compra semanal supermercado",
            "numero_comprobante": "TICKET-789456",
            "origen": OrigenArchivo.IMAGEN,
            "archivo_origen": "ticket_carrefour.jpg",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.85,
            "requiere_revision": True,
            "persona": "Maria Rodriguez"
        },
        {
            "tipo": TipoTransaccion.EGRESO,
            "categoria": "combustible",
            "monto": 8500.00,
            "fecha_transaccion": datetime.now() - timedelta(days=8),
            "emisor_receptor": "YPF",
            "descripcion": "Carga de combustible nafta super",
            "numero_comprobante": "YPF-45612",
            "origen": OrigenArchivo.IMAGEN,
            "archivo_origen": "ticket_ypf.jpg",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.91,
            "persona": "Juan Perez"
        },
        {
            "tipo": TipoTransaccion.EGRESO,
            "categoria": "salud",
            "monto": 5600.00,
            "fecha_transaccion": datetime.now() - timedelta(days=5),
            "emisor_receptor": "FARMACIA DEL PUEBLO",
            "descripcion": "Compra de medicamentos",
            "numero_comprobante": "F-123456",
            "origen": OrigenArchivo.IMAGEN,
            "archivo_origen": "ticket_farmacia.jpg",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.87,
            "persona": "Maria Rodriguez"
        },
        {
            "tipo": TipoTransaccion.EGRESO,
            "categoria": "alquiler",
            "monto": 120000.00,
            "fecha_transaccion": datetime.now() - timedelta(days=28),
            "emisor_receptor": "INMOBILIARIA CENTRAL",
            "descripcion": "Alquiler octubre 2025",
            "numero_comprobante": "ALQ-2025-10",
            "origen": OrigenArchivo.PDF,
            "archivo_origen": "recibo_alquiler.pdf",
            "procesado_por_ia": True,
            "confianza_clasificacion": 0.98,
            "persona": "General"
        },
        {
            "tipo": TipoTransaccion.EGRESO,
            "categoria": "entretenimiento",
            "monto": 3500.00,
            "fecha_transaccion": datetime.now() - timedelta(days=3),
            "emisor_receptor": "NETFLIX",
            "descripcion": "Suscripción mensual Netflix",
            "numero_comprobante": None,
            "origen": OrigenArchivo.CSV,
            "archivo_origen": "extracto_tarjeta.csv",
            "procesado_por_ia": False,
            "confianza_clasificacion": None,
            "persona": "General"
        }
    ]

    # Insertar todas las transacciones
    with db.get_session() as session:
        total = 0

        print("📥 Creando ingresos...")
        for datos in ingresos_prueba:
            try:
                crear_transaccion(session, datos)
                total += 1
                print(f"  ✓ {datos['descripcion']}")
            except Exception as e:
                print(f"  ✗ Error: {e}")

        print("\n📤 Creando egresos...")
        for datos in egresos_prueba:
            try:
                crear_transaccion(session, datos)
                total += 1
                print(f"  ✓ {datos['descripcion']}")
            except Exception as e:
                print(f"  ✗ Error: {e}")

    print(f"\n✅ {total} transacciones de prueba creadas exitosamente!")
    print("\n📊 Resumen:")
    print(f"   - Ingresos: {len(ingresos_prueba)}")
    print(f"   - Egresos: {len(egresos_prueba)}")
    print(f"   - Total: {total}")
    print("\n🎉 Listo! Ahora puedes probar el dashboard y la interfaz de revisión\n")


if __name__ == "__main__":
    crear_datos_prueba()
