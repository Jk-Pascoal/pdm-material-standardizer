# Changelog - PDM Material Standardizer

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2025-11-08

### 🎉 Lançamento Inicial

#### ✨ Adicionado
- Sistema completo de padronização de descrições de materiais
- Backend em FastAPI com arquitetura modular
- Frontend em React com Material-UI
- Processador NLP para análise de texto
- Validação conforme normas PDM e DAMA
- API REST documentada com OpenAPI/Swagger
- Banco de dados SQLite para desenvolvimento
- Suporte a múltiplas categorias de materiais:
  - FIXADOR (parafusos, porcas, arruelas)
  - TUBULAÇÃO (tubos, conexões, válvulas)
  - METALÚRGICO (chapas, barras, perfis)
  - ELÉTRICO (cabos, fios, condutores)
  - MECÂNICO (rolamentos, engrenagens)
  - HIDRÁULICO (mangueiras, cilindros)
- Extração automática de:
  - Dimensões (M10 x 50mm, Ø50mm, etc.)
  - Categoria do material
  - Tipo de material
  - Composição (aço inox, alumínio, PVC, etc.)
  - Especificações técnicas
  - Acabamento
- Cálculo de confiança da padronização
- Sistema de sugestões de melhoria
- Interface web intuitiva e responsiva
- Scripts de inicialização automatizados
- Documentação completa
- Testes unitários

#### 🔧 Endpoints da API
- `GET /health` - Health check
- `POST /api/v1/standardize/` - Padronização simples
- `POST /api/v1/standardize/batch` - Padronização em lote
- `GET /api/v1/standardize/categories` - Listar categorias
- `GET /api/v1/standardize/materials` - Listar materiais
- `GET /api/v1/materials/` - Listar materiais cadastrados
- `GET /api/v1/materials/{id}` - Obter material por ID
- `GET /api/v1/materials/search/` - Buscar materiais

#### 📚 Documentação
- README.md - Visão geral
- QUICKSTART.md - Início rápido
- INSTALL.md - Instalação detalhada
- USAGE.md - Manual de uso
- ARCHITECTURE.md - Arquitetura do sistema
- TECHNICAL_TERMS.md - Termos técnicos e categorias
- INDEX.md - Índice de documentação

#### 🧪 Testes
- Testes unitários para NLP processor
- Testes unitários para serviço de padronização
- Script de teste da API (test_api.py)
- Script de demonstração (demo.py)

#### 🎨 Frontend
- Página principal com formulário de padronização
- Exibição de resultados formatados
- Chips de exemplos clicáveis
- Indicador de confiança visual
- Sistema de sugestões
- Layout responsivo
- Páginas placeholder para features futuras

#### ⚙️ Configuração
- Variáveis de ambiente (.env)
- Scripts PowerShell de inicialização
- Configuração de CORS
- Validação Pydantic
- ORM SQLAlchemy

#### 📦 Dependências Principais
**Backend:**
- FastAPI 0.104.1
- Uvicorn 0.24.0
- SQLAlchemy 2.0.23
- Pydantic 2.5.0
- Pandas 2.1.3
- NLTK 3.8.1
- Unidecode 1.3.7

**Frontend:**
- React 18.2.0
- Material-UI 5.14.18
- Axios 1.6.2
- React Query 3.39.3
- React Router 6.20.0

### 📝 Notas de Versão

Esta é a primeira versão estável do PDM Material Standardizer. O sistema está funcional e pronto para uso em ambientes de desenvolvimento e produção.

#### Características Principais
- ✅ Padronização automática conforme PDM/DAMA
- ✅ Interface web intuitiva
- ✅ API REST completa
- ✅ Documentação abrangente
- ✅ Testes automatizados

#### Limitações Conhecidas
- Processamento em lote via interface web ainda não implementado
- Histórico de padronizações não persiste no banco de dados
- Sem autenticação de usuários
- Suporte apenas para português
- Dicionários de termos fixos (não aprendem)

#### Próximos Passos (v1.1.0)
- [ ] Upload de arquivos CSV/Excel
- [ ] Exportação de resultados
- [ ] Histórico persistente
- [ ] Melhorias no algoritmo NLP
- [ ] Mais categorias e materiais

### 🔄 Formato de Padronização

**Estrutura de Saída:**
```
[CATEGORIA] - [TIPO] - [ESPECIFICAÇÃO] - [MATERIAL] - [DIMENSÕES] - [ACABAMENTO]
```

**Exemplo:**
- Entrada: `parafuso sextavado m10 x 50 aço inox`
- Saída: `FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL - M10 X 50MM - POLIDO`

### 🎯 Conformidade

#### Normas PDM
- ✅ Nomenclatura única e padronizada
- ✅ Estrutura hierárquica definida
- ✅ Atributos obrigatórios
- ✅ Rastreabilidade

#### Normas DAMA
- ✅ Qualidade de dados
- ✅ Consistência
- ✅ Governança
- ✅ Metadados documentados

### 🙏 Agradecimentos

Agradecemos a todos que contribuíram para este projeto e às organizações que mantêm as normas PDM e DAMA.

---

**[1.0.0]** - Versão inicial completa  
**Data de Lançamento**: 08 de Novembro de 2025  
**Status**: Stable
