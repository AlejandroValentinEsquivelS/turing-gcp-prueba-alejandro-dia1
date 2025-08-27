import functions_framework
from google.cloud import logging
import json
from datetime import datetime

# Configurar logging
logging_client = logging.Client()
logger = logging_client.logger("file-processor-turing")

@functions_framework.cloud_event
def process_file_upload(cloud_event):
    try:
        # Extraer información del evento
        data = cloud_event.data
        
        # Obtener metadatos del archivo
        file_name = data.get('name', 'unknown')
        bucket_name = data.get('bucket', 'unknown')
        file_size = data.get('size', 0)
        content_type = data.get('contentType', 'unknown')
        time_created = data.get('timeCreated', 'unknown')
        
        # Preparar información para logging
        file_info = {
            'evento': 'archivo_subido',
            'archivo': file_name,
            'bucket': bucket_name,
            'tamaño_bytes': int(file_size),
            'tipo_contenido': content_type,
            'fecha_creacion': time_created,
            'procesado_en': datetime.now().isoformat()
        }
        
        # Registrar en Cloud Logging
        logger.log_struct(file_info, severity='INFO')
        
        print(f"✓ Archivo procesado: {file_name} ({file_size} bytes)")
        return {'status': 'success', 'archivo': file_name}
        
    except Exception as e:
        error_info = {
            'evento': 'error_procesamiento',
            'error': str(e),
            'datos_evento': str(cloud_event.data),
            'timestamp': datetime.now().isoformat()
        }
        logger.log_struct(error_info, severity='ERROR')
        print(f"✗ Error procesando archivo: {e}")
        return {'status': 'error', 'mensaje': str(e)}
