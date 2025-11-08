"""
Testes para o serviço de padronização
"""
import pytest
from app.services.standardizer_service import StandardizerService


def test_standardize_parafuso():
    """Testar padronização de parafuso"""
    service = StandardizerService()
    result = service.standardize("parafuso sextavado m10 x 50 aço inox")
    
    assert result['category'] == 'FIXADOR'
    assert result['material_type'] == 'PARAFUSO'
    assert 'M10 X 50' in result['dimensions']
    assert result['confidence'] > 0.5


def test_standardize_with_category_hint():
    """Testar padronização com dica de categoria"""
    service = StandardizerService()
    result = service.standardize("cabo eletrico 2.5mm", category_hint="eletrico")
    
    assert result['category'] == 'ELÉTRICO'


def test_batch_standardize():
    """Testar padronização em lote"""
    service = StandardizerService()
    descriptions = [
        "parafuso m8 x 30",
        "tubo pvc 50mm",
        "chapa aço 3mm"
    ]
    
    results = service.batch_standardize(descriptions)
    
    assert len(results) == 3
    assert all('standardized' in r or 'error' in r for r in results)
