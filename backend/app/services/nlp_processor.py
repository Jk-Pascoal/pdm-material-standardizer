"""
Processador de Linguagem Natural para análise de textos
"""
import re
from typing import Dict, List, Tuple
from unidecode import unidecode


class NLPProcessor:
    """Processador de NLP para análise de descrições"""
    
    def __init__(self):
        self.stop_words = {'de', 'da', 'do', 'para', 'com', 'em', 'a', 'o', 'e'}
        self._load_dictionaries()
    
    def _load_dictionaries(self):
        """Carregar dicionários de termos técnicos"""
        
        # Categorias de materiais
        self.categories = {
            'parafuso': 'FIXADOR',
            'porca': 'FIXADOR',
            'arruela': 'FIXADOR',
            'rebite': 'FIXADOR',
            'tubo': 'TUBULAÇÃO',
            'cano': 'TUBULAÇÃO',
            'conexao': 'TUBULAÇÃO',
            'valvula': 'TUBULAÇÃO',
            'chapa': 'METALÚRGICO',
            'barra': 'METALÚRGICO',
            'perfil': 'METALÚRGICO',
            'cabo': 'ELÉTRICO',
            'fio': 'ELÉTRICO',
            'condutor': 'ELÉTRICO',
            'disjuntor': 'ELÉTRICO',
            'rolamento': 'MECÂNICO',
            'engrenagem': 'MECÂNICO',
            'correia': 'MECÂNICO',
            'mangueira': 'HIDRÁULICO',
            'cilindro': 'HIDRÁULICO',
            'bomba': 'HIDRÁULICO',
        }
        
        # Tipos de materiais
        self.material_types = {
            'parafuso': 'PARAFUSO',
            'porca': 'PORCA',
            'arruela': 'ARRUELA',
            'sextavado': 'SEXTAVADO',
            'allen': 'ALLEN',
            'phillips': 'PHILLIPS',
            'tubo': 'TUBO',
            'chapa': 'CHAPA',
            'barra': 'BARRA',
        }
        
        # Materiais/Composições
        self.materials = {
            'aco': 'AÇO',
            'aço': 'AÇO',
            'inox': 'AÇO INOXIDÁVEL',
            'inoxidavel': 'AÇO INOXIDÁVEL',
            'galvanizado': 'AÇO GALVANIZADO',
            'carbono': 'AÇO CARBONO',
            'aluminio': 'ALUMÍNIO',
            'bronze': 'BRONZE',
            'latao': 'LATÃO',
            'cobre': 'COBRE',
            'plastico': 'PLÁSTICO',
            'pvc': 'PVC',
            'polipropileno': 'POLIPROPILENO',
            'nylon': 'NYLON',
        }
        
        # Acabamentos
        self.finishes = {
            'polido': 'POLIDO',
            'zincado': 'ZINCADO',
            'cromado': 'CROMADO',
            'anodizado': 'ANODIZADO',
            'pintado': 'PINTADO',
            'natural': 'NATURAL',
            'fosco': 'FOSCO',
            'brilhante': 'BRILHANTE',
        }
        
        # Padrões de dimensões
        self.dimension_patterns = [
            r'(?:m|M)?(\d+(?:\.\d+)?)\s*(?:x|X)\s*(\d+(?:\.\d+)?)\s*(?:mm|MM|cm|CM|m|M)?',
            r'(?:ø|diametro|diâmetro|d)\s*(\d+(?:\.\d+)?)\s*(?:mm|MM|cm|CM)?',
            r'(\d+(?:\.\d+)?)\s*(?:mm|MM|cm|CM|m|M)',
        ]
    
    def normalize_text(self, text: str) -> str:
        """Normalizar texto removendo acentos e convertendo para minúsculas"""
        text = text.lower().strip()
        text = unidecode(text)
        return text
    
    def extract_dimensions(self, text: str) -> Tuple[str, str]:
        """Extrair dimensões do texto"""
        normalized = self.normalize_text(text)
        
        for pattern in self.dimension_patterns:
            match = re.search(pattern, normalized)
            if match:
                if 'x' in pattern.lower():
                    dim1, dim2 = match.groups()
                    prefix = 'M' if match.group(0).lower().startswith('m') else ''
                    dimension = f"{prefix}{dim1.upper()} X {dim2.upper()}MM"
                    cleaned_text = normalized.replace(match.group(0), '').strip()
                    return dimension, cleaned_text
                else:
                    dimension = f"Ø{match.group(1).upper()}MM"
                    cleaned_text = normalized.replace(match.group(0), '').strip()
                    return dimension, cleaned_text
        
        return "", normalized
    
    def identify_category(self, text: str, hint: str = None) -> str:
        """Identificar categoria do material"""
        if hint:
            hint_normalized = self.normalize_text(hint)
            if hint_normalized in self.categories:
                return self.categories[hint_normalized]
        
        normalized = self.normalize_text(text)
        words = normalized.split()
        
        for word in words:
            if word in self.categories:
                return self.categories[word]
        
        return "GERAL"
    
    def identify_material_type(self, text: str) -> str:
        """Identificar tipo de material"""
        normalized = self.normalize_text(text)
        words = normalized.split()
        
        for word in words:
            if word in self.material_types:
                return self.material_types[word]
        
        return ""
    
    def identify_material_composition(self, text: str) -> str:
        """Identificar composição/material"""
        normalized = self.normalize_text(text)
        
        # Verificar combinações especiais primeiro
        if 'aco' in normalized and 'inox' in normalized:
            return 'AÇO INOXIDÁVEL'
        if 'aco' in normalized and 'galvanizado' in normalized:
            return 'AÇO GALVANIZADO'
        if 'aco' in normalized and 'carbono' in normalized:
            return 'AÇO CARBONO'
        
        words = normalized.split()
        for word in words:
            if word in self.materials:
                return self.materials[word]
        
        return ""
    
    def identify_finish(self, text: str) -> str:
        """Identificar acabamento"""
        normalized = self.normalize_text(text)
        words = normalized.split()
        
        for word in words:
            if word in self.finishes:
                return self.finishes[word]
        
        return ""
    
    def extract_specification(self, text: str, material_type: str) -> str:
        """Extrair especificação específica do tipo"""
        normalized = self.normalize_text(text)
        
        specs = {
            'sextavado': 'SEXTAVADO',
            'allen': 'ALLEN',
            'phillips': 'PHILLIPS',
            'fenda': 'FENDA',
            'estrela': 'ESTRELA',
            'rosca': 'COM ROSCA',
            'liso': 'LISO',
        }
        
        words = normalized.split()
        for word in words:
            if word in specs:
                return specs[word]
        
        return ""
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenizar texto"""
        normalized = self.normalize_text(text)
        tokens = re.findall(r'\b\w+\b', normalized)
        return [t for t in tokens if t not in self.stop_words]
    
    def calculate_confidence(self, extracted_fields: Dict) -> float:
        """Calcular score de confiança baseado nos campos extraídos"""
        score = 0.0
        weights = {
            'category': 0.25,
            'material_type': 0.20,
            'material_composition': 0.20,
            'dimensions': 0.20,
            'specification': 0.10,
            'finish': 0.05
        }
        
        for field, weight in weights.items():
            if extracted_fields.get(field) and not (field == 'category' and extracted_fields[field] == 'GERAL'):
                score += weight
        
        return round(score, 2)
