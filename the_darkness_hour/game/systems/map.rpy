## map.rpy
## Mapa clicavel de Harrison. Cada visita gasta um "bloco de tempo".
##
##   call screen mapa(["escola", "doca", ...], visitados, blocos, ultimo="lanchonete")
##   -> devolve o id do local escolhido

init -10 python:

    ## Posicoes na tela (1920x1080), ancoradas na ponta de baixo do marcador.
    LOCAIS = {
        "escola": {"nome": "Harrison High", "pos": (342, 207),
                   "desc": "O ginásio fica aberto até tarde \"para práticas independentes\"."},
        "delegacia": {"nome": "Delegacia", "pos": (936, 262),
                      "desc": "Trinta policiais na folha, dois no turno da noite."},
        "capela": {"nome": "Capela Romana", "pos": (1413, 210),
                   "desc": "Elm Street, no alto. Recém-instalada, sempre de portas fechadas."},
        "penhores": {"nome": "Loja de penhores", "pos": (1236, 366),
                     "desc": "Ao lado da capela. A velha Agatha troca qualquer coisa por moeda antiga."},
        "cinema": {"nome": "Cinema Lakeview", "pos": (552, 474),
                   "desc": "Matinês de terror e pipoca de ontem."},
        "videolocadora": {"nome": "Videolocadora", "pos": (744, 336),
                          "desc": "Fitas rebobinadas, ou multa de cinquenta centavos."},
        "fliperama": {"nome": "Fliperama", "pos": (690, 660),
                      "desc": "Fichas, barulho e a única máquina de garra honesta do condado."},
        "ferragens": {"nome": "Loja de ferramentas", "pos": (372, 786),
                      "desc": "A Henry conserta tudo o que tem parafuso."},
        "lanchonete": {"nome": "Lanchonete da Marina", "pos": (996, 660),
                       "desc": "Milkshake, torta e a melhor mesa de canto de Harrison."},
        "shopping": {"nome": "Shopping / loja de discos", "pos": (1356, 621),
                     "desc": "O shopping que a Clarice gerenciava. A loja de discos fica no térreo."},
        "doca": {"nome": "Doca do Budd Lake", "pos": (1725, 666),
                 "desc": "Onde a carta foi achada. A água anda escura para a estação."},
    }

    def avancar_relogio(minutos):
        """Soma minutos ao relogio do HUD ("17:00" -> "17:30")."""
        h, m = [int(x) for x in store.relogio.split(":")]
        total = (h * 60 + m + minutos) % (24 * 60)
        store.relogio = "%02d:%02d" % (total // 60, total % 60)

    def imagem_do_mapa():
        hora = int(store.relogio.split(":")[0])
        tempo = "day" if 6 <= hora < 17 else ("sunset" if 17 <= hora < 19 else "night")
        arquivo = primeiro_arquivo("images/bg/mapa_harrison.png", "images/el/mapa/mapa_%s.png" % tempo)
        if arquivo is None:
            ## Sem o pacote: usa o mapa antigo do autor como fundo.
            if renpy.loadable("images/cg/mapa_antigo.jpg"):
                return Fixed(Solid("#0b0d14"),
                             Transform("images/cg/mapa_antigo.jpg", xysize=(1080, 1080), xalign=0.5),
                             xysize=(1920, 1080))
            return placeholder("MAPA DE HARRISON")
        return Transform(arquivo, xysize=(1920, 1080), nearest=True)

    def marcador(estado):
        arquivo = primeiro_arquivo("images/el/mapa/marcador_%s.png" % estado)
        if arquivo is None:
            cor = {"idle": "#fac371", "hover": "#fdf5cc", "selected": "#55617a"}[estado]
            return Solid(cor, xysize=(36, 50))
        return Image(arquivo)

    def autoteste_mapa(livres):
        return renpy.random.choice(livres)


default mapa_foco = None

screen mapa(pontos, visitados, blocos, ultimo=None, titulo="Harrison, Michigan"):
    modal True
    zorder 40

    ## Locais em que ainda da para clicar. Sem blocos, so resta o destino final.
    $ livres = [p for p in pontos if p not in visitados and (blocos > 0 or p == ultimo)]

    add imagem_do_mapa()
    add Solid("#0b0e1466")

    for pid in pontos:
        $ local = LOCAIS[pid]
        $ livre = pid in livres
        $ x, y = local["pos"]

        if livre:
            imagebutton:
                idle marcador("idle")
                hover marcador("hover")
                xpos x
                ypos y
                xanchor 0.5
                yanchor 1.0
                hovered SetVariable("mapa_foco", pid)
                unhovered SetVariable("mapa_foco", None)
                action [SetVariable("mapa_foco", None), Return(pid)]
        else:
            add marcador("selected"):
                xpos x
                ypos y
                xanchor 0.5
                yanchor 1.0
                alpha 0.55

        frame:
            style "cartao"
            xpos x
            ypos (y + 6)
            xanchor 0.5
            padding (14, 4, 14, 6)
            text local["nome"]:
                style "painel_sub"
                size 22
                color ("#fdf5cc" if livre else "#55617a")

    ## Painel do relogio e dos blocos de tempo.
    frame:
        style "painel"
        xpos 30
        ypos 30
        xsize 620
        padding (34, 24, 34, 28)
        vbox:
            spacing 8
            text titulo style "painel_titulo" size 40
            hbox:
                spacing 18
                text "[relogio]" style "painel_texto" color "#fac371"
                text ("Tempo livre: " + ("●" * blocos if blocos > 0 else "acabou")) style "painel_texto"
            if mapa_foco:
                text LOCAIS[mapa_foco]["desc"] style "painel_sub"
            elif blocos <= 0 and ultimo:
                text ("Está ficando tarde. Só dá tempo de ir para: %s." % LOCAIS[ultimo]["nome"]) style "painel_sub"
            else:
                text "Cada visita gasta um bloco de tempo. Não dá para ver tudo." style "painel_sub"

    if autoteste and livres:
        timer 0.05 action Return(autoteste_mapa(livres))
