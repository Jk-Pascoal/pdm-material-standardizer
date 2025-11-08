# Script de Inicialização Rápida - Frontend
# Execute este script para configurar e iniciar o frontend

Write-Host "================================" -ForegroundColor Cyan
Write-Host "PDM Material Standardizer" -ForegroundColor Cyan
Write-Host "Inicializando Frontend..." -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

# Navegar para o diretório do frontend
Set-Location -Path "$PSScriptRoot\frontend"

# Verificar se node_modules existe
if (-Not (Test-Path "node_modules")) {
    Write-Host "`n[1/2] Instalando dependências npm..." -ForegroundColor Yellow
    npm install
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Erro ao instalar dependências!" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "`n[1/2] Dependências já instaladas" -ForegroundColor Green
}

Write-Host "`n================================" -ForegroundColor Green
Write-Host "Configuração concluída!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green

# Iniciar servidor de desenvolvimento
Write-Host "`nIniciando servidor em http://localhost:3000...`n" -ForegroundColor Cyan

npm start
