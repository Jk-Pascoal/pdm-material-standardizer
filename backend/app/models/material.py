"""
Modelo de Material
"""
from sqlalchemy import Column, Integer, String, DateTime, Text, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Material(Base):
    """Modelo de Material no banco de dados"""
    
    __tablename__ = "materials"
    
    id = Column(Integer, primary_key=True, index=True)
    original_description = Column(Text, nullable=False)
    standardized_description = Column(Text, nullable=False)
    category = Column(String(100), index=True)
    material_type = Column(String(100))
    specification = Column(String(200))
    material_composition = Column(String(200))
    dimensions = Column(String(200))
    finish = Column(String(100))
    confidence_score = Column(Float, default=0.0)
    norm_applied = Column(String(50), default="PDM-2024")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Material(id={self.id}, category={self.category})>"
