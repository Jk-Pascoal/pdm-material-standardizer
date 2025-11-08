"""
Script para testar a API REST
Execute com o backend rodando
"""
import requests
import json
from typing import List, Dict


BASE_URL = "http://localhost:8000"


def print_section(title: str):
    """Imprimir seção formatada"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)


def test_health():
    """Testar health check"""
    print_section("1. HEALTH CHECK")
    
    response = requests.get(f"{BASE_URL}/health")
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    assert response.status_code == 200
    print("✅ Health check passou!")


def test_standardize_single():
    """Testar padronização simples"""
    print_section("2. PADRONIZAÇÃO SIMPLES")
    
    payload = {
        "description": "parafuso sextavado m10 x 50 aço inox",
        "category_hint": None,
        "apply_suggestions": True
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    
    response = requests.post(
        f"{BASE_URL}/api/v1/standardize/",
        json=payload
    )
    
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    assert response.status_code == 200
    result = response.json()
    assert "standardized" in result
    assert result["confidence"] > 0
    print("✅ Padronização simples passou!")


def test_standardize_with_hint():
    """Testar padronização com dica de categoria"""
    print_section("3. PADRONIZAÇÃO COM DICA DE CATEGORIA")
    
    payload = {
        "description": "cabo 2.5mm cobre",
        "category_hint": "eletrico",
        "apply_suggestions": True
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    
    response = requests.post(
        f"{BASE_URL}/api/v1/standardize/",
        json=payload
    )
    
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    assert response.status_code == 200
    result = response.json()
    assert result["category"] == "ELÉTRICO"
    print("✅ Padronização com dica passou!")


def test_standardize_batch():
    """Testar padronização em lote"""
    print_section("4. PADRONIZAÇÃO EM LOTE")
    
    descriptions = [
        "parafuso m8 x 30",
        "tubo pvc 50mm",
        "chapa aço 3mm"
    ]
    
    print(f"Request: {json.dumps(descriptions, indent=2)}")
    
    response = requests.post(
        f"{BASE_URL}/api/v1/standardize/batch",
        json=descriptions
    )
    
    print(f"\nStatus Code: {response.status_code}")
    results = response.json()
    print(f"Response: {json.dumps(results, indent=2)}")
    
    assert response.status_code == 200
    assert len(results) == 3
    print(f"✅ Padronização em lote passou! ({len(results)} itens)")


def test_get_categories():
    """Testar listagem de categorias"""
    print_section("5. LISTAR CATEGORIAS")
    
    response = requests.get(f"{BASE_URL}/api/v1/standardize/categories")
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    assert response.status_code == 200
    result = response.json()
    assert "categories" in result
    print(f"✅ Listagem de categorias passou! ({len(result['categories'])} categorias)")


def test_get_materials():
    """Testar listagem de materiais"""
    print_section("6. LISTAR MATERIAIS")
    
    response = requests.get(f"{BASE_URL}/api/v1/standardize/materials")
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    assert response.status_code == 200
    result = response.json()
    assert "materials" in result
    print(f"✅ Listagem de materiais passou! ({len(result['materials'])} materiais)")


def test_invalid_input():
    """Testar entrada inválida"""
    print_section("7. VALIDAÇÃO DE ENTRADA INVÁLIDA")
    
    # Descrição muito curta
    payload = {
        "description": "ab",
        "category_hint": None,
        "apply_suggestions": True
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    
    response = requests.post(
        f"{BASE_URL}/api/v1/standardize/",
        json=payload
    )
    
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    assert response.status_code == 422  # Validation error
    print("✅ Validação de entrada passou!")


def run_comprehensive_test():
    """Executar teste completo com múltiplos exemplos"""
    print_section("8. TESTE ABRANGENTE COM MÚLTIPLOS EXEMPLOS")
    
    test_cases = [
        "parafuso sextavado m10 x 50 aço inox",
        "tubo pvc 50mm",
        "chapa de aço 1020 3mm",
        "cabo eletrico 2.5mm cobre",
        "porca sextavada m8 galvanizada",
        "arruela lisa m10 aço carbono",
        "barra aluminio 1 polegada",
        "valvula esfera 1/2 bronze",
        "mangueira hidraulica 1/2",
        "rolamento 6204"
    ]
    
    results = []
    
    for description in test_cases:
        payload = {
            "description": description,
            "category_hint": None,
            "apply_suggestions": True
        }
        
        response = requests.post(
            f"{BASE_URL}/api/v1/standardize/",
            json=payload
        )
        
        if response.status_code == 200:
            result = response.json()
            results.append(result)
            print(f"\n✓ {description}")
            print(f"  → {result['standardized']}")
            print(f"  Confiança: {result['confidence']*100:.0f}%")
        else:
            print(f"\n✗ {description} - Erro: {response.status_code}")
    
    print(f"\n✅ Teste abrangente concluído! ({len(results)}/{len(test_cases)} sucessos)")


def main():
    """Executar todos os testes"""
    
    print("\n" + "="*80)
    print("  TESTE DA API - PDM MATERIAL STANDARDIZER")
    print("="*80)
    print(f"\nBase URL: {BASE_URL}")
    print("\nCertifique-se de que o backend está rodando!")
    print("Execute: python -m uvicorn app.main:app --reload")
    
    try:
        # Testes básicos
        test_health()
        test_standardize_single()
        test_standardize_with_hint()
        test_standardize_batch()
        test_get_categories()
        test_get_materials()
        test_invalid_input()
        
        # Teste abrangente
        run_comprehensive_test()
        
        # Resumo
        print_section("RESUMO")
        print("✅ Todos os testes passaram com sucesso!")
        print("\n💡 Acesse a documentação interativa em:")
        print(f"   {BASE_URL}/docs")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERRO: Não foi possível conectar ao backend!")
        print("Certifique-se de que o servidor está rodando em http://localhost:8000")
    except AssertionError as e:
        print(f"\n❌ ERRO: Teste falhou - {e}")
    except Exception as e:
        print(f"\n❌ ERRO: {e}")


if __name__ == "__main__":
    main()
