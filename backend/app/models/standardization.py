"""
Modelo de Histórico de Padronização
"""
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class StandardizationHistory(Base):
    """Histórico de padronizações realizadas"""
    
    __tablename__ = "standardization_history"
    
    id = Column(Integer, primary_key=True, index=True)
    original_text = Column(Text, nullable=False)
    standardized_text = Column(Text, nullable=False)
    category = Column(String(100))
    confidence = Column(Float)
    suggestions = Column(JSON)
    metadata = Column(JSON)
    user_id = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<StandardizationHistory(id={self.id}, category={self.category})>"
