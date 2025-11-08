"""
Rotas para gerenciamento de materiais
"""
from fastapi import APIRouter, HTTPException
from typing import List
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from app.models.schemas import MaterialResponse

router = APIRouter()

# Simulação de dados (em produção, usar banco de dados real)
materials_db = []


@router.get("/", response_model=List[MaterialResponse])
async def list_materials(skip: int = 0, limit: int = 100):
    """Listar materiais cadastrados"""
    return materials_db[skip : skip + limit]


@router.get("/{material_id}", response_model=MaterialResponse)
async def get_material(material_id: int):
    """Obter material por ID"""
    for material in materials_db:
        if material.id == material_id:
            return material
    raise HTTPException(status_code=404, detail="Material não encontrado")


@router.get("/search/")
async def search_materials(q: str):
    """Buscar materiais por texto"""
    results = [
        m for m in materials_db
        if q.lower() in m.original_description.lower()
        or q.lower() in m.standardized_description.lower()
    ]
    return {"results": results, "count": len(results)}
