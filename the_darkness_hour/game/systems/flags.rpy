## flags.rpy
## Todo o estado da historia: protagonista, nomes, afinidade e flags.
## Tudo com `default`, para que salvar/carregar e voltar funcionem.

## ------------------------------------------------------------ grupo ------
## Ids fixos dos cinco arquetipos:
##   esp = Esportista   cul = Cultista   cie = Cientista
##   cam = Campista     zom = Zombador

init -15 python:
    GRUPO = ("esp", "cul", "cie", "cam", "zom")

    ARQUETIPOS = {
        "esp": {"titulo": "O Esportista", "forte": "atletismo", "nome": "Dean",
                "gancho": "Capitão dos Hornets. Resolve as coisas correndo na frente."},
        "cul": {"titulo": "O Cultista", "forte": "religiao", "nome": "Vince",
                "gancho": "Lê o que não devia, sonha o que não queria. Tem visões."},
        "cie": {"titulo": "A Cientista", "forte": "tecnologia", "nome": "Nora",
                "gancho": "Desmonta rádios, monta teorias. Quer provas, não boatos."},
        "cam": {"titulo": "A Campista", "forte": "sobrevivencia", "nome": "Robin",
                "gancho": "Conhece cada trilha do Budd Lake. Sabe onde os ursos não andam."},
        "zom": {"titulo": "O Zombador", "forte": "humanas", "nome": "Eddie",
                "gancho": "Língua afiada, lábia melhor ainda. Ri para não tremer."},
    }

    NOMES_ELENCO = {
        "mike": "Mike", "hamp": "Hamp", "tyler": "Tyler", "macbel": "Mac Bel",
        "luiz": "Padre Luiz", "diretora": "Diretora Hart", "agatha": "Agatha",
        "henry": "Henry",
    }

    def eh(pid):
        """True se o jogador controla este arquetipo."""
        return store.protagonista == pid

    def nome_de(pid):
        return getattr(store, "nome_" + pid, NOMES_ELENCO.get(pid, pid))

    def companheiros():
        """Os quatro membros do grupo que nao sao o jogador."""
        return [p for p in GRUPO if p != store.protagonista]

    def atualizar_sujeitos():
        """Preenche S_xxx / s_xxx: 'Voce' para o protagonista, o nome para os
        demais. Em portugues o verbo fica igual nos dois casos."""
        for p in GRUPO:
            if p == store.protagonista:
                setattr(store, "S_" + p, "Você")
                setattr(store, "s_" + p, "você")
            else:
                setattr(store, "S_" + p, nome_de(p))
                setattr(store, "s_" + p, nome_de(p))

    ## ----------------------------------------------------- afinidade -----
    def afin(pid, delta):
        """Altera a afinidade (0-10) com um membro do grupo e avisa na tela."""
        if pid == store.protagonista or pid not in store.afinidade:
            return
        antes = store.afinidade[pid]
        store.afinidade[pid] = max(0, min(10, antes + delta))
        if store.afinidade[pid] != antes:
            sinal = "+" if delta > 0 else "-"
            renpy.notify("Afinidade com %s %s%d" % (nome_de(pid), sinal, abs(delta)))

    def melhor_amigo():
        """Membro do grupo com maior afinidade (desempate pela ordem do grupo)."""
        lista = companheiros()
        return max(lista, key=lambda p: (store.afinidade.get(p, 0), -GRUPO.index(p)))

    def sonhador_restante():
        """Quem do grupo ainda nao sonhou (para o sonho do Dia 3)."""
        for p in ("zom", "esp", "cie", "cam", "cul"):
            if p not in store.ja_sonharam:
                return p
        return store.protagonista

    def total_pistas():
        """Conta as pistas principais reunidas (usado para decidir o final)."""
        return sum(1 for v in (
            store.espiou_diretor, store.viu_filme_umbra, store.ouviu_disco,
            store.diagrama_montado, store.abriu_a_carta or store.tem_pagina,
            store.visitou_delegacia, store.invadiu_porao) if v)


## Protagonista e nomes (o do jogador pode ser trocado na criacao).
default protagonista = "esp"
default nome_esp = "Dean"
default nome_cul = "Vince"
default nome_cie = "Nora"
default nome_cam = "Robin"
default nome_zom = "Eddie"

## Sujeitos para a narracao ("Você" ou o nome). Ver atualizar_sujeitos().
default S_esp = "Dean"
default S_cul = "Vince"
default S_cie = "Nora"
default S_cam = "Robin"
default S_zom = "Eddie"
default s_esp = "Dean"
default s_cul = "Vince"
default s_cie = "Nora"
default s_cam = "Robin"
default s_zom = "Eddie"

## Afinidade de 0 a 10 com cada membro do grupo.
default afinidade = {"esp": 4, "cul": 4, "cie": 4, "cam": 4, "zom": 4}

## ------------------------------------------------------ andamento --------
default capitulo = "prologo"
default dia_titulo = "Prólogo"
default relogio = "03:15"
default local_atual = "Delegacia de Harrison"
default hud_visivel = False

## ----------------------------------------------------------- flags -------
## Dia 1
default foi_a_diretoria = False
default abriu_a_carta = False          # o JOGADOR abriu a carta da diretoria
default quem_abriu_carta = None        # id de quem abriu (jogador ou colega)
default escapou_do_hamp = False
default abordagem_fuga = ""

## Dia 2
default espiou_diretor = False
default treinou = ""
default tem_pagina = False             # pagina rasgada: drop dos Sussurradores
default fugiu_dos_sussurradores = False
default culto_sabe_do_cultista = False
default visitas_dia2 = []

## Dia 3
default rota_dia3 = ""                 # "escola" ou "lago"
default tem_marca = False              # o JOGADOR tem a Marca
default quem_tem_marca = None          # id de quem carrega a Marca
default viu_filme_umbra = False
default ouviu_disco = False
default diagrama_montado = False
default visitou_delegacia = False
default visitou_capela = False
default invadiu_porao = False
default visitas_dia3 = []

## Sonhos: quem ja sonhou (para saber quem sonha no Dia 3).
default ja_sonharam = []

## Dia 4 e finais
default sombras_libertadas = 0
default sombras_destruidas = 0
default feitico_completo = False
default aceitou_escuridao = False
default sacrificado = None             # id de quem entrou no lago
default final_obtido = ""

## Selecao de capitulo (libera depois de zerar).
default veio_da_selecao = False

## Ligado apenas pela ferramenta de teste automatico (dev_autoteste.rpy).
init -100 python:
    import os as _os_auto
    autoteste = bool(_os_auto.environ.get("TDH_AUTOTESTE"))
default prologo_doze = False
