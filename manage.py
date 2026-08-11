import json
from pathlib import Path

caminho_artefatos = Path.cwd() / "config" / "arftefatos.json"
caminho_config = Path.cwd() / "config" / "config.json"


tipos = {"artefatos": caminho_artefatos, "config": caminho_config}


def carregar_dados(tipo):
    tipo = tipos[tipo]
    while True:
        try:
            with open(tipo, "r") as arquivo:
                return json.load(arquivo)
        except FileNotFoundError:
            return []


def salvar_dados(dados, tipo):
    tipo = tipos[tipo]
    with open(tipo, "w") as arquivo:
        return json.dump(dados, arquivo, indent=4)
