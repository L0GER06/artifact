import utils
import back


def run():
    esc = utils.create_dashboard("SISTEMA ARTEFATOS", "gerar artefatos;montar build")
    match esc:
        case 0:
            return
        case 1:
            gerar_artefatos_menu()


def gerar_artefatos_menu():
    while True:
        print()
        try:
            quantidade_artefatos = input("Quantos artefatos quer simular? ")
            quantidade_artefatos = int(quantidade_artefatos)
        except ValueError:
            input("digite apenas numeros...")
            continue
        back.gerar_artefatos(quantidade_artefatos)
