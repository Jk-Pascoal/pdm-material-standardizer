# Arquitetura do Sistema - PDM Material Standardizer

> Nota: documento histórico do protótipo. Consulte o README para o escopo vigente. Exemplos são ilustrativos; scores e flags não atestam conformidade técnica.

## Visão Geral

Sistema web para padronização automática de descrições de materiais conforme normas PDM (Product Data Management) e DAMA (Data Management Association).

## Arquitetura de Alto Nível

```
┌─────────────────────────────────────────────────────────────┐
│                        USUÁRIO                              │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ HTTP/HTTPS
                     │
┌────────────────────▼────────────────────────────────────────┐
│                    FRONTEND (React)                         │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  - Interface de usuário (Material-UI)                │  │
│  │  - Gerenciamento de estado (React Query)             │  │
│  │  - Cliente HTTP (Axios)                              │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ REST API (JSON)
                     │
┌────────────────────▼────────────────────────────────────────┐
│                  BACKEND (FastAPI)                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  API Layer (Routes)                                  │  │
│  │    - /standardize    - /materials    - /health       │  │
│  └────────────┬─────────────────────────────────────────┘  │
│               │                                             │
│  ┌────────────▼─────────────────────────────────────────┐  │
│  │  Business Logic (Services)                           │  │
│  │    - StandardizerService                             │  │
│  │    - NLPProcessor                                    │  │
│  └────────────┬─────────────────────────────────────────┘  │
│               │                                             │
│  ┌────────────▼─────────────────────────────────────────┐  │
│  │  Data Layer (Models & Database)                      │  │
│  │    - SQLAlchemy ORM                                  │  │
│  │    - Material Model                                  │  │
│  │    - StandardizationHistory Model                    │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │
┌────────────────────▼────────────────────────────────────────┐
│              DATABASE (SQLite/PostgreSQL)                   │
│    - materials                                              │
│    - standardization_history                                │
└─────────────────────────────────────────────────────────────┘
```

## Componentes Principais

### 1. Frontend (React)

#### Estrutura de Diretórios
```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── index.js              # Ponto de entrada
│   ├── App.js                # Componente raiz
│   ├── pages/                # Páginas da aplicação
│   │   ├── HomePage.js       # Página principal
│   │   ├── BatchPage.js      # Processamento em lote
│   │   └── HistoryPage.js    # Histórico
│   ├── components/           # Componentes reutilizáveis
│   └── services/
│       └── api.js            # Cliente API
└── package.json
```

#### Tecnologias
- **React 18**: Framework UI
- **Material-UI**: Componentes de interface
- **React Query**: Gerenciamento de estado e cache
- **Axios**: Cliente HTTP
- **React Router**: Roteamento

#### Fluxo de Dados
```
User Input → Component State → API Call → Response → Update UI
```

### 2. Backend (FastAPI)

#### Estrutura de Diretórios
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py               # Aplicação principal
│   ├── database.py           # Configuração DB
│   ├── models/               # Modelos de dados
│   │   ├── material.py       # Modelo Material
│   │   ├── standardization.py # Modelo Histórico
│   │   └── schemas.py        # Schemas Pydantic
│   ├── routes/               # Endpoints da API
│   │   ├── health.py         # Health check
│   │   ├── standardizer.py   # Padronização
│   │   └── materials.py      # CRUD materiais
│   ├── services/             # Lógica de negócio
│   │   ├── standardizer_service.py
│   │   └── nlp_processor.py
│   └── utils/                # Utilitários
├── tests/                    # Testes automatizados
├── config.py                 # Configurações
├── requirements.txt          # Dependências
└── init_db.py               # Inicialização DB
```

#### Tecnologias
- **FastAPI**: Framework web moderno
- **Pydantic**: Validação de dados
- **SQLAlchemy**: ORM
- **Uvicorn**: Servidor ASGI
- **NLTK/Unidecode**: Processamento de texto

#### Camadas da Arquitetura

**1. API Layer (Routes)**
- Define endpoints REST
- Validação de entrada/saída
- Tratamento de exceções
- Documentação automática (OpenAPI)

**2. Service Layer**
- Lógica de negócio
- Regras de padronização
- Processamento NLP
- Validação de normas

**3. Data Layer**
- Modelos de dados
- Acesso ao banco de dados
- Persistência

## Fluxo de Padronização

```
┌─────────────────────────────────────────────────────────────┐
│ 1. ENTRADA                                                  │
│    Descrição bruta: "parafuso sextavado m10 x 50 aço inox" │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. PRÉ-PROCESSAMENTO (NLPProcessor)                        │
│    - Normalização de texto                                  │
│    - Remoção de acentos                                     │
│    - Conversão para minúsculas                              │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. EXTRAÇÃO DE COMPONENTES                                 │
│    - Dimensões: "M10 X 50MM"                               │
│    - Categoria: "FIXADOR"                                   │
│    - Tipo: "PARAFUSO"                                       │
│    - Especificação: "SEXTAVADO"                            │
│    - Material: "AÇO INOXIDÁVEL"                            │
│    - Acabamento: não informado (omitido)                       │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 4. VALIDAÇÃO PDM/DAMA                                      │
│    - Verificar campos obrigatórios                          │
│    - Validar hierarquia                                     │
│    - Verificar consistência                                 │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 5. CONSTRUÇÃO DA DESCRIÇÃO PADRONIZADA                    │
│    "FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL -     │
│     M10 X 50MM"                                    │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 6. CÁLCULO DE CONFIANÇA                                    │
│    Confiança: 95% (score de completude; acabamento ausente)          │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 7. GERAÇÃO DE SUGESTÕES                                    │
│    (se confiança < 100%)                                    │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 8. RESPOSTA                                                 │
│    JSON com descrição padronizada + metadados              │
└─────────────────────────────────────────────────────────────┘
```

## Algoritmo de Padronização

### 1. Processamento NLP

```python
def standardize(description):
    # 1. Normalizar texto
    text = normalize(description)
    
    # 2. Extrair dimensões
    dimensions, clean_text = extract_dimensions(text)
    
    # 3. Identificar componentes
    category = identify_category(clean_text)
    material_type = identify_type(clean_text)
    composition = identify_material(clean_text)
    specification = identify_specification(clean_text)
    finish = identify_finish(clean_text)
    
    # 4. Construir descrição padronizada
    standardized = build_description(
        category, material_type, specification,
        composition, dimensions, finish
    )
    
    # 5. Calcular confiança
    confidence = calculate_confidence(fields)
    
    return standardized, confidence
```

### 2. Dicionários de Termos

O sistema utiliza dicionários pré-definidos para:
- Categorias (FIXADOR, TUBULAÇÃO, etc.)
- Tipos de materiais (PARAFUSO, TUBO, etc.)
- Composições (AÇO INOXIDÁVEL, PVC, etc.)
- Acabamentos (POLIDO, ZINCADO, etc.)

### 3. Padrões Regex

Para extração de dimensões:
- `M10 x 50` → `M10 X 50MM`
- `Ø50` → `Ø50MM`
- `3mm` → `3MM`

## Padrões de Design Utilizados

### 1. MVC (Model-View-Controller)
- **Model**: SQLAlchemy models
- **View**: React components
- **Controller**: FastAPI routes

### 2. Service Layer Pattern
- Separação da lógica de negócio dos controllers
- Reutilização de código
- Facilita testes

### 3. Repository Pattern
- Abstração do acesso aos dados
- Facilita troca de banco de dados

### 4. Dependency Injection
- FastAPI's Depends
- Facilita testes e manutenção

## API Endpoints

### Health Check
```
GET /health
Response: 200 OK
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2025-11-08T12:00:00"
}
```

### Padronização Simples
```
POST /api/v1/standardize/
Request:
{
  "description": "parafuso m10",
  "category_hint": null,
  "apply_suggestions": true
}

Response: 200 OK
{
  "original": "parafuso m10",
  "standardized": "FIXADOR - PARAFUSO - M10",
  "confidence": 0.75,
  "category": "FIXADOR",
  ...
}
```

### Padronização em Lote
```
POST /api/v1/standardize/batch
Request: ["parafuso m10", "tubo pvc 50mm"]

Response: 200 OK
[
  { "original": "parafuso m10", ... },
  { "original": "tubo pvc 50mm", ... }
]
```

## Segurança

### CORS
- Configurado para permitir origens específicas
- Headers e métodos controlados

### Validação de Entrada
- Pydantic schemas
- Validação de tipos e formatos
- Prevenção de injeção

### Rate Limiting
- (Futuro) Limitar requisições por IP/usuário

## Performance

### Frontend
- React Query para cache
- Lazy loading de componentes
- Otimização de re-renders

### Backend
- Processamento assíncrono (FastAPI)
- Cache de dicionários em memória
- Índices no banco de dados

## Escalabilidade

### Horizontal
- Frontend: CDN + múltiplas instâncias
- Backend: Load balancer + múltiplas instâncias
- Database: Replicação

### Vertical
- Otimização de queries
- Processamento em lote
- Cache distribuído (Redis)

## Monitoramento e Logging

### Logs
- Níveis: DEBUG, INFO, WARNING, ERROR
- Formato estruturado (JSON)
- Rotação de arquivos

### Métricas
- Tempo de resposta
- Taxa de erro
- Uso de recursos

## Testes

### Tipos de Testes

1. **Unitários**: Funções individuais
2. **Integração**: Fluxos completos
3. **E2E**: Interface completa

### Cobertura
- Objetivo: >80% de cobertura
- pytest + pytest-cov

## Deployment

### Desenvolvimento
```
Backend: uvicorn --reload
Frontend: npm start
```

### Produção
```
Backend: gunicorn + uvicorn workers
Frontend: npm build + nginx
Database: PostgreSQL
```

### Docker (Futuro)
```
docker-compose up
```

## Manutenção

### Atualizações
- Dependências: Atualizar mensalmente
- Segurança: Aplicar patches imediatamente

### Backup
- Banco de dados: Diário
- Código: Git
- Configurações: Versionadas

## Roadmap Futuro

### Fase 2
- [ ] Processamento em lote via upload CSV/Excel
- [ ] Exportação de resultados
- [ ] Histórico persistente no banco
- [ ] Autenticação de usuários

### Fase 3
- [ ] Machine Learning para melhorar detecção
- [ ] API para integração com ERPs
- [ ] Dashboard de analytics
- [ ] Suporte a múltiplos idiomas

### Fase 4
- [ ] Mobile app
- [ ] OCR para imagens
- [ ] Integração com catálogos de fornecedores
- [ ] Sistema de workflow/aprovação
