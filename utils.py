import os
import subprocess


def limpar_terminal():
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True)


def create_dashboard(titulo, opcoes):
    while True:
        limpar_terminal()
        # mostrar titulo centralizado
        print()
        print("{ . ", "_" * len(titulo), titulo, "_" * len(titulo), " . }")
        print()
        for i, opt in enumerate(opcoes.split(";"), start=1):
            print(f"[ {i} ] {opt}")
        print("[ 0 ] Sair")
        print()
        x = input("Digite: ")

        # validacoes

        try:
            x = int(x)
        except ValueError:
            input("Numero invalido...")
            continue

        if x > len(opcoes.split(";")) or x < 0:
            input("escolha invalida...")
            continue

        return x


def mostrar_titulo_decorativo(titulo):
    titulo = f"[  {titulo}  ]"
    print(titulo.center(40))


def validar_int(x):
    while True:
        try:
            y = input(x)
            if not y:
                return False
            y = int(y)
            return y
        except ValueError:
            print("Digite apenas numeros...")
            continue


mostrar_titulo_decorativo("teste")
