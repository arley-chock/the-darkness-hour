## screens_custom.rpy
## Telas proprias do jogo: HUD, ficha do personagem, inventario, diario,
## escolha de protagonista, cartao de capitulo, titulo do menu, galeria e
## seletor de capitulos.

init -4 python:

    def retrato(pid, escala=1.0):
        """Rosto do personagem dentro da moldura de retrato do pacote."""
        largura, altura = int(144 * escala), int(168 * escala)
        partes = []
        moldura = ui_arquivo("el_rel_portrait_idle", "rel")
        if moldura:
            partes.append(Transform(moldura, xysize=(largura, altura), nearest=True))
        else:
            partes.append(Solid("#22314f"))
        arquivo = "images/el/chars/%s/neutral_day.png" % ELENCO[pid][0]
        if renpy.loadable(arquivo):
            partes.append(Transform(arquivo, crop=(50, 6, 92, 110), nearest=True,
                                    xysize=(int(120 * escala), int(144 * escala)),
                                    xpos=int(12 * escala), ypos=int(12 * escala)))
        else:
            partes.append(Text(nome_de(pid)[:1], size=int(60 * escala), color="#fdf5cc",
                               xalign=0.5, yalign=0.5))
        return Fixed(*partes, xysize=(largura, altura))

    def pontinhos(valor, maximo=5):
        return "{color=#fac371}%s{/color}{color=#3a4a72}%s{/color}" % ("●" * valor, "●" * (maximo - valor))

    def fechar_diario():
        store.diario_novos = []
        renpy.hide_screen("diario_tela")
        renpy.restart_interaction()


## ------------------------------------------------------------------ HUD ---
screen hud():
    zorder 10

    if hud_visivel and not renpy.get_screen("mapa"):
        frame:
            style "cartao"
            xpos 24
            ypos 18
            padding (26, 12, 30, 16)
            hbox:
                spacing 22
                text "[dia_titulo]" style "painel_texto" color "#fac371" size 28
                text "[relogio]" style "painel_texto" size 28
                text "[local_atual]" style "painel_sub" size 26 yalign 0.5

        hbox:
            xalign 1.0
            xoffset -24
            ypos 14
            spacing 6
            textbutton "Ficha":
                style "bt_pequeno"
                action Show("ficha")
            textbutton ("Diário •" if diario_novos else "Diário"):
                style "bt_pequeno"
                action Show("diario_tela")
            textbutton "Itens":
                style "bt_pequeno"
                action Show("inventario_tela")

init python:
    config.overlay_screens.append("hud")


## ---------------------------------------------------------------- ficha ---
screen ficha():
    modal True
    zorder 95
    add Solid("#05070dd9")

    frame:
        style "painel"
        xalign 0.5
        yalign 0.45
        xsize 1620
        padding (56, 44, 56, 48)

        vbox:
            spacing 26

            hbox:
                spacing 54

                ## Quem e voce.
                vbox:
                    xsize 400
                    spacing 12
                    add retrato(protagonista, 2.0) xalign 0.5
                    text nome_de(protagonista) style "painel_titulo" xalign 0.5
                    text ARQUETIPOS[protagonista]["titulo"] style "painel_texto" xalign 0.5
                    text ARQUETIPOS[protagonista]["gancho"] style "painel_sub" text_align 0.5 xalign 0.5

                ## Atributos, vida, sanidade, marca.
                vbox:
                    xsize 520
                    spacing 12
                    text "Atributos" style "painel_titulo" size 36
                    for aid, anome, adesc in ATRIBUTOS:
                        hbox:
                            xfill True
                            text anome style "painel_texto"
                            text pontinhos(atributos[aid]) style "painel_texto" xalign 1.0
                    null height 6
                    hbox:
                        spacing 14
                        text "Vida" style "painel_texto" min_width 140
                        use barra_vida(protagonista, 250)
                        text ("%d/%d" % (vida(), VIDA_MAX)) style "painel_sub"
                    hbox:
                        spacing 14
                        text "Sanidade" style "painel_texto" min_width 140
                        fixed:
                            xysize (250, 20)
                            add Solid("#0b1020")
                            add Solid("#6a7fd6", xysize=(int(250 * sanidade / float(SANIDADE_MAX)), 20))
                        text ("%d/%d" % (sanidade, SANIDADE_MAX)) style "painel_sub"
                    text ("Dano letal: %d (não se recupera)" % saude[protagonista][1]) style "painel_sub"
                    if tem_marca:
                        text "A MARCA: arde perto do paranormal. +1 dado em Religião; seus golpes ferem sombras." style "painel_sub" color "#e0584a"
                    elif quem_tem_marca:
                        text ("A Marca está na mão de %s." % nome_de(quem_tem_marca)) style "painel_sub" color "#e0584a"
                    text ("Arma: %s" % (ITENS[arma_equipada]["nome"] if arma_equipada else "os punhos")) style "painel_sub"
                    text ("Dobrões romanos: %d" % dobroes) style "painel_sub"

                ## O grupo.
                vbox:
                    xsize 480
                    spacing 12
                    text "Afinidade" style "painel_titulo" size 36
                    for pid in companheiros():
                        hbox:
                            spacing 16
                            add retrato(pid, 0.62) yalign 0.5
                            vbox:
                                spacing 6
                                text ("%s — %s" % (nome_de(pid), ARQUETIPOS[pid]["titulo"])) style "painel_sub" color "#fdf5cc"
                                hbox:
                                    spacing 12
                                    fixed:
                                        xysize (260, 16)
                                        add Solid("#0b1020")
                                        add Solid("#e07a8a", xysize=(int(260 * afinidade[pid] / 10.0), 16))
                                    text ("%d/10" % afinidade[pid]) style "painel_sub" size 22

            textbutton "Fechar":
                style "bt_pequeno"
                xalign 0.5
                action Hide("ficha")

    key "game_menu" action Hide("ficha")


## ----------------------------------------------------------- inventario ---
screen inventario_tela():
    modal True
    zorder 95
    default escolhido = None
    $ lista = sorted(inventario.keys(), key=lambda i: (ITENS[i]["tipo"], ITENS[i]["nome"]))
    if escolhido not in inventario:
        $ escolhido = lista[0] if lista else None

    add Solid("#05070dd9")

    frame:
        style "painel"
        xalign 0.5
        yalign 0.45
        xsize 1560
        padding (56, 44, 56, 48)

        vbox:
            spacing 22
            hbox:
                xfill True
                text "Mochila" style "painel_titulo"
                text ("Dobrões romanos: %d" % dobroes) style "painel_texto" xalign 1.0 yalign 0.5

            hbox:
                spacing 40

                vpgrid:
                    cols 5
                    xsize 720
                    ysize 560
                    spacing 12
                    mousewheel True
                    for item in lista:
                        button:
                            style "cartao"
                            xysize (132, 148)
                            selected (item == escolhido)
                            selected_background ui_quadro("el_ui_tooltip", reserva="#33456f")
                            action SetScreenVariable("escolhido", item)
                            add icone_item(item) xalign 0.5 yalign 0.2
                            text ("×%d" % inventario[item]) style "painel_sub" size 20 xalign 0.5 yalign 1.0
                            if item == arma_equipada:
                                text "E" style "painel_sub" size 22 color "#fac371" xalign 1.0 yalign 0.0

                vbox:
                    xsize 660
                    spacing 14
                    if escolhido:
                        $ dados_item = ITENS[escolhido]
                        add icone_item(escolhido, True) xalign 0.5
                        text dados_item["nome"] style "painel_titulo" size 38 xalign 0.5
                        text dados_item["desc"] style "painel_sub"
                        if dados_item["tipo"] == "arma":
                            text ("Ataque: %s %+d dado(s)%s" % (
                                NOME_ATRIBUTO[dados_item["atributo"]], dados_item["dados"],
                                (", %+d de dano" % dados_item["dano"]) if dados_item["dano"] else "")) style "painel_sub" color "#fdf5cc"
                            textbutton ("Equipada" if arma_equipada == escolhido else "Equipar"):
                                style "bt_pequeno"
                                xalign 0.5
                                sensitive (arma_equipada != escolhido and pode_equipar(escolhido))
                                action SetVariable("arma_equipada", escolhido)
                            if not pode_equipar(escolhido):
                                text "Só a Campista sabe armar isto." style "painel_sub" size 22 xalign 0.5
                        elif dados_item.get("cura") and not renpy.get_screen("combate_acoes"):
                            textbutton "Usar":
                                style "bt_pequeno"
                                xalign 0.5
                                action Function(usar_e_avisar, escolhido)
                    else:
                        text "A mochila está vazia." style "painel_sub"

            textbutton "Fechar":
                style "bt_pequeno"
                xalign 0.5
                action Hide("inventario_tela")

    key "game_menu" action Hide("inventario_tela")

init -4 python:
    def usar_e_avisar(item):
        texto = usar_item(item)
        if texto:
            renpy.notify(texto)
        renpy.restart_interaction()


## --------------------------------------------------------------- diario ---
screen diario_tela():
    modal True
    zorder 95
    default aba = "pistas"
    default aberto = None
    $ lista = entradas(aba)
    if aberto not in lista:
        $ aberto = lista[-1] if lista else None

    add Solid("#05070dd9")

    fixed:
        xysize (1560, 864)
        xalign 0.5
        yalign 0.4

        if ui_arquivo("el_pj_journal_open", "pj"):
            add ui_arquivo("el_pj_journal_open", "pj")
        else:
            add Solid("#1c2947")

        ## Pagina esquerda: abas e lista de entradas.
        vbox:
            xpos 70
            ypos 50
            xsize 660
            spacing 14
            hbox:
                spacing 6
                for cid, cnome in CATEGORIAS:
                    textbutton cnome:
                        style "bt_aba"
                        selected (aba == cid)
                        action [SetScreenVariable("aba", cid), SetScreenVariable("aberto", None)]
            viewport:
                xsize 660
                ysize 650
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 4
                    xsize 620
                    for eid in reversed(lista):
                        textbutton (("• " if eid in diario_novos else "") + DIARIO[eid][1]):
                            style "bt_entrada"
                            selected (eid == aberto)
                            action SetScreenVariable("aberto", eid)
                    if not lista:
                        text "Nada anotado ainda." style "painel_sub"

        ## Pagina direita: a entrada aberta.
        viewport:
            xpos 830
            ypos 60
            xsize 640
            ysize 740
            mousewheel True
            draggable True
            vbox:
                spacing 18
                xsize 620
                if aberto:
                    text DIARIO[aberto][1] style "painel_titulo" size 36
                    text DIARIO[aberto][2] style "maquina"
                else:
                    text "Escolha uma anotação." style "painel_sub"

    textbutton "Fechar o diário":
        style "bt_pequeno"
        xalign 0.5
        yalign 0.95
        action Function(fechar_diario)

    key "game_menu" action Function(fechar_diario)

style bt_entrada is default:
    background None
    hover_background Solid("#2a3a5c")
    selected_background Solid("#33456f")
    padding (14, 10, 14, 10)
    xfill True

style bt_entrada_text is default:
    size 26
    color "#fdf5cc"
    hover_color "#fac371"
    selected_color "#fac371"
    outlines []


## ------------------------------------------------ escolha de protagonista ---
screen escolha_protagonista():
    modal True
    zorder 50
    add Solid("#05070d")
    add "vinheta"

    text "Quem é você nesta história?" style "painel_titulo" size 56 xalign 0.5 ypos 36
    text "Os outros quatro seguem com você, como colegas de detenção e de pesadelo." style "painel_sub" xalign 0.5 ypos 112

    hbox:
        xalign 0.5
        ypos 170
        spacing 14
        for pid in GRUPO:
            button:
                style "cartao_escolha"
                xysize (360, 870)
                action Return(pid)
                vbox:
                    spacing 8
                    xalign 0.5
                    fixed:
                        xysize (300, 430)
                        add primeiro_imagem_sprite(pid):
                            xalign 0.5
                            yalign 0.0
                    text ARQUETIPOS[pid]["titulo"] style "painel_titulo" size 34 xalign 0.5
                    text ("\"%s\"" % ARQUETIPOS[pid]["nome"]) style "painel_texto" size 26 xalign 0.5
                    text ARQUETIPOS[pid]["gancho"] style "painel_sub" size 22 text_align 0.5 xalign 0.5
                    null height 4
                    for aid, anome, adesc in ATRIBUTOS:
                        hbox:
                            xsize 290
                            xalign 0.5
                            text anome style "painel_sub" size 22
                            text pontinhos(BASE_ATRIBUTOS[pid][aid]) style "painel_sub" size 22 xalign 1.0

    if autoteste:
        timer 0.05 action Return(autoteste_protagonista())

init -4 python:
    def primeiro_imagem_sprite(pid):
        arquivo = "images/el/chars/%s/smile_day.png" % ELENCO[pid][0]
        if renpy.loadable(arquivo):
            return Transform(arquivo, crop=(0, 0, 192, 280), zoom=1.5, nearest=True)
        return placeholder(ARQUETIPOS[pid]["titulo"], ELENCO[pid][1], (288, 420), 30)

    def autoteste_protagonista():
        import os
        forcado = os.environ.get("TDH_PROTAGONISTA", "")
        return forcado if forcado in GRUPO else renpy.random.choice(GRUPO)

style cartao_escolha is default:
    background ui_quadro("el_ui_save_slot_idle", BORDA_BOTAO)
    hover_background ui_quadro("el_ui_save_slot_hover", BORDA_BOTAO)
    padding (30, 34, 26, 30)
    hover_sound primeiro_arquivo("audio/el/ui/el_ui_hover.ogg")
    activate_sound primeiro_arquivo("audio/el/ui/el_ui_confirm.ogg")


## ------------------------------------------------------ cartao de capitulo ---
transform cartao_entra:
    alpha 0.0
    linear 0.8 alpha 1.0

screen cartao_capitulo(titulo, subtitulo=""):
    zorder 80
    add Solid("#000000")
    vbox:
        at cartao_entra
        xalign 0.5
        yalign 0.45
        spacing 20
        text titulo style "painel_titulo" size 96 color "#fdf5cc" xalign 0.5 text_align 0.5
        add Solid("#c8372d", xysize=(260, 5)) xalign 0.5
        text subtitulo style "painel_texto" size 38 color "#91aac6" xalign 0.5 text_align 0.5

## call capitulo("Dia 1", "A luz na diretoria")
label capitulo(titulo, subtitulo=""):
    $ limpar_palco()
    $ clima()
    $ ambiente(None)
    $ hud_visivel = False
    scene preto
    show screen cartao_capitulo(titulo, subtitulo)
    with dissolve
    $ som("capitulo")
    pause 2.6
    hide screen cartao_capitulo
    with dissolve
    $ hud_visivel = True
    return


## ----------------------------------------------------- titulo do menu -------
screen menu_titulo():
    vbox:
        xpos 64
        ypos 40
        spacing 2
        text "THE DARKNESS" style "painel_titulo" size 72 color "#fdf5cc"
        text "HOUR" style "painel_titulo" size 118 color "#c8372d"
        text "Harrison, Michigan · 1990" style "painel_sub" size 30
        text "Boa noite, sonhador." style "maquina" size 26 color "#91aac6"


## -------------------------------------------------------------- galeria ---
init python:
    galeria = Gallery()
    galeria.transition = dissolve
    GALERIA_ITENS = [
        ("livro", "cg livro_umbra", "O livro dourado de Umbra"),
        ("mapa", "cg mapa_antigo", "Mapa antigo de Harrison"),
        ("carta", "cg carta", "A carta lacrada"),
        ("caderno", "cg caderno", "O caderno do sonhador"),
        ("guarda_chuva", "cg guarda_chuva", "Depois da chuva"),
        ("desejo", "cg desejo", "O que ficou no lago"),
        ("lembranca", "cg lembranca", "Lembrança"),
        ("partida", "cg partida", "A partida"),
    ]
    for _gid, _gimg, _gnome in GALERIA_ITENS:
        galeria.button(_gid)
        galeria.unlock_image(_gimg)

screen galeria():
    tag menu
    use game_menu(_("Galeria"), scroll="viewport"):
        vbox:
            spacing 20
            text "Imagens liberadas conforme aparecem na história." style "painel_sub"
            grid 3 3:
                spacing 18
                for gid, gimg, gnome in GALERIA_ITENS:
                    vbox:
                        spacing 6
                        add galeria.make_button(gid, Transform(gimg, zoom=0.2), locked=placeholder("?", "#141a28", (384, 216), 60), xysize=(384, 216))
                        text gnome style "painel_sub" size 22
                null


## --------------------------------------------------- seletor de capitulos ---
define CAPITULOS = [
    ("cap_prologo", "Prólogo", "A sombra de Harrison"),
    ("cap_dia0", "Dia 0", "Acorde, sonhador"),
    ("cap_dia1", "Dia 1", "A luz na diretoria"),
    ("cap_dia2", "Dia 2", "Um dia de sol"),
    ("cap_dia3", "Dia 3", "Não foram ursos"),
    ("cap_dia4", "Dia 4", "Wake up, little dreamers"),
]

screen capitulos():
    tag menu
    use game_menu(_("Capítulos"), scroll="viewport"):
        vbox:
            spacing 14
            text "Recomece de qualquer capítulo. Você escolhe o protagonista de novo e a história assume as decisões mais comuns dos dias anteriores." style "painel_sub"
            for rotulo, titulo, sub in CAPITULOS:
                textbutton ("%s — %s" % (titulo, sub)):
                    style "bt"
                    xminimum 900
                    action Start(rotulo)
            null height 10
            if persistent.finais_vistos:
                text ("Finais vistos: %s" % ", ".join(persistent.finais_vistos)) style "painel_sub"

default persistent.zerou = False
default persistent.finais_vistos = []
