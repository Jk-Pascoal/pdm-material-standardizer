# PDM Material Standardizer - Guia Completo

> Nota: documento histórico do protótipo. Consulte o README para o escopo vigente. Exemplos são ilustrativos; scores e flags não atestam conformidade técnica.

## 📚 Índice de Documentação

Este projeto contém documentação completa em vários arquivos. Use este índice para navegar:

### 🚀 Início Rápido
- **[QUICKSTART.md](QUICKSTART.md)** - Comece aqui! Instruções para rodar o app rapidamente
- **[INSTALL.md](INSTALL.md)** - Guia de instalação detalhado passo a passo

### 📖 Uso e Operação
- **[USAGE.md](USAGE.md)** - Manual de uso completo com exemplos
- **[docs/TECHNICAL_TERMS.md](docs/TECHNICAL_TERMS.md)** - Categorias, materiais e termos técnicos

### 🏗️ Arquitetura e Desenvolvimento
- **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** - Arquitetura do sistema e decisões técnicas
- **[README.md](README.md)** - Visão geral do projeto

## 🎯 Para Diferentes Perfis de Usuário

### 👤 Usuário Final
1. Leia [QUICKSTART.md](QUICKSTART.md) para iniciar rapidamente
2. Consulte [USAGE.md](USAGE.md) para aprender a usar
3. Veja [TECHNICAL_TERMS.md](docs/TECHNICAL_TERMS.md) para entender os termos

### 👨‍💻 Desenvolvedor
1. Siga [INSTALL.md](INSTALL.md) para configurar o ambiente
2. Estude [ARCHITECTURE.md](docs/ARCHITECTURE.md) para entender a estrutura
3. Execute os testes em `backend/tests/`

### 🔧 Administrador de Sistema
1. Revise [INSTALL.md](INSTALL.md) para requisitos de infraestrutura
2. Consulte [ARCHITECTURE.md](docs/ARCHITECTURE.md) para deployment
3. Configure conforme [README.md](README.md)

## 🏃 Início Rápido (Resumo)

### Windows PowerShell

**Terminal 1 - Backend:**
```powershell
.\start-backend.ps1
```

**Terminal 2 - Frontend:**
```powershell
.\start-frontend.ps1
```

Acesse: http://localhost:3000

## 📝 Estrutura do Projeto

```
pdm-project/
├── README.md                    # Visão geral
├── QUICKSTART.md               # Início rápido
├── INSTALL.md                  # Instalação detalhada
├── USAGE.md                    # Manual de uso
├── start-backend.ps1           # Script de início backend
├── start-frontend.ps1          # Script de início frontend
│
├── backend/                    # API FastAPI
│   ├── app/
│   │   ├── main.py            # Aplicação principal
│   │   ├── models/            # Modelos de dados
│   │   ├── routes/            # Endpoints API
│   │   ├── services/          # Lógica de negócio
│   │   └── database.py        # Configuração DB
│   ├── tests/                 # Testes
│   ├── demo.py                # Demonstração
│   ├── test_api.py            # Teste da API
│   ├── init_db.py             # Inicialização DB
│   ├── requirements.txt       # Dependências Python
│   └── config.py              # Configurações
│
├── frontend/                   # Interface React
│   ├── src/
│   │   ├── App.js             # Componente raiz
│   │   ├── pages/             # Páginas
│   │   └── services/          # Cliente API
│   └── package.json           # Dependências Node
│
└── docs/                       # Documentação
    ├── ARCHITECTURE.md         # Arquitetura do sistema
    └── TECHNICAL_TERMS.md      # Termos técnicos
```

## 🛠️ Tecnologias Principais

### Backend
- **Python 3.10+**
- **FastAPI** - Framework web
- **SQLAlchemy** - ORM
- **Pydantic** - Validação
- **NLTK** - Processamento de texto

### Frontend
- **React 18**
- **Material-UI** - Componentes UI
- **Axios** - Cliente HTTP
- **React Query** - Estado

## 📊 Exemplos de Uso

### Entrada
```
parafuso sextavado m10 x 50 aço inox
```

### Saída Padronizada
```
FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL - M10 X 50MM
```

## 🔗 Links Úteis

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 📞 Scripts Úteis

### Backend
```powershell
# Iniciar servidor
python -m uvicorn app.main:app --reload

# Executar testes
pytest tests/ -v

# Demonstração
python demo.py

# Testar API
python test_api.py

# Inicializar DB
python init_db.py
```

### Frontend
```powershell
# Instalar dependências
npm install

# Iniciar desenvolvimento
npm start

# Build para produção
npm run build

# Executar testes
npm test
```

## ✅ Checklist de Verificação

### Primeira Instalação
- [ ] Python 3.10+ instalado
- [ ] Node.js 16+ instalado
- [ ] Git instalado
- [ ] Executou `start-backend.ps1`
- [ ] Executou `start-frontend.ps1`
- [ ] Backend respondendo em http://localhost:8000
- [ ] Frontend acessível em http://localhost:3000
- [ ] Testou uma padronização

### Desenvolvimento
- [ ] Ambiente virtual ativado
- [ ] Dependências instaladas
- [ ] Banco de dados inicializado
- [ ] Testes passando
- [ ] API documentada
- [ ] Código versionado

## 🆘 Problemas Comuns

### "python não é reconhecido"
```powershell
# Usar py em vez de python
py -m venv venv
```

### "Scripts is disabled"
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "Port already in use"
```powershell
# Backend: Mudar porta
python -m uvicorn app.main:app --reload --port 8001

# Frontend: O React perguntará automaticamente
```

### Import errors no Python
```powershell
# Reinstalar dependências
pip install -r requirements.txt --force-reinstall
```

## 📈 Próximos Passos

### Fase 1 - Atual ✅
- [x] Padronização simples
- [x] Interface web básica
- [x] API REST
- [x] Validação PDM/DAMA

### Fase 2 - Em Planejamento
- [ ] Processamento em lote (CSV/Excel)
- [ ] Exportação de resultados
- [ ] Histórico persistente
- [ ] Autenticação de usuários

### Fase 3 - Futuro
- [ ] Machine Learning
- [ ] Dashboard analytics
- [ ] Integração com ERPs
- [ ] Mobile app

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📄 Licença

MIT License - Veja LICENSE para detalhes

## 👥 Suporte

- **Documentação**: Consulte os arquivos .md neste projeto
- **Issues**: Abra uma issue no repositório
- **API Docs**: http://localhost:8000/docs

## 🎓 Recursos Adicionais

### Normas e Padrões
- **PDM (Product Data Management)**: Gestão de dados de produtos
- **DAMA (Data Management Association)**: Melhores práticas em gestão de dados
- **ISO Standards**: Normas internacionais
- **ABNT**: Normas brasileiras

### Aprendizado
- FastAPI: https://fastapi.tiangolo.com
- React: https://react.dev
- Material-UI: https://mui.com
- SQLAlchemy: https://www.sqlalchemy.org

---

**Versão**: 1.0.0  
**Última Atualização**: Novembro 2025  
**Autor**: Sistema PDM Material Standardizer  
**Status**: Protótipo experimental
