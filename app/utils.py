import os
from pathlib import Path
import json

def ensure_upload_folder(path):
    Path(path).mkdir(parents=True, exist_ok=True)
    return path
