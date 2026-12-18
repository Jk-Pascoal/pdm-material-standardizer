# PDM Material Standardizer

Protótipo experimental de API e interface web para estruturar descrições de materiais industriais. O projeto explora extração de atributos com regras e expressões regulares, como exercício de PDM e qualidade de dados.

> [!IMPORTANT]
> **Status: protótipo de desenvolvimento, não homologado para produção.** Este projeto não é o núcleo do Pascoal Data. A validação é heurística; não comprova conformidade com normas técnicas, DAMA ou requisitos específicos de clientes.

## O que o código demonstra

- Identificação de categorias, tipos, composição, especificações, dimensões e acabamento por regras.
- Padronização individual e processamento em lote via FastAPI.
- Interface React em JavaScript e endpoints de materiais com SQLAlchemy.
- Score ponderado de preenchimento de atributos e sugestões de revisão.

O campo `confidence` é uma medida heurística de completude (não uma probabilidade calibrada de acerto). Não utilize `validated` ou as flags de metadados como certificação técnica.

## Estrutura

```text
backend/
  app/main.py
  app/database.py
  app/models/
  app/routes/
  app/services/
  init_db.py
  requirements.txt
  tests/
frontend/
  package.json
  public/
  src/
docs/
```

## Execução local

Python 3.11 recomendado para as dependências fixadas do protótipo; Node.js/npm para a interface. Não exponha o servidor de desenvolvimento à rede pública.

No diretório `backend`:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python init_db.py
python -m uvicorn app.main:app --reload --host 127.0.0.1
```

A documentação interativa fica em http://localhost:8000/docs. Em outro terminal, no diretório `frontend`:

```bash
npm install
npm start
```

## Experimento reproduzível

```bash
curl -X POST http://localhost:8000/api/v1/standardize/ -H "Content-Type: application/json" -d '{"description":"parafuso sextavado m10 x 50mm aço inox"}'
```

O leitor pode examinar a descrição e os atributos retornados pela API. Caso nenhum acabamento esteja presente na entrada, ele deve permanecer ausente, em vez de ser inventado. O repositório não promete que todos os demais atributos serão tecnicamente corretos.

## Testes

No diretório `backend`:

```bash
python -m pytest tests/ -v
```

## Limitações explícitas

- Dicionários e padrões limitados; não há avaliação publicada sobre um catálogo industrial representativo.
- O tratamento de medidas e unidades necessita validação técnica adicional.
- O score de completude não é acurácia, e as regras de validação não substituem revisão de especialista.
- Não há evidência de segurança, escalabilidade, integração ERP, certificação ou implantação produtiva.

Para a iniciativa atual de governança industrial, consulte a [vitrine pública do Pascoal Data](https://github.com/Jk-Pascoal/pascoal-data-showcase). Os projetos são independentes.

## Licença

[MIT](LICENSE).
