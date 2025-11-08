# Guia de Versionamento Git - PDM Material Standardizer

## 🎯 Configuração Inicial

### 1. Configurar Git (Primeira vez)
```powershell
# Configure seu nome e email
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@exemplo.com"

# Verificar configuração
git config --list
```

### 2. Inicializar Repositório (Já feito! ✅)
```powershell
git init
```

---

## 📝 Comandos Básicos do Git

### Verificar Status
```powershell
# Ver arquivos modificados
git status

# Ver diferenças
git diff
```

### Adicionar Arquivos
```powershell
# Adicionar arquivo específico
git add README.md

# Adicionar todos os arquivos
git add .

# Adicionar pasta específica
git add backend/
```

### Fazer Commit
```powershell
# Commit com mensagem
git commit -m "Mensagem descritiva do commit"

# Commit com mensagem detalhada
git commit -m "Título do commit" -m "Descrição detalhada do que foi alterado"

# Ver histórico de commits
git log
git log --oneline
```

### Branches (Ramificações)
```powershell
# Ver branches
git branch

# Criar nova branch
git branch feature/nova-funcionalidade

# Mudar de branch
git checkout feature/nova-funcionalidade

# Criar e mudar para nova branch
git checkout -b feature/nova-funcionalidade

# Voltar para main
git checkout main

# Deletar branch
git branch -d feature/nova-funcionalidade
```

---

## 🚀 Conectar com GitHub

### 1. Criar Repositório no GitHub
1. Acesse https://github.com
2. Clique em "New Repository"
3. Nome: `pdm-material-standardizer`
4. Descrição: "Sistema de padronização de materiais PDM/DAMA"
5. **NÃO** inicialize com README (já temos)
6. Clique em "Create repository"

### 2. Conectar Repositório Local ao GitHub
```powershell
# Adicionar remote (substitua SEU-USUARIO)
git remote add origin https://github.com/SEU-USUARIO/pdm-material-standardizer.git

# Verificar remote
git remote -v

# Renomear branch para main (se necessário)
git branch -M main
```

### 3. Fazer Push Inicial
```powershell
# Primeiro commit
git add .
git commit -m "Initial commit: Complete PDM Material Standardizer application"

# Enviar para GitHub
git push -u origin main
```

---

## 🔄 Workflow Diário

### Fluxo de Trabalho Recomendado

```powershell
# 1. Ver status atual
git status

# 2. Adicionar mudanças
git add .

# 3. Commit com mensagem descritiva
git commit -m "feat: adiciona nova funcionalidade X"

# 4. Enviar para GitHub
git push
```

---

## 📋 Convenção de Mensagens de Commit

Use prefixos para facilitar o entendimento:

### Tipos de Commit
```
feat:     Nova funcionalidade
fix:      Correção de bug
docs:     Alteração na documentação
style:    Formatação, sem mudança de código
refactor: Refatoração de código
test:     Adiciona ou modifica testes
chore:    Tarefas de manutenção
perf:     Melhoria de performance
```

### Exemplos
```powershell
git commit -m "feat: adiciona processamento em lote"
git commit -m "fix: corrige extração de dimensões para tubos"
git commit -m "docs: atualiza guia de instalação"
git commit -m "refactor: melhora estrutura do NLP processor"
git commit -m "test: adiciona testes para padronização"
```

---

## 🌿 Trabalhando com Branches

### Criar Feature Branch
```powershell
# Criar branch para nova funcionalidade
git checkout -b feature/processamento-lote

# Trabalhar normalmente
# ... fazer alterações ...

# Commit das mudanças
git add .
git commit -m "feat: implementa processamento em lote"

# Enviar branch para GitHub
git push -u origin feature/processamento-lote
```

### Merge de Branch
```powershell
# Voltar para main
git checkout main

# Fazer merge
git merge feature/processamento-lote

# Enviar para GitHub
git push

# Deletar branch local (opcional)
git branch -d feature/processamento-lote

# Deletar branch remota (opcional)
git push origin --delete feature/processamento-lote
```

---

## 🔍 Comandos Úteis

### Ver Histórico
```powershell
# Log completo
git log

# Log resumido
git log --oneline

# Log gráfico
git log --graph --oneline --all

# Ver últimos 5 commits
git log -5
```

### Desfazer Mudanças
```powershell
# Desfazer mudanças não commitadas em arquivo
git checkout -- arquivo.txt

# Desfazer todos os arquivos não commitados
git checkout -- .

# Remover arquivo do staging
git reset HEAD arquivo.txt

# Desfazer último commit (mantém mudanças)
git reset --soft HEAD~1

# Desfazer último commit (remove mudanças)
git reset --hard HEAD~1
```

### Ver Diferenças
```powershell
# Ver mudanças não commitadas
git diff

# Ver mudanças em arquivo específico
git diff arquivo.txt

# Ver mudanças entre commits
git diff commit1 commit2
```

---

## 📦 Arquivos Ignorados (.gitignore)

O arquivo `.gitignore` já está configurado para ignorar:

```gitignore
# Ambientes virtuais
venv/
env/
.venv/

# Python
__pycache__/
*.pyc
*.pyo

# Banco de dados
*.db
*.sqlite

# Node modules
node_modules/

# Variáveis de ambiente
.env
.env.local

# IDEs
.vscode/
.idea/

# Builds
build/
dist/
```

---

## 🏷️ Tags e Versões

### Criar Tag
```powershell
# Tag simples
git tag v1.0.0

# Tag anotada (recomendado)
git tag -a v1.0.0 -m "Versão 1.0.0 - Release inicial"

# Ver tags
git tag

# Enviar tags para GitHub
git push --tags
```

### Criar Release no GitHub
1. Acesse seu repositório no GitHub
2. Clique em "Releases"
3. Clique em "Create a new release"
4. Selecione a tag (ex: v1.0.0)
5. Título: "PDM Material Standardizer v1.0.0"
6. Descrição: Copie do CHANGELOG.md
7. Clique em "Publish release"

---

## 🔄 Atualizar do GitHub (Pull)

```powershell
# Baixar mudanças do GitHub
git pull

# Ou (recomendado)
git fetch
git merge origin/main
```

---

## 🚨 Resolver Conflitos

Se houver conflito ao fazer merge:

```powershell
# 1. Git mostrará os arquivos em conflito
git status

# 2. Abra os arquivos e resolva os conflitos
# Procure por marcadores: <<<<<<<, =======, >>>>>>>

# 3. Adicione os arquivos resolvidos
git add arquivo-resolvido.txt

# 4. Complete o merge
git commit -m "merge: resolve conflitos"

# 5. Envie para GitHub
git push
```

---

## 📊 Comandos Git para este Projeto

### Setup Inicial Completo

```powershell
# 1. Configurar Git (primeira vez)
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@exemplo.com"

# 2. Fazer primeiro commit
git add .
git commit -m "Initial commit: Sistema PDM Material Standardizer v1.0.0

- Backend completo com FastAPI
- Frontend React com Material-UI
- Processamento NLP para padronização
- Validação PDM/DAMA
- Documentação completa
- Scripts de inicialização automatizados"

# 3. Conectar ao GitHub (substitua SEU-USUARIO)
git remote add origin https://github.com/SEU-USUARIO/pdm-material-standardizer.git
git branch -M main
git push -u origin main

# 4. Criar tag da versão
git tag -a v1.0.0 -m "Release v1.0.0 - Sistema completo"
git push --tags
```

### Workflow de Desenvolvimento

```powershell
# Dia a dia:
git status                          # Ver mudanças
git add .                           # Adicionar tudo
git commit -m "feat: sua mudança"   # Commit
git push                            # Enviar para GitHub

# Nova funcionalidade:
git checkout -b feature/nova-feature
# ... desenvolver ...
git add .
git commit -m "feat: implementa nova feature"
git push -u origin feature/nova-feature
# ... criar Pull Request no GitHub ...

# Atualizar do GitHub:
git pull

# Ver histórico:
git log --oneline --graph --all
```

---

## 🔗 Links Úteis

- **GitHub**: https://github.com
- **Git Documentation**: https://git-scm.com/doc
- **Git Cheat Sheet**: https://education.github.com/git-cheat-sheet-education.pdf
- **Conventional Commits**: https://www.conventionalcommits.org/

---

## 📝 Checklist de Setup Git

- [ ] Git instalado
- [ ] Configurar nome e email
- [ ] Repositório inicializado (`git init`) ✅
- [ ] Arquivo .gitignore criado ✅
- [ ] Primeiro commit realizado
- [ ] Repositório criado no GitHub
- [ ] Remote adicionado
- [ ] Push inicial feito
- [ ] README.md visível no GitHub

---

## 🎯 Exemplo Prático Completo

```powershell
# 1. Configurar (primeira vez apenas)
git config --global user.name "João Silva"
git config --global user.email "joao.silva@empresa.com"

# 2. Verificar status
git status

# 3. Adicionar arquivos
git add .

# 4. Commit
git commit -m "Initial commit: PDM Material Standardizer v1.0.0"

# 5. Criar repositório no GitHub
# (faça pelo site)

# 6. Conectar e enviar
git remote add origin https://github.com/joaosilva/pdm-material-standardizer.git
git branch -M main
git push -u origin main

# 7. Criar tag da versão
git tag -a v1.0.0 -m "Release inicial"
git push --tags

# Pronto! Seu código está no GitHub! 🎉
```

---

**Dica Final:** Faça commits frequentes com mensagens descritivas. É melhor ter muitos commits pequenos do que poucos commits grandes!

**Versão**: 1.0.0  
**Data**: Novembro 2025
