import logging

logging.disable(logging.INFO)

import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def ler_resultado(resultado):
    if resultado.isError:
        raise RuntimeError(resultado.content[0].text)

    dados = getattr(resultado, "structuredContent", None)

    if dados and "result" in dados:
        return json.loads(dados["result"])

    return json.loads(resultado.content[0].text)


async def main():
    servidor = Path(__file__).with_name("servidor_mcp.py")

    parametros = StdioServerParameters(
        command=sys.executable,
        args=[str(servidor)]
    )

    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()

            ferramentas = await sessao.list_tools()

            criacao = await sessao.call_tool(
                "criar_tarefa",
                arguments={"titulo": "tarefa via mcp"}
            )

            listagem = await sessao.call_tool(
                "listar_tarefas",
                arguments={}
            )

            resultado = {
                "tools": [tool.name for tool in ferramentas.tools],
                "criar_resultado": ler_resultado(criacao),
                "listar_resultado": ler_resultado(listagem)
            }

            print(json.dumps(resultado))


if __name__ == "__main__":
    asyncio.run(main())