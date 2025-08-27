# GCP Infrastructure - Día 1: Configuración Avanzada
**Prueba Técnica para Turing IA - Alejandro Esquivel**

## Descripción del Proyecto
Implementación de infraestructura serverless en Google Cloud Platform que incluye:
- Cloud Storage con políticas de ciclo de vida
- Cloud Function para procesamiento automatizado de archivos
- Sistema de logging estructurado

## Arquitectura Implementada
Cloud Storage → Eventarc → Cloud Function → Cloud Logging
## Componentes

### Cloud Storage Bucket
- **Nombre:** turing-storage-alejandro-esquivel-27-08-25
- **Región:** us-east1
- **Funcionalidad:** Almacenamiento con lifecycle policies

### Cloud Function
- **Runtime:** Python 3.11
- **Trigger:** Storage object finalized events
- **Funcionalidad:** Procesamiento de metadatos

## Archivos del Proyecto
- `main.py`: Cloud Function principal
- `requirements.txt`: Dependencias Python
- `README.md`: Documentación del proyecto

---
**Autor:** Alejandro Valentin Esquivel Sanchez - Agosto 2025
