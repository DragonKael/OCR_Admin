import os
from dotenv import load_dotenv
basedir = os.path.abspath(os.path.dirname(__file__) + '/..')
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-key')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.environ.get('OCR_UPLOAD_FOLDER', os.path.join(basedir, 'static', 'uploads'))
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
