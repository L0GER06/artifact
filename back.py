from random import randint, choice, sample
import config.config as config
import manage


def gerar_artefatos(quantidade):
    artefatos = manage.carregar_dados("artefatos")

    for _ in range(quantidade):
        print(f"Criando artefato {_ + 1}...")
        slot = choice(config.SLOTS)
        match slot:
            case "FLOR":
                main_stat = "HP_FLAT"
                valor_main_stat = 4780
            case "PENA":
                main_stat = "ATK_FLAT"
                valor_main_stat = 311
            case "RELOGIO":
                main_stat = choice(config.MAIN_STAT_RELOGIO)
                valor_main_stat = config.MAINS_STATS_VALORES[main_stat]
            case "CALICE":
                main_stat = choice(config.MAIN_STAT_CALICE)
                valor_main_stat = config.MAINS_STATS_VALORES[main_stat]
            case "TIARA":
                main_stat = choice(config.MAIN_STAT_TIARA)
                valor_main_stat = config.MAINS_STATS_VALORES[main_stat]

        substats_possiveis = [sub for sub in config.SUBSTATS if sub != main_stat]  # type: ignore
        substats_escolhidos = sample(substats_possiveis, 4)

        rolls = 5
        dados = {}

        sub1 = randint(0, rolls)
        rolls -= sub1
        sub2 = randint(0, rolls)
        rolls -= sub2
        sub3 = randint(0, rolls)
        rolls -= sub3
        sub4 = rolls

        x = [sub1, sub2, sub3, sub4]  # type: ignore
        artefatos = manage.carregar_dados("artefatos")
        if artefatos:
            id = len(artefatos) + 1
        else:
            id = 1

        for i, sub in enumerate(substats_escolhidos):
            dados[sub] = {
                "tipo": sub,
                "valor_base": float(choice(config.SUBSTATS_VALORES[sub])),
                "rolls": x[i] + 1,
            }
        artefatos.append(
            {
                "ID": id,
                "SLOT": slot,
                "MAIN_STAT": {"tipo": main_stat, "valor": float(valor_main_stat)},  # type: ignore
                "SUBSTATS": dados,
            }
        )  # type: ignore

        manage.salvar_dados(artefatos, "artefatos")
        print(f"Artefato {_ + 1} criado...")


def montar_build_manual():
    pass
