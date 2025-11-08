# Script de Verificação do Sistema
# Verifica se todos os requisitos estão instalados

Write-Host "================================" -ForegroundColor Cyan
Write-Host "PDM Material Standardizer" -ForegroundColor Cyan
Write-Host "Verificação do Sistema" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

$allOk = $true

# Verificar Python
Write-Host "`n[1/5] Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($pythonVersion -match "Python 3\.(\d+)") {
        $minorVersion = [int]$Matches[1]
        if ($minorVersion -ge 10) {
            Write-Host "  ✓ $pythonVersion" -ForegroundColor Green
        } else {
            Write-Host "  ✗ Python 3.10+ necessário. Versão atual: $pythonVersion" -ForegroundColor Red
            $allOk = $false
        }
    } else {
        Write-Host "  ✗ Python não encontrado ou versão inválida" -ForegroundColor Red
        $allOk = $false
    }
} catch {
    Write-Host "  ✗ Python não instalado ou não está no PATH" -ForegroundColor Red
    Write-Host "    Baixe em: https://www.python.org/downloads/" -ForegroundColor Yellow
    $allOk = $false
}

# Verificar Node.js
Write-Host "`n[2/5] Verificando Node.js..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version 2>&1
    if ($nodeVersion -match "v(\d+)\.") {
        $majorVersion = [int]$Matches[1]
        if ($majorVersion -ge 16) {
            Write-Host "  ✓ Node.js $nodeVersion" -ForegroundColor Green
        } else {
            Write-Host "  ✗ Node.js 16+ necessário. Versão atual: $nodeVersion" -ForegroundColor Red
            $allOk = $false
        }
    } else {
        Write-Host "  ✗ Node.js não encontrado" -ForegroundColor Red
        $allOk = $false
    }
} catch {
    Write-Host "  ✗ Node.js não instalado ou não está no PATH" -ForegroundColor Red
    Write-Host "    Baixe em: https://nodejs.org/" -ForegroundColor Yellow
    $allOk = $false
}

# Verificar npm
Write-Host "`n[3/5] Verificando npm..." -ForegroundColor Yellow
try {
    $npmVersion = npm --version 2>&1
    Write-Host "  ✓ npm $npmVersion" -ForegroundColor Green
} catch {
    Write-Host "  ✗ npm não instalado (geralmente vem com Node.js)" -ForegroundColor Red
    $allOk = $false
}

# Verificar Git
Write-Host "`n[4/5] Verificando Git..." -ForegroundColor Yellow
try {
    $gitVersion = git --version 2>&1
    Write-Host "  ✓ $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "  ⚠ Git não instalado (opcional)" -ForegroundColor Yellow
    Write-Host "    Recomendado para versionamento" -ForegroundColor Gray
}

# Verificar estrutura de diretórios
Write-Host "`n[5/5] Verificando estrutura do projeto..." -ForegroundColor Yellow
$requiredDirs = @(
    "backend",
    "backend\app",
    "backend\app\models",
    "backend\app\routes",
    "backend\app\services",
    "backend\tests",
    "frontend",
    "frontend\src",
    "frontend\public",
    "docs"
)

$missingDirs = @()
foreach ($dir in $requiredDirs) {
    $fullPath = Join-Path $PSScriptRoot $dir
    if (-Not (Test-Path $fullPath)) {
        $missingDirs += $dir
    }
}

if ($missingDirs.Count -eq 0) {
    Write-Host "  ✓ Todos os diretórios encontrados" -ForegroundColor Green
} else {
    Write-Host "  ✗ Diretórios faltando:" -ForegroundColor Red
    foreach ($dir in $missingDirs) {
        Write-Host "    - $dir" -ForegroundColor Red
    }
    $allOk = $false
}

# Verificar arquivos importantes
Write-Host "`n[*] Verificando arquivos importantes..." -ForegroundColor Yellow
$importantFiles = @(
    "backend\requirements.txt",
    "backend\config.py",
    "backend\app\main.py",
    "frontend\package.json",
    "frontend\src\App.js",
    "README.md"
)

$missingFiles = @()
foreach ($file in $importantFiles) {
    $fullPath = Join-Path $PSScriptRoot $file
    if (-Not (Test-Path $fullPath)) {
        $missingFiles += $file
    }
}

if ($missingFiles.Count -eq 0) {
    Write-Host "  ✓ Todos os arquivos encontrados" -ForegroundColor Green
} else {
    Write-Host "  ✗ Arquivos faltando:" -ForegroundColor Red
    foreach ($file in $missingFiles) {
        Write-Host "    - $file" -ForegroundColor Red
    }
    $allOk = $false
}

# Resumo final
Write-Host "`n================================" -ForegroundColor Cyan
if ($allOk) {
    Write-Host "✅ SISTEMA OK!" -ForegroundColor Green
    Write-Host "================================" -ForegroundColor Cyan
    Write-Host "`nPróximos passos:" -ForegroundColor Cyan
    Write-Host "1. Abra um terminal e execute: .\start-backend.ps1" -ForegroundColor White
    Write-Host "2. Abra outro terminal e execute: .\start-frontend.ps1" -ForegroundColor White
    Write-Host "3. Acesse http://localhost:3000 no navegador" -ForegroundColor White
    Write-Host "`nConsulte QUICKSTART.md para mais detalhes" -ForegroundColor Gray
} else {
    Write-Host "❌ PROBLEMAS ENCONTRADOS" -ForegroundColor Red
    Write-Host "================================" -ForegroundColor Cyan
    Write-Host "`nCorreja os problemas acima e execute novamente." -ForegroundColor Yellow
    Write-Host "Consulte INSTALL.md para instruções detalhadas" -ForegroundColor Gray
}

Write-Host ""
