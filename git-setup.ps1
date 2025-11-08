# Script de Setup Git - Enviar para GitHub
# Execute este script após criar um repositório no GitHub

Write-Host "================================" -ForegroundColor Cyan
Write-Host "PDM Material Standardizer" -ForegroundColor Cyan
Write-Host "Setup Git & GitHub" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

# Verificar se já tem remote
$hasRemote = git remote -v 2>&1

if ($hasRemote -match "origin") {
    Write-Host "`n✓ Remote 'origin' já configurado" -ForegroundColor Green
    Write-Host "Remote atual:" -ForegroundColor Yellow
    git remote -v
} else {
    Write-Host "`n[1/4] Configurando remote do GitHub..." -ForegroundColor Yellow
    Write-Host "Informe a URL do seu repositório no GitHub:" -ForegroundColor Cyan
    Write-Host "Exemplo: https://github.com/seu-usuario/pdm-material-standardizer.git" -ForegroundColor Gray
    
    $repoUrl = Read-Host "`nURL do repositório"
    
    if ($repoUrl) {
        git remote add origin $repoUrl
        Write-Host "✓ Remote adicionado com sucesso!" -ForegroundColor Green
    } else {
        Write-Host "✗ URL não informada. Execute o comando manualmente:" -ForegroundColor Red
        Write-Host "  git remote add origin https://github.com/SEU-USUARIO/pdm-material-standardizer.git" -ForegroundColor Yellow
        exit 1
    }
}

# Renomear branch para main
Write-Host "`n[2/4] Renomeando branch para 'main'..." -ForegroundColor Yellow
git branch -M main
Write-Host "✓ Branch renomeada para 'main'" -ForegroundColor Green

# Verificar se há commits
$hasCommits = git log --oneline 2>&1

if ($hasCommits -match "fatal") {
    Write-Host "`n[3/4] Fazendo commit inicial..." -ForegroundColor Yellow
    git add .
    git commit -m "Initial commit: Sistema PDM Material Standardizer v1.0.0

- Backend completo com FastAPI
- Frontend React com Material-UI
- Processamento NLP para padronização
- Validação PDM/DAMA
- Documentação completa
- Scripts de inicialização"
    Write-Host "✓ Commit inicial criado!" -ForegroundColor Green
} else {
    Write-Host "`n[3/4] Commit inicial já existe" -ForegroundColor Green
}

# Push para GitHub
Write-Host "`n[4/4] Enviando para GitHub..." -ForegroundColor Yellow
git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Código enviado para GitHub com sucesso!" -ForegroundColor Green
    
    # Criar tag
    Write-Host "`n[*] Criando tag v1.0.0..." -ForegroundColor Yellow
    git tag -a v1.0.0 -m "Release v1.0.0 - Sistema completo de padronização PDM/DAMA"
    git push --tags
    Write-Host "✓ Tag v1.0.0 criada e enviada!" -ForegroundColor Green
} else {
    Write-Host "✗ Erro ao enviar para GitHub" -ForegroundColor Red
    Write-Host "Verifique:" -ForegroundColor Yellow
    Write-Host "  1. URL do repositório está correta" -ForegroundColor Gray
    Write-Host "  2. Você tem permissão de escrita" -ForegroundColor Gray
    Write-Host "  3. Está autenticado no Git" -ForegroundColor Gray
    exit 1
}

Write-Host "`n================================" -ForegroundColor Green
Write-Host "✅ SETUP CONCLUÍDO!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green

Write-Host "`nPróximos passos:" -ForegroundColor Cyan
Write-Host "1. Acesse seu repositório no GitHub" -ForegroundColor White
Write-Host "2. Verifique se todos os arquivos foram enviados" -ForegroundColor White
Write-Host "3. Opcionalmente, crie um Release a partir da tag v1.0.0" -ForegroundColor White

Write-Host "`nRepositório:" -ForegroundColor Cyan
git remote get-url origin

Write-Host "`nConsulte GIT_GUIDE.md para mais comandos Git`n" -ForegroundColor Gray
