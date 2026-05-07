from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.db import DB_SCHEMA, PROJECT_ROOT, get_engine

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

DATASETS = [
    ("clientes.csv", "clientes"),
    ("produtos.csv", "produtos"),
    ("compras.csv", "compras"),
]


def load_csv(engine, csv_file: Path, table_name: str, schema: str) -> None:
    try:
        df = pd.read_csv(csv_file)
        df.to_sql(table_name, engine, schema=schema, if_exists="append", index=False)
        print(f"Dados de {csv_file.name} inseridos em {schema}.{table_name}.")
    except Exception as exc:
        print(f"Erro ao inserir {csv_file.name} em {schema}.{table_name}: {exc}")
        raise


def run() -> None:
    print("\nIniciando o processo de carga dos dados.\n")
    engine = get_engine()
    for filename, table in DATASETS:
        load_csv(engine, RAW_DATA_DIR / filename, table, DB_SCHEMA)
    print("\nCarga concluída com sucesso.\n")


if __name__ == "__main__":
    run()
