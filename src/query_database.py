from __future__ import annotations

from pathlib import Path

from src.db import PROJECT_ROOT, get_connection

QUERY_FILE = PROJECT_ROOT / "sql" / "analytics_query.sql"


def run_query_file(filename: Path) -> None:
    sql_script = filename.read_text(encoding="utf-8")

    conn = get_connection()
    cur = conn.cursor()
    try:
        for command in (c.strip() for c in sql_script.split(";")):
            if not command:
                continue
            cur.execute(command)
            if cur.description:
                for row in cur.fetchall():
                    print(row)
        conn.commit()
        print(f"\nConsulta executada com sucesso ({filename.name}).\n")
    except Exception as exc:
        conn.rollback()
        print(f"Erro ao executar a consulta: {exc}")
        raise
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    run_query_file(QUERY_FILE)
