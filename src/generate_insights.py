from __future__ import annotations

import csv
from pathlib import Path

from langchain_community.llms.ollama import Ollama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from src.db import DB_SCHEMA, PROJECT_ROOT, get_connection

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_FILE = PROCESSED_DATA_DIR / "insights.csv"

LLM_MODEL = "llama3"

PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Você é um analista de dados especializado. Analise os dados sobre os "
            "padrões de compras dos clientes e forneça feedback em português do Brasil.",
        ),
        ("user", "question: {question}"),
    ]
)


def fetch_customer_summary() -> list[tuple]:
    query = f"""
        SELECT
            c.nome,
            COUNT(p.id_compra) AS total_compras,
            SUM(pr.preco) AS total_gasto
        FROM {DB_SCHEMA}.clientes c
        JOIN {DB_SCHEMA}.compras p ON c.id_cliente = p.id_cliente
        JOIN {DB_SCHEMA}.produtos pr ON p.id_produto = pr.id_produto
        GROUP BY c.nome;
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()
    finally:
        conn.close()


def generate_insights() -> list[str]:
    rows = fetch_customer_summary()

    llm = Ollama(model=LLM_MODEL)
    chain = PROMPT | llm | StrOutputParser()

    insights: list[str] = []
    for name, total_purchases, total_spent in rows:
        question = (
            f"Cliente {name} fez {total_purchases} compras totalizando "
            f"${total_spent:.2f}."
        )
        insights.append(chain.invoke({"question": question}))

    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open(mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Insight"])
        for insight in insights:
            writer.writerow([insight])

    return insights


if __name__ == "__main__":
    for insight in generate_insights():
        print(insight)
