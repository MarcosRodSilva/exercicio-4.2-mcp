import logging

logging.disable(logging.INFO)

import json
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Lista de tarefas")

API_URL = "http://localhost:8000"


@mcp.tool()
def criar_tarefa(titulo: str) -> str:
    """Cria uma nova tarefa na lista."""
    resposta = httpx.post(
        f"{API_URL}/tarefas",
        json={"titulo": titulo},
        timeout=10
    )
    resposta.raise_for_status()
    return json.dumps(resposta.json())


@mcp.tool()
def listar_tarefas() -> str:
    """Retorna todas as tarefas cadastradas."""
    resposta = httpx.get(
        f"{API_URL}/tarefas",
        timeout=10
    )
    resposta.raise_for_status()
    return json.dumps(resposta.json())


if __name__ == "__main__":
    mcp.run(transport="stdio")