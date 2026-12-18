"""
Schemas Pydantic para validação de dados
"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List, Dict, Any
from datetime import datetime


class StandardizeRequest(BaseModel):
    """Request para padronização"""
    description: str = Field(..., min_length=3, max_length=500, description="Descrição do material")
    category_hint: Optional[str] = Field(None, description="Dica de categoria")
    apply_suggestions: bool = Field(True, description="Aplicar sugestões automaticamente")
    
    @field_validator('description')
    @classmethod
    def validate_description(cls, v):
        if not v or v.strip() == "":
            raise ValueError("Descrição não pode estar vazia")
        return v.strip()


class StandardizeResponse(BaseModel):
    """Response da padronização"""
    original: str
    standardized: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    category: str
    material_type: Optional[str] = None
    specification: Optional[str] = None
    material_composition: Optional[str] = None
    dimensions: Optional[str] = None
    finish: Optional[str] = None
    suggestions: List[str] = []
    metadata: Dict[str, Any] = {}
    
    class Config:
        json_schema_extra = {
            "example": {
                "original": "parafuso sextavado m10 x 50mm aço inox",
                "standardized": "FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL - M10 X 50MM",
                "confidence": 0.95,
                "category": "FIXADOR",
                "material_type": "PARAFUSO",
                "specification": "SEXTAVADO",
                "material_composition": "AÇO INOXIDÁVEL",
                "dimensions": "M10 X 50MM",
                "finish": "",
                "suggestions": ["Acabamento não informado; confirmar se aplicável"],
                "metadata": {
                    "norm": "PDM-2024",
                    "validated": True,
                    "dama_compliant": True,
                    "pdm_compliant": True
                }
            }
        }


class MaterialCreate(BaseModel):
    """Schema para criação de material"""
    original_description: str
    standardized_description: str
    category: str
    material_type: Optional[str] = None
    specification: Optional[str] = None
    material_composition: Optional[str] = None
    dimensions: Optional[str] = None
    finish: Optional[str] = None
    confidence_score: float = 0.0


class MaterialResponse(BaseModel):
    """Response de material"""
    id: int
    original_description: str
    standardized_description: str
    category: str
    material_type: Optional[str]
    specification: Optional[str]
    material_composition: Optional[str]
    dimensions: Optional[str]
    finish: Optional[str]
    confidence_score: float
    norm_applied: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class HealthResponse(BaseModel):
    """Response de health check"""
    status: str
    version: str
    timestamp: datetime
