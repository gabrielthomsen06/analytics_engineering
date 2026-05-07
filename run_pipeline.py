from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

STEPS = [
    "src/create_database.py",
    "src/load_data.py",
    "src/query_database.py",
    "src/generate_insights.py",
]


def run_step(script: str) -> None:
    print(f"\n=== Executando {script} ===")
    result = subprocess.run(
        [sys.executable, "-m", script.replace("/", ".").removesuffix(".py")],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )
    if result.stdout:
        print(result.stdout)
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        raise SystemExit(f"Falha em {script} (exit {result.returncode})")


def main() -> None:
    for step in STEPS:
        run_step(step)
    print("\nPipeline executado com sucesso.\n")


if __name__ == "__main__":
    main()
