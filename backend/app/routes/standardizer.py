"""
Rotas para padronização de materiais
"""
from fastapi import APIRouter, HTTPException
from typing import List
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from app.models.schemas import StandardizeRequest, StandardizeResponse
from app.services.standardizer_service import StandardizerService

router = APIRouter()
standardizer = StandardizerService()


@router.post("/", response_model=StandardizeResponse)
async def standardize_material(request: StandardizeRequest):
    """
    Padronizar descrição de material
    
    - **description**: Descrição do material a ser padronizada
    - **category_hint**: Dica de categoria (opcional)
    - **apply_suggestions**: Aplicar sugestões automaticamente
    """
    try:
        result = standardizer.standardize(
            description=request.description,
            category_hint=request.category_hint,
            apply_suggestions=request.apply_suggestions
        )
        return StandardizeResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/batch", response_model=List[StandardizeResponse])
async def standardize_batch(descriptions: List[str]):
    """
    Padronizar múltiplas descrições em lote
    
    - **descriptions**: Lista de descrições a serem padronizadas
    """
    try:
        results = standardizer.batch_standardize(descriptions)
        return [StandardizeResponse(**r) for r in results if 'error' not in r]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/categories")
async def get_categories():
    """Listar categorias disponíveis"""
    return {
        "categories": [
            "FIXADOR",
            "TUBULAÇÃO",
            "METALÚRGICO",
            "ELÉTRICO",
            "MECÂNICO",
            "HIDRÁULICO",
            "GERAL"
        ]
    }


@router.get("/materials")
async def get_material_types():
    """Listar tipos de materiais disponíveis"""
    return {
        "materials": [
            "AÇO",
            "AÇO INOXIDÁVEL",
            "AÇO GALVANIZADO",
            "AÇO CARBONO",
            "ALUMÍNIO",
            "BRONZE",
            "LATÃO",
            "COBRE",
            "PLÁSTICO",
            "PVC",
            "POLIPROPILENO",
            "NYLON"
        ]
    }
