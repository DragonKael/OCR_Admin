# Placeholder worker that would be triggered by Celery/RQ
import os
import pytesseract
from PIL import Image
import hashlib

def process_image(filepath):
    # Basic OCR pipeline example
    try:
        text = pytesseract.image_to_string(Image.open(filepath), lang='spa')
    except Exception as e:
        raise

    # crude extraction example (improve with regexes)
    return text

def hash_file(filepath):
    h = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()
