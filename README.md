# Batch Processing Pipeline

## Descripción
Este proyecto implementa un pipeline de procesamiento de datos por lotes (Batch Processing) utilizando Python. Simula un sistema financiero que procesa transacciones diariamente, genera reportes en Excel y envía notificaciones por correo electrónico.

## Arquitectura
El sistema sigue una arquitectura ETL (Extract, Transform, Load) orquestada por un planificador (scheduler).

1. **Ingesta**: Genera datos transaccionales simulados utilizando `Faker`.
2. **Procesamiento**:
   - Filtra transacciones completadas.
   - Agrupa transacciones por categoría.
   - Calcula métricas globales (volumen total, conteo, transacción más grande).
3. **Reporte**: Genera un archivo Excel con múltiples hojas (Resumen, Estadísticas, Detalle).
4. **Notificación**: Simula el envío de un correo electrónico confirmando el éxito del proceso.
5. **Orquestación**: Un script principal coordina la ejecución en intervalos definidos.

## Estructura del Proyecto
```text
/
├── src/
│   ├── main.py              # Punto de entrada y planificador (Scheduler)
│   ├── etl/
│   │   ├── ingest.py        # Generación de datos mock y carga
│   │   ├── process.py       # Lógica de procesamiento y agregación
│   │   └── report.py        # Generación de reportes Excel
│   └── utils/
│       └── notifications.py # Utilidad de simulación de notificaciones
├── data/
│   ├── raw/                 # Datos crudos (CSV generados)
│   └── reports/             # Reportes finales (Excel)
├── logs/                    # Logs de ejecución
└── requirements.txt         # Dependencias del proyecto
```

## Instalación

1. **Clonar el repositorio** (o descargar los archivos):
   ```bash
   git clone <url-del-repositorio>
   cd "Pipeline de Procesamiento de Datos por Lotes"
   ```

2. **Instalar dependencias**:
   Se recomienda usar un entorno virtual.
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Para ejecutar el pipeline:

```bash
python src/main.py
```

El sistema:
1. Ejecutará el pipeline inmediatamente.
2. Quedará en espera (loop) y volverá a ejecutar el proceso cada 30 segundos (configurable en `src/main.py`).

Puede detener la ejecución con `Ctrl + C`.

## Verificación de Resultados
- **Reportes**: Revise la carpeta `data/reports/` para ver los archivos Excel generados.
- **Logs**: Revise `logs/pipeline.log` para ver el historial de ejecuciones.
