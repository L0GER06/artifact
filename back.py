from random import randint, choice, sample
import config.config as config
import manage
import utils

import os
import subprocess


def limpar_terminal():
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True)


def gerar_artefatos(quantidade):
    artefatos = manage.carregar_dados_artefato()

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
        artefatos = manage.carregar_dados_artefato()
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

        manage.salvar_dados_artefato(artefatos)
        print(f"Artefato {_ + 1} criado...")


def montar_build_manual():
    # CARREGA CONFIGURACOES E ARTEFATOS

    artefatos = manage.carregar_dados_artefato()
    configs = manage.carregar_dados_configs()

    # MOSTRA PERSONAGENS SE CONFIGS EXISTIR

    while True:
        limpar_terminal()
        if configs:
            utils.mostrar_titulo_decorativo("PERSONAGENS ENCONSTRADOS")
            for _ in configs:
                print(_)
        else:
            utils.mostrar_titulo_decorativo("NENHUM PERSONAGEM ENCONTRADO")

        # VALIDACAO DE PERSONAGEM EXISTENTE

        personagem_nome = input("Digite o nome: ")

        personagem_escolhido = None
        skip = False

        if configs:
            if personagem_nome in configs:
                personagem_escolhido = configs[personagem_nome]

                # STATUS BASES JA SALVOS

                hp_base_recomendado = personagem_escolhido["hp_base"]
                atk_base_recomendado = personagem_escolhido["atk_base"]
                em_base_recomendado = personagem_escolhido["em_base"]
                def_base_recomendado = personagem_escolhido["def_base"]
                cd_base_recomendado = personagem_escolhido["cd_base"]
                cr_base_recomendado = personagem_escolhido["cr_base"]
                er_base_recomendado = personagem_escolhido["er_base"]

                bonus_atk_recomendado = personagem_escolhido["bonus_atk"]
                bonus_def_recomendado = personagem_escolhido["bonus_def"]
                bonus_hp_recomendado = personagem_escolhido["bonus_hp"]

                hp_meta = personagem_escolhido["hp_meta"]
                atk_meta = personagem_escolhido["atk_meta"]
                em_meta = personagem_escolhido["em_meta"]
                def_meta = personagem_escolhido["def_meta"]
                cd_meta = personagem_escolhido["cd_meta"]
                cr_meta = personagem_escolhido["cr_meta"]
                er_meta = personagem_escolhido["er_meta"]

                esc = input(
                    "Deseja usar a config pre pronta do personagem?(s/n) "
                )  # terminar depois
                if esc == "s":
                    skip = True

            else:
                hp_base_recomendado = 0
                atk_base_recomendado = 0
                em_base_recomendado = 0
                def_base_recomendado = 0
                cd_base_recomendado = 50
                cr_base_recomendado = 5
                er_base_recomendado = 100

                bonus_atk_recomendado = 0
                bonus_def_recomendado = 0
                bonus_hp_recomendado = 0

                meta_hp = 0
                meta_atk = 0
                meta_em = 0
                meta_er = 0
                meta_def = 0
                meta_cr = 5
                meta_cd = 50

        else:
            meta_hp = 0
            meta_atk = 0
            meta_em = 0
            meta_er = 0
            meta_def = 0
            meta_cr = 5
            meta_cd = 50

            hp_base_recomendado = 0
            atk_base_recomendado = 0
            em_base_recomendado = 0
            def_base_recomendado = 0
            cd_base_recomendado = 50
            cr_base_recomendado = 5
            er_base_recomendado = 100

            bonus_atk_recomendado = 0
            bonus_def_recomendado = 0
            bonus_hp_recomendado = 0
        if not skip:
            limpar_terminal()
            utils.mostrar_titulo_decorativo("STATUS INICIAIS")

            hp_base = utils.validar_int(f"Digite o hp base ({hp_base_recomendado}) ")
            if not hp_base:
                hp_base = hp_base_recomendado
            atk_base = utils.validar_int(f"Digite o atk base ({atk_base_recomendado}) ")
            if not atk_base:
                atk_base = atk_base_recomendado
            em_base = utils.validar_int(f"Digite o em base ({em_base_recomendado}) ")
            if not em_base:
                em_base = em_base_recomendado
            def_base = utils.validar_int(f"Digite o def base ({def_base_recomendado}) ")
            if not def_base:
                def_base = def_base_recomendado
            cd_base = utils.validar_int(f"Digite o cd base ({cd_base_recomendado}) ")
            if not cd_base:
                cd_base = cd_base_recomendado

            cr_base = utils.validar_int(f"Digite o cr base ({cr_base_recomendado}) ")
            if not cr_base:
                cr_base = cr_base_recomendado
            er_base = utils.validar_int(f"Digite o er base ({er_base_recomendado}) ")
            if not er_base:
                er_base = er_base_recomendado

            limpar_terminal()
            utils.mostrar_titulo_decorativo("BONUS ARMA")

            bonus_def = utils.validar_int(
                f"Digite o bonus def ({bonus_def_recomendado}) "
            )
            if not bonus_def:
                bonus_def = bonus_def_recomendado
            bonus_hp = utils.validar_int(f"Digite bonus hp ({bonus_hp_recomendado}) ")
            if not bonus_hp:
                bonus_hp = bonus_hp_recomendado
            bonus_atk = utils.validar_int(
                f"Digite bonus atk ({bonus_atk_recomendado}) "
            )
            if not bonus_atk:
                bonus_atk = bonus_atk_recomendado

            limpar_terminal()
            utils.mostrar_titulo_decorativo("METAS")

            if personagem_escolhido:
                hp_meta = utils.validar_int(
                    f"Digite a meta de hp ({personagem_escolhido['hp_meta']}) "
                )
                if not hp_meta:
                    hp_meta = personagem_escolhido["hp_meta"]
                atk_meta = utils.validar_int(
                    f"digite a meta de atk ({personagem_escolhido['atk_meta']}) "
                )
                if not atk_meta:
                    atk_meta = personagem_escolhido["atk_meta"]
                em_meta = utils.validar_int(
                    f"digite a em meta ({personagem_escolhido['em_meta']}) "
                )
                if not em_meta:
                    em_meta = personagem_escolhido["em_meta"]
                def_meta = utils.validar_int(
                    f"digite a def meta ({personagem_escolhido['def_meta']}) "
                )
                if not def_meta:
                    def_meta = personagem_escolhido["def_meta"]
                cd_meta = utils.validar_int(
                    f"digite o cd meta ({personagem_escolhido['cd_meta']})"
                )
                if not cd_meta:
                    cd_meta = personagem_escolhido["cd_meta"]
                cr_meta = utils.validar_int(
                    f"digite a meta de cr ({personagem_escolhido['cr_meta']}) "
                )
                if not cr_meta:
                    cr_meta = personagem_escolhido["cr_meta"]

                er_meta = utils.validar_int(
                    f"digite a meta de er ({personagem_escolhido['er_meta']}) "
                )
                if not er_meta:
                    er_meta = personagem_escolhido["er_meta"]

            else:
                hp_meta = utils.validar_int(f"Digite a meta de hp ({meta_hp}) ")
                if not hp_meta:
                    hp_meta = meta_hp
                atk_meta = utils.validar_int(f"digite a meta de atk ({meta_atk}) ")
                if not atk_meta:
                    atk_meta = meta_atk
                em_meta = utils.validar_int(f"digite a em meta ({meta_em}) ")
                if not em_meta:
                    em_meta = meta_em
                def_meta = utils.validar_int(f"digite a def meta ({meta_def}) ")
                if not def_meta:
                    def_meta = meta_def
                cd_meta = utils.validar_int(f"digite o cd meta ({meta_cd})")
                if not cd_meta:
                    cd_meta = meta_cd
                cr_meta = utils.validar_int(f"digite a meta de cr ({meta_cr}) ")
                if not cr_meta:
                    cr_meta = meta_cr

                er_meta = utils.validar_int(f"digite a meta de er ({meta_er}) ")
                if not er_meta:
                    er_meta = meta_er

            configs[personagem_nome] = {
                "hp_base": hp_base,
                "atk_base": atk_base,
                "em_base": em_base,
                "def_base": def_base,
                "cd_base": cd_base,
                "cr_base": cr_base,
                "er_base": er_base,
                "bonus_atk": bonus_atk,
                "bonus_hp": bonus_hp,
                "bonus_def": bonus_def,
                "atk_meta": atk_meta,
                "hp_meta": hp_meta,
                "em_meta": em_meta,
                "def_meta": def_meta,
                "cr_meta": cr_meta,
                "cd_meta": cd_meta,
                "er_meta": er_meta,
            }

        else:
            configs[personagem_nome] = {
                "hp_base": hp_base_recomendado,
                "atk_base": atk_base_recomendado,
                "em_base": em_base_recomendado,
                "def_base": def_base_recomendado,
                "cd_base": cd_base_recomendado,
                "cr_base": cr_base_recomendado,
                "er_base": er_base_recomendado,
                "bonus_atk": bonus_atk_recomendado,
                "bonus_hp": bonus_hp_recomendado,
                "bonus_def": bonus_def_recomendado,
                "atk_meta": atk_meta,
                "hp_meta": hp_meta,
                "em_meta": em_meta,
                "def_meta": def_meta,
                "cr_meta": cr_meta,
                "cd_meta": cd_meta,
                "er_meta": er_meta,
            }

        manage.salvar_dados_configs(configs)


montar_build_manual()
