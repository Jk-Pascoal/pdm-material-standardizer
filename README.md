# Sistema de Padronização de Descrições de Materiais

## 📋 Descrição

Aplicação web para padronização de descrições de materiais conforme normas e diretrizes de:
- **PDM** (Product Data Management)
- **DAMA** (Data Management Association)
- **Normas Técnicas** (ISO, ABNT, etc.)

## 🎯 Funcionalidades

- ✅ Entrada de descrição de material bruta
- ✅ Padronização automática seguindo normas PDM e DAMA
- ✅ Validação de nomenclatura técnica
- ✅ Categorização de materiais
- ✅ Sugestões de melhorias
- ✅ Histórico de padronizações
- ✅ Exportação de resultados (CSV, JSON, Excel)
- ✅ Interface intuitiva e responsiva

## 🏗️ Arquitetura

```
pdm-project/
├── backend/                 # API Flask/FastAPI
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py         # Entrada da aplicação
│   │   ├── models/         # Modelos de dados
│   │   ├── services/       # Lógica de negócio
│   │   ├── routes/         # Endpoints da API
│   │   └── utils/          # Utilitários
│   ├── requirements.txt
│   └── config.py
├── frontend/               # Interface React/Vue
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── utils/
│   └── package.json
├── database/               # Esquemas e migrações
├── docs/                   # Documentação
└── tests/                  # Testes automatizados
```

## 🚀 Tecnologias

### Backend
- **Python 3.10+**
- **FastAPI** - Framework web moderno
- **SQLAlchemy** - ORM
- **Pydantic** - Validação de dados
- **Pandas** - Manipulação de dados
- **NLTK/spaCy** - Processamento de linguagem natural

### Frontend
- **React** com TypeScript
- **Material-UI** - Componentes UI
- **Axios** - Cliente HTTP
- **React Query** - Gerenciamento de estado

### Database
- **PostgreSQL** ou **SQLite** (desenvolvimento)

## 📦 Instalação

### Pré-requisitos
- Python 3.10 ou superior
- Node.js 16+ e npm/yarn
- Git

### Backend

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows
.\venv\Scripts\activate

# Instalar dependências
cd backend
pip install -r requirements.txt

# Executar migrações
python manage.py migrate

# Iniciar servidor
python -m uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

## 🎯 Regras de Padronização

### Diretrizes PDM
1. **Nomenclatura Única**: Cada material deve ter identificação única
2. **Atributos Obrigatórios**: Categoria, tipo, especificação
3. **Hierarquia**: Seguir estrutura categórica definida
4. **Rastreabilidade**: Manter histórico de alterações

### Diretrizes DAMA
1. **Qualidade de Dados**: Precisão, completude, consistência
2. **Governança**: Padronização e controle
3. **Metadados**: Documentação completa
4. **Integridade**: Validação e regras de negócio

### Padrão de Descrição

**Formato**: `[CATEGORIA] - [TIPO] - [ESPECIFICAÇÃO] - [MATERIAL] - [DIMENSÕES] - [ACABAMENTO]`

**Exemplo**:
- Entrada: "parafuso sextavado m10 x 50 aço inox"
- Saída: "FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL - M10 X 50MM - POLIDO"

## 📚 Uso

### API Endpoints

```http
POST /api/v1/standardize
Content-Type: application/json

{
  "description": "parafuso sextavado m10 x 50 aço inox",
  "category_hint": "fixador",
  "apply_suggestions": true
}
```

**Resposta**:
```json
{
  "original": "parafuso sextavado m10 x 50 aço inox",
  "standardized": "FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL - M10 X 50MM - POLIDO",
  "confidence": 0.95,
  "category": "FIXADOR",
  "suggestions": [],
  "metadata": {
    "norm": "PDM-2024",
    "validated": true
  }
}
```

## 🧪 Testes

```bash
# Backend
cd backend
pytest tests/ -v --cov

# Frontend
cd frontend
npm test
```

## 📄 Licença

MIT License - Veja LICENSE para mais detalhes

## 👥 Contribuindo

Contribuições são bem-vindas! Por favor, leia CONTRIBUTING.md para detalhes.

## 📞 Contato

Para dúvidas e sugestões, abra uma issue no repositório.

## 🎬 Como Começar

### Opção 1: Início Rápido (Recomendado) ⚡

1. **Verifique o sistema:**
   ```powershell
   .\check-system.ps1
   ```

2. **Inicie o backend:**
   ```powershell
   .\start-backend.ps1
   ```

3. **Inicie o frontend** (em outro terminal):
   ```powershell
   .\start-frontend.ps1
   ```

4. **Acesse:** http://localhost:3000

### Opção 2: Instalação Manual 🔧

Consulte [INSTALL.md](INSTALL.md) para instruções detalhadas.

## 📚 Documentação Completa

- 📖 [QUICKSTART.md](QUICKSTART.md) - Início rápido
- 🔧 [INSTALL.md](INSTALL.md) - Instalação detalhada  
- 📝 [USAGE.md](USAGE.md) - Manual de uso
- 🏗️ [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - Arquitetura
- 📚 [docs/TECHNICAL_TERMS.md](docs/TECHNICAL_TERMS.md) - Termos técnicos
- 📑 [docs/INDEX.md](docs/INDEX.md) - Índice completo

## 🎯 Exemplos Práticos

### Teste Rápido

Depois de iniciar o sistema, teste com estas descrições:

```
✓ parafuso sextavado m10 x 50 aço inox
✓ tubo pvc 50mm
✓ chapa de aço 1020 3mm
✓ cabo eletrico 2.5mm cobre
✓ porca sextavada m8 galvanizada
```

### Resultado Esperado

**Entrada:** `parafuso sextavado m10 x 50 aço inox`

**Saída:** `FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL - M10 X 50MM - POLIDO`

## 🛠️ Scripts Úteis

| Script | Descrição |
|--------|-----------|
| `check-system.ps1` | Verifica requisitos do sistema |
| `start-backend.ps1` | Inicia o backend automaticamente |
| `start-frontend.ps1` | Inicia o frontend automaticamente |
| `git-setup.ps1` | Configura e envia para GitHub |
| `git-commit.ps1` | Commit e push rápidos |
| `backend/demo.py` | Demonstração com exemplos |
| `backend/test_api.py` | Testa todos os endpoints da API |

## 🧪 Testando a API

```powershell
cd backend
python test_api.py
```

Ou acesse a documentação interativa: http://localhost:8000/docs

## 🔍 Estrutura Visual

```
📦 pdm-project
├── 📄 README.md                 ← Você está aqui!
├── 🚀 QUICKSTART.md            ← Comece aqui
├── 🔧 INSTALL.md               ← Instalação
├── 📖 USAGE.md                 ← Como usar
├── 🔨 check-system.ps1         ← Verificar sistema
├── ▶️ start-backend.ps1        ← Iniciar backend
├── ▶️ start-frontend.ps1       ← Iniciar frontend
│
├── 🐍 backend/                 ← Python/FastAPI
│   ├── app/
│   │   ├── main.py            ← Entrada da API
│   │   ├── models/            ← Modelos de dados
│   │   ├── routes/            ← Endpoints
│   │   └── services/          ← Lógica de negócio
│   ├── tests/                 ← Testes
│   ├── demo.py                ← Demonstração
│   └── requirements.txt       ← Dependências
│
├── ⚛️ frontend/                ← React
│   ├── src/
│   │   ├── App.js             ← App principal
│   │   ├── pages/             ← Páginas
│   │   └── services/          ← API client
│   └── package.json           ← Dependências
│
└── 📚 docs/                    ← Documentação
    ├── ARCHITECTURE.md        ← Arquitetura
    ├── TECHNICAL_TERMS.md     ← Termos técnicos
    └── INDEX.md               ← Índice
```

## 🆘 Precisa de Ajuda?

### Problema Comum #1: "python não é reconhecido"
```powershell
# Solução: Use 'py' em vez de 'python'
py --version
```

### Problema Comum #2: "Scripts is disabled"
```powershell
# Solução: Ajuste a política de execução
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problema Comum #3: Porta já em uso
```powershell
# Backend: Mude a porta
python -m uvicorn app.main:app --reload --port 8001

# Frontend: O React perguntará automaticamente
```

### Mais Ajuda
- 📖 Consulte [INSTALL.md](INSTALL.md) para troubleshooting detalhado
- 🔍 Veja [docs/INDEX.md](docs/INDEX.md) para toda a documentação
- 💻 Acesse http://localhost:8000/docs para API docs

---

**Versão**: 1.0.0  
**Última atualização**: Novembro 2025  
**Status**: ✅ Produção  
**Licença**: MIT
