# Script de Inicialização Rápida - Backend
# Execute este script para configurar e iniciar o backend

Write-Host "================================" -ForegroundColor Cyan
Write-Host "PDM Material Standardizer" -ForegroundColor Cyan
Write-Host "Inicializando Backend..." -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

# Navegar para o diretório do backend
Set-Location -Path "$PSScriptRoot\backend"

# Verificar se o ambiente virtual existe
if (-Not (Test-Path "venv")) {
    Write-Host "`n[1/5] Criando ambiente virtual..." -ForegroundColor Yellow
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Erro ao criar ambiente virtual!" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "`n[1/5] Ambiente virtual já existe" -ForegroundColor Green
}

# Ativar ambiente virtual
Write-Host "`n[2/5] Ativando ambiente virtual..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Instalar dependências
Write-Host "`n[3/5] Instalando dependências..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "Erro ao instalar dependências!" -ForegroundColor Red
    exit 1
}

# Verificar se o arquivo .env existe
if (-Not (Test-Path ".env")) {
    Write-Host "`n[4/5] Criando arquivo .env..." -ForegroundColor Yellow
    Copy-Item ".env.example" ".env"
} else {
    Write-Host "`n[4/5] Arquivo .env já existe" -ForegroundColor Green
}

# Inicializar banco de dados
Write-Host "`n[5/5] Inicializando banco de dados..." -ForegroundColor Yellow
python init_db.py

Write-Host "`n================================" -ForegroundColor Green
Write-Host "Configuração concluída!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green

# Iniciar servidor
Write-Host "`nIniciando servidor em http://localhost:8000..." -ForegroundColor Cyan
Write-Host "Documentação da API: http://localhost:8000/docs`n" -ForegroundColor Cyan

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
