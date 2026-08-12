import utils
import back
import os
import subprocess


def limpar_terminal():
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True)


def run():
    while True:
        esc = utils.create_dashboard(
            "SISTEMA ARTEFATOS", "Gerar artefatos;Montar build"
        )
        match esc:
            case 0:
                break
            case 1:
                gerar_artefatos_menu()
            case 2:
                montar_build_menu()


def gerar_artefatos_menu():
    while True:
        limpar_terminal()
        try:
            quantidade_artefatos = input("Quantos artefatos quer simular? ")
            quantidade_artefatos = int(quantidade_artefatos)
        except ValueError:
            input("digite apenas numeros...")
            continue
        back.gerar_artefatos(quantidade_artefatos)
        input("ARTEFATOS CRIADOS COM SUCESSO!")
        break


def montar_build_menu():
    while True:
        print()
        esc = utils.create_dashboard(
            "MONTAR BUILD", "Build automatica (EM BETA);Build manual (RECOMENDADO)"
        )
        match esc:
            case 1:
                pass
            case 2:
                montar_build_manual_menu()
            case 0:
                break


def montar_build_manual_menu():
    while True:
        limpar_terminal()
        back.montar_build_manual
