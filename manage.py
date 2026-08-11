import json


def carregar_artefatos():
    while True:
        try:
            with open("artefatos.json", "r") as arquivo:
                return json.load(arquivo)
        except FileNotFoundError:
            return []


def salvar_artefatos(dados):
    with open("artefatos.json", "w") as arquivo:
        return json.dump(dados, arquivo, indent=4)
