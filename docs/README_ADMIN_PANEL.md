# Panel administrativo OCR - OCR_Admin
Este documento explica la estructura del proyecto y cómo iniciar el panel administrativo localmente.

## Requisitos
- Python 3.8+
- Redis (para cola)
- PostgreSQL
- Tesseract OCR instalado en el sistema

## Pasos rápidos
1. Crear virtualenv: `python -m venv venv && source venv/bin/activate`
2. Instalar dependencias: `pip install -r requirements.txt`
3. Copiar `.env.example` a `.env` y ajustar variables
4. Ejecutar servidor: `bash scripts/runserver.sh`
5. Ejecutar worker (Celery): `bash scripts/worker.sh`
