## inventory.rpy
## Itens, dobroes romanos (a moeda do jogo) e a loja.

init -12 python:

    ## tipo: "arma" (equipavel), "uso" (consumivel), "passivo", "chave"
    ## armas: atributo usado no ataque, dados extras, dano extra, e se e
    ##        "bento" (ignora a forma eterea das sombras)
    ITENS = {
        "estilingue": {
            "nome": "Estilingue", "icone": "estilingue", "tipo": "arma",
            "atributo": "atletismo", "dados": 1, "dano": 0, "bento": False,
            "desc": "O amuleto da sorte do Tyler. Bolinhas de aço e boa mira resolvem muita coisa."},
        "taco": {
            "nome": "Taco de beisebol", "icone": "taco", "tipo": "arma",
            "atributo": "atletismo", "dados": 0, "dano": 1, "bento": False,
            "desc": "Emprestado do ginásio \"para práticas independentes\". Bate forte: +1 de dano."},
        "canivete": {
            "nome": "Canivete da Agatha", "icone": "chef_knife", "tipo": "arma",
            "atributo": "sobrevivencia", "dados": 1, "dano": 0, "bento": False,
            "desc": "Lâmina curta, cabo gasto. Também dá +1 dado em testes de Sobrevivência."},
        "arco": {
            "nome": "Arco composto", "icone": "arco", "tipo": "arma",
            "atributo": "sobrevivencia", "dados": 2, "dano": 0, "bento": False,
            "desc": "\"Seja sábio e, acima de tudo, atire para matar.\" Só quem cresceu na mata sabe armar."},
        "aco_romano": {
            "nome": "Aço romano antigo", "icone": "aco", "tipo": "arma",
            "atributo": "atletismo", "dados": 1, "dano": 1, "bento": True,
            "desc": "Um gládio quebrado, frio demais ao toque. Fere sombras de verdade: ignora a forma etérea."},

        "amuleto": {
            "nome": "Amuleto de Mac Bel", "icone": "necklace", "tipo": "passivo",
            "desc": "Um círculo cortado por uma linha sinuosa. +1 dado em Religião e protege a sanidade."},
        "kit_ferramentas": {
            "nome": "Kit de ferramentas", "icone": "lockpick_set", "tipo": "passivo",
            "desc": "Chaves, alicate e um jogo de gazuas \"para emergências\". +1 dado em Tecnologia."},
        "pedra_azul": {
            "nome": "Pedra azul", "icone": "sea_glass", "tipo": "uso", "combate": True,
            "desc": "Vidro de lago, dizem. Em combate: o grupo ignora a forma etérea até o fim da luta e você recupera 2 de sanidade. Guardada, dá uma tentativa extra no feitiço."},
        "mini_amp": {
            "nome": "Mini amp", "icone": "portable_radio", "tipo": "passivo", "combate": True,
            "desc": "Um amplificador de bolso que chia sozinho perto do lago. Uma vez por luta: o ruído atordoa as sombras por uma rodada."},
        "colete": {
            "nome": "Colete de bombinhas", "icone": "bombinhas", "tipo": "passivo", "combate": True,
            "desc": "O colete de pesca do Cultista, recheado de rojões do 4 de Julho. Uma vez por luta: 3 de dano em todos os inimigos."},

        "milkshake": {
            "nome": "Milkshake da Marina", "icone": "milk_carton", "tipo": "uso", "combate": True,
            "cura": 2, "desc": "Baunilha, cereja em cima. Recupera 2 de dano normal."},
        "sanduiche": {
            "nome": "Sanduíche", "icone": "sandwich", "tipo": "uso", "combate": True,
            "cura": 2, "desc": "Peru, queijo e coragem. Recupera 2 de dano normal."},
        "chocolate": {
            "nome": "Barra de chocolate", "icone": "chocolate_bar", "tipo": "uso", "combate": True,
            "cura": 1, "calma": 2, "desc": "Recupera 1 de dano normal e 2 de sanidade."},
        "bandagem": {
            "nome": "Bandagens", "icone": "bandage", "tipo": "uso", "combate": True,
            "cura": 3, "desc": "Gaze, esparadrapo e fé. Recupera 3 de dano normal."},
        "kit_socorros": {
            "nome": "Kit de primeiros socorros", "icone": "first_aid_kit", "tipo": "uso", "combate": True,
            "cura": 4, "grupo": True, "desc": "Trata o grupo todo: 4 de dano normal em você e 2 em cada colega."},

        "cinzas": {
            "nome": "Cinzas frias", "icone": "burned_note", "tipo": "chave",
            "desc": "O que sobrou da carta. As cinzas não esquentam nunca."},
        "pagina": {
            "nome": "Página rasgada", "icone": "crumpled_paper", "tipo": "chave",
            "desc": "Caiu de dentro de uma sombra. \"...e só depois de abandonada a luz é que o fogo responde.\""},
        "fita": {
            "nome": "Fita da interferência", "icone": "cassette_tape", "tipo": "chave",
            "desc": "Gravada na loja de discos. A voz da diretora, no meio do chiado: \"urere, urere, dea...\""},
        "ingresso": {
            "nome": "Canhoto do cinema", "icone": "event_ticket", "tipo": "chave",
            "desc": "Matinê especial: \"A Deusa do Lago Tenebroso, UMBRA\"."},
        "diagrama": {
            "nome": "Diagrama da Henry", "icone": "clipboard", "tipo": "chave",
            "desc": "Um ressonador improvisado: sustenta um verso no ar. Dá uma tentativa extra no feitiço."},
        "diario_fundador": {
            "nome": "Diário do fundador", "icone": "diary", "tipo": "chave",
            "desc": "Couro rachado, páginas arrancadas. Guarda o começo do rito de contenção."},
        "mapa_antigo": {
            "nome": "Mapa antigo de Harrison", "icone": "folded_map", "tipo": "chave",
            "desc": "Gravura do século passado. A capela romana ainda não existia: no lugar, só uma cruz e a palavra PORTA."},
        "distintivo": {
            "nome": "Distintivo do Hamp", "icone": "metal_badge", "tipo": "chave",
            "desc": "Ele nunca devolveu. \"Um dia eu volto a merecer isso aqui, pirralho.\""},
    }

    def icone_item(item, grande=False):
        """Displayable do icone (96x96) ou da arte de inspecao (288x288)."""
        nome = ITENS[item]["icone"]
        sufixo = "" if grande else "_icone"
        arquivo = primeiro_arquivo(
            "images/itens/%s%s.png" % (nome, sufixo),
            "images/el/itens/%s%s.png" % (nome, sufixo),
            "images/fx/itens/%s.png" % nome)
        tamanho = 288 if grande else 96
        if arquivo is None:
            return placeholder(ITENS[item]["nome"][:2].upper(), "#22314f", (tamanho, tamanho), tamanho // 3)
        return Transform(arquivo, xysize=(tamanho, tamanho), nearest=True)

    def tem(item):
        return store.inventario.get(item, 0) > 0

    def ganhar(item, quantidade=1, avisar=True):
        """Adiciona ao inventario; a primeira arma ja vem equipada."""
        store.inventario[item] = store.inventario.get(item, 0) + quantidade
        if ITENS[item]["tipo"] == "arma" and pode_equipar(item):
            atual = store.arma_equipada
            if atual is None or valor_arma(item) > valor_arma(atual):
                store.arma_equipada = item
        if avisar:
            som("notificacao")
            renpy.notify("Item obtido: " + ITENS[item]["nome"])

    def gastar(item, quantidade=1):
        if store.inventario.get(item, 0) >= quantidade:
            store.inventario[item] -= quantidade
            if store.inventario[item] <= 0:
                del store.inventario[item]
                if store.arma_equipada == item:
                    store.arma_equipada = None
            return True
        return False

    def pode_equipar(item):
        ## O arco composto so funciona na mao de quem cresceu na mata.
        if item == "arco":
            return store.protagonista == "cam"
        return True

    def valor_arma(item):
        dados = ITENS[item]
        return store.atributos[dados["atributo"]] + dados["dados"] + dados["dano"] * 2 \
            + (1 if dados["bento"] else 0)

    def ganhar_dobroes(quantidade, avisar=True):
        store.dobroes += quantidade
        if avisar:
            som("moedas")
            renpy.notify("Dobrões romanos +%d" % quantidade)

    def usar_item(item):
        """Usa um consumivel de cura (fora ou dentro de combate).
        Devolve o texto do que aconteceu."""
        dados = ITENS[item]
        if not gastar(item):
            return ""
        eu = store.protagonista
        partes = []
        if dados.get("cura"):
            real = curar(eu, dados["cura"])
            partes.append("recupera %d de vida" % real)
            if dados.get("grupo"):
                for p in companheiros():
                    curar(p, 2)
                partes.append("o grupo respira melhor")
        if dados.get("calma"):
            ganhar_sanidade(dados["calma"], avisar=False)
            partes.append("a cabeça esfria")
        return "%s: você %s." % (dados["nome"], " e ".join(partes) if partes else "usa")

    def itens_de_combate():
        return [i for i in store.inventario if ITENS[i].get("combate")]


default inventario = {}
default dobroes = 0
default arma_equipada = None
default item_selecionado = None


## Loja: `call loja("Loja de penhores", [("pedra_azul", 1), ...])`
label loja(titulo, estoque):
    call screen loja_tela(titulo, estoque)
    return


screen loja_tela(titulo, estoque):
    modal True
    zorder 50
    add Solid("#05070dcc")

    frame:
        style "painel"
        xalign 0.5
        yalign 0.45
        xsize 1240
        padding (60, 46, 60, 50)

        vbox:
            spacing 20
            hbox:
                xfill True
                text titulo style "painel_titulo"
                hbox:
                    xalign 1.0
                    spacing 12
                    add icone_item_moeda() yalign 0.5
                    text "[dobroes] dobrão(ões)" style "painel_texto" yalign 0.5

            for item, preco in estoque:
                $ dados = ITENS[item]
                $ esgotado = tem(item) and dados["tipo"] != "uso"
                frame:
                    style "cartao"
                    xfill True
                    hbox:
                        spacing 24
                        add icone_item(item) yalign 0.5
                        vbox:
                            xsize 760
                            spacing 6
                            text dados["nome"] style "painel_texto" color "#fac371"
                            text dados["desc"] style "painel_sub"
                        vbox:
                            yalign 0.5
                            spacing 8
                            text ("%d dobrão" % preco) style "painel_sub" xalign 0.5
                            textbutton ("Comprado" if esgotado else "Comprar"):
                                style "bt_pequeno"
                                sensitive (not esgotado and dobroes >= preco)
                                action [Function(comprar, item, preco), renpy.restart_interaction]

            textbutton "Sair da loja":
                style "bt"
                xalign 0.5
                action Return()

    if autoteste:
        timer 0.05 repeat True action Function(autoteste_loja, estoque)

init -11 python:

    def comprar(item, preco):
        if store.dobroes >= preco:
            store.dobroes -= preco
            ganhar(item, avisar=False)
            som("moedas")
            renpy.notify("Comprado: " + ITENS[item]["nome"])

    def icone_item_moeda():
        arquivo = primeiro_arquivo("images/el/itens/coins_icone.png")
        if arquivo is None:
            return Null(width=48, height=48)
        return Transform(arquivo, xysize=(60, 60), nearest=True)

    def autoteste_loja(estoque):
        ## No teste automatico: compra o que der, ao acaso, e sai.
        opcoes = [(i, p) for i, p in estoque
                  if store.dobroes >= p and not (tem(i) and ITENS[i]["tipo"] != "uso")]
        if opcoes and renpy.random.random() < 0.7:
            comprar(*renpy.random.choice(opcoes))
            renpy.restart_interaction()
            return None
        return True                      # valor nao nulo encerra a tela
