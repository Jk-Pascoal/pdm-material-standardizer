"""
Script de demonstração do sistema
Execute este script para ver exemplos de padronização
"""
import sys
from pathlib import Path

# Adicionar o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from app.services.standardizer_service import StandardizerService


def print_result(description, result):
    """Exibir resultado formatado"""
    print("\n" + "="*80)
    print(f"ENTRADA: {description}")
    print("-"*80)
    print(f"SAÍDA:   {result['standardized']}")
    print("-"*80)
    print(f"Categoria:         {result['category']}")
    if result.get('material_type'):
        print(f"Tipo:              {result['material_type']}")
    if result.get('specification'):
        print(f"Especificação:     {result['specification']}")
    if result.get('material_composition'):
        print(f"Material:          {result['material_composition']}")
    if result.get('dimensions'):
        print(f"Dimensões:         {result['dimensions']}")
    if result.get('finish'):
        print(f"Acabamento:        {result['finish']}")
    print(f"Confiança:         {result['confidence']*100:.0f}%")
    print(f"Norma:             {result['metadata']['norm']}")
    
    if result.get('suggestions'):
        print("\n⚠️  Sugestões:")
        for suggestion in result['suggestions']:
            print(f"   - {suggestion}")
    print("="*80)


def main():
    """Executar demonstração"""
    
    print("\n" + "="*80)
    print("  SISTEMA DE PADRONIZAÇÃO DE DESCRIÇÕES DE MATERIAIS - PDM/DAMA")
    print("="*80)
    
    # Criar instância do serviço
    standardizer = StandardizerService()
    
    # Exemplos de descrições
    examples = [
        "parafuso sextavado m10 x 50 aço inox",
        "tubo pvc 50mm",
        "chapa de aço 1020 3mm",
        "cabo eletrico 2.5mm cobre",
        "porca sextavada m8 galvanizada",
        "arruela lisa m10 aço carbono",
        "barra de aluminio 1 polegada",
        "mangueira hidraulica 1/2 polegada",
        "parafuso allen m6 x 20",
        "tubo cobre 15mm",
    ]
    
    print("\n🔄 Processando exemplos...\n")
    
    # Processar cada exemplo
    for description in examples:
        try:
            result = standardizer.standardize(description)
            print_result(description, result)
        except Exception as e:
            print(f"\n❌ Erro ao processar '{description}': {e}")
    
    # Estatísticas
    print("\n" + "="*80)
    print("  ESTATÍSTICAS")
    print("="*80)
    print(f"Total de exemplos processados: {len(examples)}")
    print(f"Norma aplicada: PDM-2024 / DAMA")
    print("="*80)
    
    print("\n✅ Demonstração concluída!\n")
    print("💡 Para usar via API, acesse: http://localhost:8000/docs\n")


if __name__ == "__main__":
    main()
