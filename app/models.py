from sqlalchemy import Column, String, Integer, DateTime, Enum, Text
from sqlalchemy.ext.declarative import declarative_base
import enum
import datetime

Base = declarative_base()

class ActaStatus(enum.Enum):
    PENDIENTE = 'PENDIENTE'
    FIRMADO = 'FIRMADO'
    VALIDADO = 'VALIDADO'
    RECHAZADO = 'RECHAZADO'

class Acta(Base):
    __tablename__ = 'actas'
    id = Column(Integer, primary_key=True)
    numero = Column(String(100), unique=True, nullable=False)
    nombre = Column(String(200))
    fecha_nacimiento = Column(DateTime)
    pdf_path = Column(String(1024))
    hash_sha256 = Column(String(128))
    estado = Column(Enum(ActaStatus), default=ActaStatus.PENDIENTE)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
