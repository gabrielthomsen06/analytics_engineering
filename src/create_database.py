from __future__ import annotations

from pathlib import Path

from src.db import PROJECT_ROOT, get_connection

SCHEMA_FILE = PROJECT_ROOT / "sql" / "schema.sql"


def execute_sql_file(filename: Path) -> None:
    sql_script = filename.read_text(encoding="utf-8")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(sql_script)
        conn.commit()
        print(f"\nSchema criado com sucesso a partir de {filename.name}.\n")
    except Exception as exc:
        conn.rollback()
        print(f"Erro ao executar o script: {exc}")
        raise
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    execute_sql_file(SCHEMA_FILE)
