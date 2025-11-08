# Quick Start Guide

## Opção 1: Início Rápido (Recomendado)

### Windows PowerShell

**Terminal 1 - Backend:**
```powershell
.\start-backend.ps1
```

**Terminal 2 - Frontend:**
```powershell
.\start-frontend.ps1
```

Se houver erro de política de execução:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Opção 2: Início Manual

Consulte [INSTALL.md](INSTALL.md) para instruções detalhadas.

## Acessar a Aplicação

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## Primeiro Uso

1. Abra http://localhost:3000 no navegador
2. Digite uma descrição de material:
   - Exemplo: "parafuso sextavado m10 x 50 aço inox"
3. Clique em "Padronizar"
4. Veja o resultado padronizado!

## Exemplos para Testar

```
parafuso sextavado m10 x 50 aço inox
tubo pvc 50mm
chapa de aço 1020 3mm
cabo eletrico 2.5mm cobre
porca sextavada m8 galvanizada
arruela lisa m10 aço carbono
```

## Documentação Completa

- [INSTALL.md](INSTALL.md) - Guia de instalação detalhado
- [USAGE.md](USAGE.md) - Manual de uso completo
- [README.md](README.md) - Visão geral do projeto

## Suporte

Para problemas ou dúvidas, consulte a documentação ou verifique:
- Logs do backend no terminal
- Console do navegador (F12) para erros do frontend
- API Docs em http://localhost:8000/docs
