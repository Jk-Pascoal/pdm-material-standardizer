"""
Testes para o processador NLP
"""
import pytest
from app.services.nlp_processor import NLPProcessor


def test_extract_dimensions():
    """Testar extração de dimensões"""
    nlp = NLPProcessor()
    
    dimension, text = nlp.extract_dimensions("parafuso m10 x 50mm")
    assert "10" in dimension
    assert "50" in dimension


def test_identify_category():
    """Testar identificação de categoria"""
    nlp = NLPProcessor()
    
    category = nlp.identify_category("parafuso sextavado")
    assert category == "FIXADOR"
    
    category = nlp.identify_category("tubo pvc")
    assert category == "TUBULAÇÃO"


def test_identify_material():
    """Testar identificação de material"""
    nlp = NLPProcessor()
    
    material = nlp.identify_material_composition("aço inox")
    assert "INOXIDÁVEL" in material
    
    material = nlp.identify_material_composition("alumínio")
    assert material == "ALUMÍNIO"


def test_calculate_confidence():
    """Testar cálculo de confiança"""
    nlp = NLPProcessor()
    
    fields = {
        'category': 'FIXADOR',
        'material_type': 'PARAFUSO',
        'material_composition': 'AÇO INOXIDÁVEL',
        'dimensions': 'M10 X 50MM',
        'specification': 'SEXTAVADO',
        'finish': 'POLIDO'
    }
    
    confidence = nlp.calculate_confidence(fields)
    assert confidence == 1.0
