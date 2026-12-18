"""
Serviço de padronização de descrições de materiais
"""
from typing import Dict, List
from .nlp_processor import NLPProcessor


class StandardizerService:
    """Serviço principal de padronização"""
    
    def __init__(self):
        self.nlp = NLPProcessor()
        self.norm_version = "PDM-2024"
    
    def standardize(
        self,
        description: str,
        category_hint: str = None,
        apply_suggestions: bool = True
    ) -> Dict:
        """
        Padronizar descrição de material
        
        Args:
            description: Descrição original do material
            category_hint: Dica de categoria (opcional)
            apply_suggestions: Aplicar sugestões automaticamente
        
        Returns:
            Dict com descrição padronizada e metadados
        """
        
        # 1. Extrair dimensões
        dimensions, text_without_dims = self.nlp.extract_dimensions(description)
        
        # 2. Identificar componentes
        category = self.nlp.identify_category(text_without_dims, category_hint)
        material_type = self.nlp.identify_material_type(text_without_dims)
        material_composition = self.nlp.identify_material_composition(text_without_dims)
        specification = self.nlp.extract_specification(text_without_dims, material_type)
        finish = self.nlp.identify_finish(text_without_dims)
        
        # 3. Construir campos extraídos
        extracted_fields = {
            'category': category,
            'material_type': material_type,
            'specification': specification,
            'material_composition': material_composition,
            'dimensions': dimensions,
            'finish': finish
        }
        
        # 4. Calcular confiança
        confidence = self.nlp.calculate_confidence(extracted_fields)
        
        # 5. Gerar sugestões
        suggestions = self._generate_suggestions(extracted_fields, confidence)
        
        # 6. Construir descrição padronizada
        standardized = self._build_standardized_description(extracted_fields)
        
        # 7. Validar conforme normas
        is_valid = self._validate_pdm_dama(extracted_fields)
        
        return {
            'original': description,
            'standardized': standardized,
            'confidence': confidence,
            'category': category,
            'material_type': material_type,
            'specification': specification,
            'material_composition': material_composition,
            'dimensions': dimensions,
            'finish': finish,
            'suggestions': suggestions if apply_suggestions else [],
            'metadata': {
                'norm': self.norm_version,
                'validated': is_valid,
                'dama_compliant': is_valid,
                'pdm_compliant': is_valid
            }
        }
    
    def _build_standardized_description(self, fields: Dict) -> str:
        """Construir descrição padronizada no formato PDM"""
        parts = []
        
        # Formato: [CATEGORIA] - [TIPO] - [ESPECIFICAÇÃO] - [MATERIAL] - [DIMENSÕES] - [ACABAMENTO]
        if fields.get('category'):
            parts.append(fields['category'])
        
        if fields.get('material_type'):
            parts.append(fields['material_type'])
        
        if fields.get('specification'):
            parts.append(fields['specification'])
        
        if fields.get('material_composition'):
            parts.append(fields['material_composition'])
        
        if fields.get('dimensions'):
            parts.append(fields['dimensions'])
        
        if fields.get('finish'):
            parts.append(fields['finish'])
        
        return ' - '.join(parts) if parts else "DESCRIÇÃO INCOMPLETA"
    
    def _generate_suggestions(self, fields: Dict, confidence: float) -> List[str]:
        """Gerar sugestões de melhoria"""
        suggestions = []
        
        if not fields.get('category') or fields['category'] == 'GERAL':
            suggestions.append("Considere especificar uma categoria mais específica")
        
        if not fields.get('material_type'):
            suggestions.append("Tipo de material não identificado - adicione mais detalhes")
        
        if not fields.get('material_composition'):
            suggestions.append("Material de composição não especificado")
        
        if not fields.get('dimensions'):
            suggestions.append("Dimensões não identificadas - inclua medidas (ex: M10 x 50mm)")
        
        if not fields.get("finish"):
            suggestions.append("Acabamento não informado; confirmar se aplicável")

        if confidence < 0.5:
            suggestions.append("Confiança baixa - revise a descrição original")
        
        return suggestions
    
    def _validate_pdm_dama(self, fields: Dict) -> bool:
        """
        Validar conformidade com normas PDM e DAMA
        
        PDM Requirements:
        - Categoria definida
        - Tipo de material identificado
        - Dados estruturados
        
        DAMA Requirements:
        - Qualidade de dados (completude)
        - Consistência
        - Padronização
        """
        required_fields = ['category', 'material_type']
        
        # Verificar campos obrigatórios
        for field in required_fields:
            if not fields.get(field):
                return False
        
        # Validar que não é categoria genérica
        if fields.get('category') == 'GERAL':
            return False
        
        return True
    
    def batch_standardize(self, descriptions: List[str]) -> List[Dict]:
        """Padronizar múltiplas descrições em lote"""
        results = []
        for desc in descriptions:
            try:
                result = self.standardize(desc)
                results.append(result)
            except Exception as e:
                results.append({
                    'original': desc,
                    'error': str(e),
                    'standardized': None
                })
        return results
    
    def export_to_dict(self, result: Dict) -> Dict:
        """Exportar resultado para formato de dicionário limpo"""
        return {
            'Descrição Original': result['original'],
            'Descrição Padronizada': result['standardized'],
            'Categoria': result['category'],
            'Tipo': result.get('material_type', ''),
            'Especificação': result.get('specification', ''),
            'Material': result.get('material_composition', ''),
            'Dimensões': result.get('dimensions', ''),
            'Acabamento': result.get('finish', ''),
            'Confiança': f"{result['confidence']*100:.0f}%",
            'Norma': result['metadata']['norm']
        }
