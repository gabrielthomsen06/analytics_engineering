# Analytics Engineering — Pipeline com PostgreSQL e LLM

Pipeline de engenharia de dados que ingere arquivos CSV brutos, materializa um modelo relacional em PostgreSQL e gera insights em linguagem natural sobre o comportamento de compra dos clientes utilizando um LLM local (Llama 3 via Ollama).

## Visão geral

O projeto demonstra um fluxo ponta-a-ponta de _analytics engineering_ em escala didática:

1. **Ingestão** — leitura dos CSVs em `data/raw/` (clientes, produtos, compras).
2. **Modelagem** — criação do schema relacional `sales` no PostgreSQL.
3. **Carga** — inserção dos dados nas tabelas via SQLAlchemy + pandas.
4. **Consulta analítica** — agregação por cliente (total de compras e gasto).
5. **Geração de insights** — envio dos resultados a um LLM local que produz comentários analíticos em português, persistidos em `data/processed/insights.csv`.

## Objetivo

Servir como referência prática de como combinar **engenharia de dados tradicional** (SQL, ETL, modelagem dimensional simples) com **GenAI** para enriquecer entregáveis analíticos com narrativa automatizada.

## Tecnologias utilizadas

| Camada | Stack |
| --- | --- |
| Linguagem | Python 3.10+ |
| Banco de dados | PostgreSQL 14+ |
| ORM / driver | SQLAlchemy, psycopg2 |
| Manipulação de dados | pandas |
| LLM local | [Ollama](https://ollama.com/) com modelo `llama3` |
| Orquestração de prompt | LangChain (`langchain-core`, `langchain-community`) |
| Configuração | python-dotenv |

## Estrutura do repositório

```
analytics_engineering/
├── data/
│   ├── raw/                  # CSVs de origem (clientes, produtos, compras)
│   └── processed/            # Saídas geradas pelo pipeline (insights.csv)
├── sql/
│   ├── schema.sql            # DDL do schema sales
│   └── analytics_query.sql   # Consulta analítica de exemplo
├── src/
│   ├── db.py                 # Conexão e configuração via .env
│   ├── create_database.py    # Cria/recria o schema sales
│   ├── load_data.py          # Carrega CSVs nas tabelas
│   ├── query_database.py     # Executa consulta analítica
│   └── generate_insights.py  # Gera insights com LLM e exporta CSV
├── run_pipeline.py           # Orquestrador end-to-end
├── requirements.txt
├── .env.example
└── README.md
```

## Pré-requisitos

- Python 3.10 ou superior
- PostgreSQL acessível (local ou container)
- [Ollama](https://ollama.com/download) instalado e com o modelo `llama3` disponível:
  ```bash
  ollama pull llama3
  ```

## Configuração

1. Clone o repositório e instale as dependências:
   ```bash
   git clone https://github.com/<seu-usuario>/analytics_engineering.git
   cd analytics_engineering
   python -m venv .venv
   source .venv/bin/activate          # Linux/macOS
   .venv\Scripts\activate             # Windows
   pip install -r requirements.txt
   ```

2. Copie o template de variáveis de ambiente e ajuste as credenciais:
   ```bash
   cp .env.example .env
   ```
   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=analyticsdb
   DB_USER=analytics
   DB_PASSWORD=change-me
   DB_SCHEMA=sales
   ```

3. Garanta que o banco e o usuário definidos em `.env` existam. Exemplo:
   ```sql
   CREATE DATABASE analyticsdb;
   CREATE USER analytics WITH PASSWORD 'change-me';
   GRANT ALL PRIVILEGES ON DATABASE analyticsdb TO analytics;
   ```

## Execução

Pipeline completo:

```bash
python run_pipeline.py
```

Ou cada etapa de forma isolada (a partir da raiz do projeto):

```bash
python -m src.create_database    # cria o schema e as tabelas
python -m src.load_data          # carrega os CSVs em sales.*
python -m src.query_database     # roda a consulta analítica
python -m src.generate_insights  # gera insights com o LLM
```

Após a execução, os insights gerados ficam em `data/processed/insights.csv`.

## Fluxograma do pipeline

```mermaid
flowchart TD
    A["CSVs em data/raw/<br/>(clientes, produtos, compras)"] --> B[create_database.py]
    B --> C["Schema sales criado<br/>no PostgreSQL"]
    C --> D[load_data.py]
    A --> D
    D --> E["Tabelas populadas:<br/>sales.clientes / produtos / compras"]
    E --> F[query_database.py]
    F --> G["Agregação por cliente<br/>(total de compras e gasto)"]
    E --> H[generate_insights.py]
    H --> I["LLM local (Ollama / llama3)<br/>via LangChain"]
    I --> J["data/processed/insights.csv"]
```

## Próximos passos sugeridos

- Adicionar testes automatizados (pytest) para os módulos de carga e consulta.
- Containerizar o ambiente (PostgreSQL + Ollama) com Docker Compose.
- Substituir os scripts soltos por uma orquestração com Airflow, Prefect ou Dagster.
- Versionar transformações SQL com dbt e adotar o padrão medallion (raw / staging / marts).

## Licença

Distribuído sob a licença MIT. Veja `LICENSE` para mais detalhes.
