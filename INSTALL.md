# Guia de Instalação - Sistema PDM Material Standardizer

## Requisitos
- Python 3.10 ou superior
- Node.js 16+ e npm
- Git

## Instalação do Backend

### 1. Criar e ativar ambiente virtual

**Windows (PowerShell):**
```powershell
# Navegar para a pasta do backend
cd backend

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
.\venv\Scripts\Activate.ps1

# Se houver erro de política de execução:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 2. Instalar dependências
```powershell
pip install -r requirements.txt
```

### 3. Configurar variáveis de ambiente
```powershell
# Copiar arquivo de exemplo
copy .env.example .env

# Editar .env com suas configurações
notepad .env
```

### 4. Inicializar banco de dados
```powershell
python init_db.py
```

### 5. Executar o servidor
```powershell
# Desenvolvimento (com auto-reload)
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Ou simplesmente:
python app/main.py
```

O backend estará disponível em: http://localhost:8000

Documentação da API: http://localhost:8000/docs

## Instalação do Frontend

### 1. Instalar dependências
```powershell
# Navegar para a pasta do frontend
cd frontend

# Instalar pacotes npm
npm install
```

### 2. Configurar variáveis de ambiente
```powershell
# O arquivo .env já está criado
# Verifique se a URL da API está correta
notepad .env
```

### 3. Executar o servidor de desenvolvimento
```powershell
npm start
```

O frontend estará disponível em: http://localhost:3000

## Executar Testes

### Backend
```powershell
cd backend
pytest tests/ -v --cov
```

### Frontend
```powershell
cd frontend
npm test
```

## Problemas Comuns

### Erro: "python não é reconhecido"
- Certifique-se de que Python está instalado e adicionado ao PATH
- Tente usar `py` em vez de `python`

### Erro: "Cannot be loaded because running scripts is disabled"
- Execute: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Erro de importação no Python
- Verifique se o ambiente virtual está ativado
- Reinstale as dependências: `pip install -r requirements.txt`

### Porta já em uso
- Backend: Altere a porta em `app/main.py` ou use: `python -m uvicorn app.main:app --reload --port 8001`
- Frontend: O React geralmente pergunta se deseja usar outra porta

## Próximos Passos

1. Acesse http://localhost:3000 no navegador
2. Digite uma descrição de material
3. Veja a padronização automática
4. Explore a documentação da API em http://localhost:8000/docs

## Suporte

Para problemas ou dúvidas, consulte a documentação ou abra uma issue no repositório.
