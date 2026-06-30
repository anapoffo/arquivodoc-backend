# ArquivoDoc API

API para controle de empréstimo de documentos arquivísticos. Permite cadastrar documentos, registrar empréstimos, acompanhar prazos de devolução e registrar devoluções.

## Tecnologias utilizadas

- Python 3.14
- Flask
- Flask-OpenAPI3 (Swagger)
- SQLAlchemy
- SQLite

## Estrutura do projeto

```
arquivodoc-backend/
  model/
    base.py         (classe base dos modelos)
    documento.py    (modelo da tabela de documentos)
    emprestimo.py   (modelo da tabela de empréstimos)
  schemas/
    documento.py    (schemas de entrada e saída para documentos)
    emprestimo.py   (schemas de entrada e saída para empréstimos)
    error.py        (schema de erro padrão)
  database/         (banco de dados SQLite, gerado automaticamente)
  log/              (arquivos de log, gerados automaticamente)
  app.py            (rotas da API)
  logger.py         (configuração de logs)
  requirements.txt  (dependências do projeto)
```

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/anapoffo/arquivodoc-backend.git
cd arquivodoc-backend
```

### 2. Instale as dependências

```bash
python -m pip install -r requirements.txt
```

### 3. Execute a API

```bash
python -m flask run
```

A API estará disponível em: http://127.0.0.1:5000

## Documentação

Acesse a documentação interativa (Swagger) em: http://127.0.0.1:5000/openapi/swagger

## Rotas disponíveis

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | /documento | Cadastra um novo documento |
| GET | /documentos | Lista todos os documentos |
| DELETE | /documento | Remove um documento pelo id |
| POST | /emprestimo | Registra a saída de um documento |
| GET | /emprestimos | Lista todos os empréstimos ativos |
| PUT | /devolucao | Registra a devolução de um documento |