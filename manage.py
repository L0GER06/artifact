import json
from pathlib import Path

caminho_artefatos = Path.cwd() / "config" / "arftefatos.json"
caminho_config = Path.cwd() / "config" / "config.json"


tipos = {"artefatos": caminho_artefatos, "config": caminho_config}


def carregar_dados_artefato():
    tipo = tipos["artefatos"]
    while True:
        try:
            with open(tipo, "r") as arquivo:
                return json.load(arquivo)
        except FileNotFoundError:
            return []


def salvar_dados_artefato(dados):
    tipo = tipos["artefatos"]
    with open(tipo, "w") as arquivo:
        return json.dump(dados, arquivo, indent=4)


def carregar_dados_configs():
    tipo = tipos["config"]
    while True:
        try:
            with open(tipo, "r") as arquivo:
                return json.load(arquivo)
        except FileNotFoundError:
            return {}


def salvar_dados_configs(dados):
    tipo = tipos["config"]
    with open(tipo, "w") as arquivo:
        return json.dump(dados, arquivo, indent=4)
