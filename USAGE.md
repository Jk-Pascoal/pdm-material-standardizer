# Guia de Uso - Sistema PDM Material Standardizer

> Nota: documento histórico do protótipo. Consulte o README para o escopo vigente. Exemplos são ilustrativos; scores e flags não atestam conformidade técnica.

## Visão Geral

Este sistema padroniza descrições de materiais conforme normas PDM (Product Data Management) e DAMA (Data Management Association).

## Formato de Padronização

**Estrutura de saída:**
```
[CATEGORIA] - [TIPO] - [ESPECIFICAÇÃO] - [MATERIAL] - [DIMENSÕES] - [ACABAMENTO]
```

## Exemplos de Uso

### Exemplo 1: Parafuso
**Entrada:** `parafuso sextavado m10 x 50 aço inox`

**Saída:** `FIXADOR - PARAFUSO - SEXTAVADO - AÇO INOXIDÁVEL - M10 X 50MM`

### Exemplo 2: Tubo
**Entrada:** `tubo pvc 50mm`

**Saída:** `TUBULAÇÃO - TUBO - PVC - Ø50MM`

### Exemplo 3: Cabo Elétrico
**Entrada:** `cabo eletrico 2.5mm cobre`

**Saída:** `ELÉTRICO - CABO - COBRE - 2.5MM`

### Exemplo 4: Chapa
**Entrada:** `chapa de aço 1020 3mm`

**Saída:** `METALÚRGICO - CHAPA - AÇO CARBONO - 3MM`

## Categorias Suportadas

- **FIXADOR**: Parafusos, porcas, arruelas, rebites
- **TUBULAÇÃO**: Tubos, conexões, válvulas
- **METALÚRGICO**: Chapas, barras, perfis
- **ELÉTRICO**: Cabos, fios, condutores, disjuntores
- **MECÂNICO**: Rolamentos, engrenagens, correias
- **HIDRÁULICO**: Mangueiras, cilindros, bombas
- **GERAL**: Outros materiais

## Materiais Reconhecidos

- Aço / Aço Inoxidável / Aço Galvanizado / Aço Carbono
- Alumínio
- Bronze / Latão / Cobre
- Plástico / PVC / Polipropileno / Nylon

## Usando a Interface Web

### 1. Página Principal

1. Digite a descrição do material no campo de texto
2. (Opcional) Forneça uma dica de categoria
3. Clique em "Padronizar"
4. Veja o resultado com todos os campos extraídos

### 2. Dicas de Categoria

Fornecer uma categoria pode melhorar a precisão:
- "fixador" para parafusos, porcas
- "eletrico" para cabos, fios
- "tubulacao" para tubos, conexões

### 3. Interpretando Resultados

**Confiança:**
- 100%: Todos os campos identificados
- 75-99%: Maioria dos campos identificados
- 50-74%: Campos essenciais identificados
- < 50%: Descrição incompleta, necessita revisão

**Sugestões:**
- O sistema fornece sugestões quando detecta informações faltantes
- Revise e complete a descrição original se necessário

## Usando a API

### Endpoint: Padronização Simples

```bash
POST http://localhost:8000/api/v1/standardize/
Content-Type: application/json

{
  "description": "parafuso sextavado m10 x 50 aço inox",
  "category_hint": null,
  "apply_suggestions": true
}
```

### Endpoint: Padronização em Lote

```bash
POST http://localhost:8000/api/v1/standardize/batch
Content-Type: application/json

[
  "parafuso m8 x 30",
  "tubo pvc 50mm",
  "chapa aço 3mm"
]
```

### Endpoint: Listar Categorias

```bash
GET http://localhost:8000/api/v1/standardize/categories
```

### Endpoint: Listar Materiais

```bash
GET http://localhost:8000/api/v1/standardize/materials
```

## Boas Práticas

### ✅ DO - Faça

1. **Inclua dimensões:** "parafuso m10 x 50" em vez de "parafuso"
2. **Especifique material:** "aço inox" em vez de "metal"
3. **Use termos técnicos:** "sextavado" em vez de "cabeça sextavada"
4. **Seja consistente:** Use sempre as mesmas abreviações

### ❌ DON'T - Não Faça

1. **Abreviações excessivas:** "prf m10" em vez de "parafuso m10"
2. **Informações ambíguas:** "material cinza" em vez do material real
3. **Múltiplos materiais em uma descrição:** Separe em itens diferentes
4. **Ortografia incorreta:** Pode afetar a detecção

## Dicas para Melhor Desempenho

1. **Ordem não importa:** "aço inox parafuso m10" funciona bem
2. **Acentuação é opcional:** "aco" = "aço"
3. **Maiúsculas/minúsculas:** Não importa, sistema normaliza
4. **Unidades de medida:** Pode usar "mm", "MM", "milímetros"

## Exportação de Dados

Os resultados podem ser exportados em:
- JSON (via API)
- CSV (funcionalidade futura)
- Excel (funcionalidade futura)

## Integração com Sistemas

O sistema pode ser integrado com:
- ERP (Enterprise Resource Planning)
- PLM (Product Lifecycle Management)
- Sistemas de estoque
- Bancos de dados de materiais

## Conformidade com Normas

### PDM (Product Data Management)
- ✅ Nomenclatura única e padronizada
- ✅ Estrutura hierárquica de categorias
- ✅ Atributos obrigatórios definidos
- ✅ Rastreabilidade de alterações

### DAMA (Data Management Association)
- ✅ Qualidade de dados (precisão, completude)
- ✅ Consistência na nomenclatura
- ✅ Governança e padronização
- ✅ Metadados documentados

## Suporte

Para mais informações:
- Documentação da API: http://localhost:8000/docs
- Código fonte: GitHub repository
- Issues e sugestões: GitHub Issues
