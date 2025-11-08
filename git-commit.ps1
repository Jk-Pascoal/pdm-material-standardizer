# Script de Commit Rápido
# Use este script para fazer commits rápidos

param(
    [Parameter(Mandatory=$false)]
    [string]$Message = ""
)

Write-Host "================================" -ForegroundColor Cyan
Write-Host "Git Quick Commit" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

# Verificar se há mudanças
$status = git status --porcelain

if (-not $status) {
    Write-Host "`n✓ Nenhuma mudança para commitar" -ForegroundColor Green
    exit 0
}

# Mostrar mudanças
Write-Host "`nArquivos modificados:" -ForegroundColor Yellow
git status --short

# Pedir mensagem se não foi fornecida
if (-not $Message) {
    Write-Host "`nDigite a mensagem do commit:" -ForegroundColor Cyan
    Write-Host "Exemplos:" -ForegroundColor Gray
    Write-Host "  feat: adiciona nova funcionalidade" -ForegroundColor Gray
    Write-Host "  fix: corrige bug na padronização" -ForegroundColor Gray
    Write-Host "  docs: atualiza documentação" -ForegroundColor Gray
    
    $Message = Read-Host "`nMensagem"
}

if (-not $Message) {
    Write-Host "✗ Mensagem não pode estar vazia" -ForegroundColor Red
    exit 1
}

# Adicionar, commitar e enviar
Write-Host "`n[1/3] Adicionando arquivos..." -ForegroundColor Yellow
git add .

Write-Host "[2/3] Fazendo commit..." -ForegroundColor Yellow
git commit -m "$Message"

Write-Host "[3/3] Enviando para GitHub..." -ForegroundColor Yellow
git push

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ Commit realizado e enviado com sucesso!" -ForegroundColor Green
} else {
    Write-Host "`n✗ Erro ao enviar para GitHub" -ForegroundColor Red
    Write-Host "Execute manualmente: git push" -ForegroundColor Yellow
}

Write-Host ""
