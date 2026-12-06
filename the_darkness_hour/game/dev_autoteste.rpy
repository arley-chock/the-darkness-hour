## dev_autoteste.rpy
## Apoio ao teste automatico (TDH_AUTOTESTE=1). Nao afeta o jogo normal.

init python:
    if autoteste:
        import os, time
        _log_auto = os.path.join(config.basedir, "autoteste_log.txt")

        def _registrar_label(nome, abnormal):
            if nome.startswith("_"):
                return
            with open(_log_auto, "a", encoding="utf-8") as f:
                f.write("%s %s\n" % (time.strftime("%H:%M:%S"), nome))

        config.label_callbacks.append(_registrar_label)

## TDH_FOTOS=<pasta>: salva uma screenshot a cada TDH_FOTOS_CADA interacoes.
init python:
    if autoteste and _os_auto.environ.get("TDH_FOTOS"):
        _fotos_dir = _os_auto.environ["TDH_FOTOS"]
        _fotos_cada = int(_os_auto.environ.get("TDH_FOTOS_CADA", "40"))
        _fotos_n = [0]

        def _tirar_foto():
            _fotos_n[0] += 1
            if _fotos_n[0] % _fotos_cada == 0:
                rotulo = renpy.get_filename_line()[0].split("/")[-1].replace(".rpy", "")
                renpy.screenshot(_os_auto.path.join(_fotos_dir, "f%04d_%s.png" % (_fotos_n[0], rotulo)))

        config.start_interact_callbacks.append(_tirar_foto)

## Fotografa as telas de menu (Preferencias, Salvar, Historico, Sobre).
label dev_fotos_menus:
    $ renpy.config.skipping = None
    $ autoteste = False
    scene preto
    ## Como se tivesse vindo do menu principal (persistent.zerou libera extras).
    $ main_menu = True
    call screen dev_foto("main_menu", "m0_main_menu.png")
    call screen dev_foto("galeria", "m1_galeria.png")
    call screen dev_foto("preferences", "m2_preferencias.png")
    call screen dev_foto("load", "m3_carregar.png")
    call screen dev_foto("capitulos", "m4_capitulos.png")
    call screen dev_foto("about", "m5_sobre.png")
    call screen dev_foto("help", "m6_ajuda.png")
    ## E de dentro do jogo.
    $ main_menu = False
    scene bg escola dia
    call screen dev_foto("save", "m7_salvar_jogo.png")
    call screen dev_foto("history", "m8_historico.png")
    call screen dev_foto("preferences", "m9_preferencias_jogo.png")
    $ autoteste = True
    return

label dev_debug_ficha:
    $ renpy.config.skipping = None
    $ aplicar_arquetipo("cam")
    $ hud_visivel = True
    scene bg lanchonete tarde
    show screen ficha
    $ renpy.pause(1.0, hard=True)
    python:
        with open(_os_auto.path.join(config.basedir, "debug.txt"), "w") as _f:
            _f.write("ficha=%r diario=%r\n" % (renpy.get_screen("ficha"), renpy.get_screen("hud")))
        renpy.screenshot(_os_auto.path.join(_os_auto.environ.get("TDH_FOTOS", "."), "debug_ficha.png"))
    return

## Mostra a tela `nome`, espera, fotografa e fecha (fica acima das modais).
screen dev_foto(nome, arquivo, *args):
    zorder 200
    on "show" action Show(nome, None, *args)
    timer 1.0 action [Function(renpy.screenshot, _os_auto.path.join(_os_auto.environ.get("TDH_FOTOS", "."), arquivo)), Hide(nome), Return(True)]

label dev_fotos_modais:
    $ renpy.config.skipping = None
    $ aplicar_arquetipo("cam")
    $ estado_ate_dia1()
    $ estado_ate_dia2()
    $ estado_ate_dia3()
    $ tem_marca = True
    $ ferir("cam", 2)
    $ ferir("cam", 1, True)
    $ afinidade = {"esp": 7, "cul": 5, "cie": 9, "cam": 4, "zom": 3}
    $ hud_visivel = True
    $ dia_titulo = "Dia 3"
    $ onde("Lanchonete da Marina", "17:40")
    scene bg lanchonete tarde
    call screen dev_foto("ficha", "x1_ficha.png")
    call screen dev_foto("inventario_tela", "x2_itens.png")
    call screen dev_foto("diario_tela", "x3_diario.png")
    call screen dev_foto("escolha_protagonista", "x4_escolha.png")
    return

label dev_fotos_telas:
    $ renpy.config.skipping = None
    $ aplicar_arquetipo("cam")
    $ estado_ate_dia1()
    $ estado_ate_dia2()
    $ estado_ate_dia3()
    $ tem_marca = True
    $ hud_visivel = True
    $ dia_titulo = "Dia 4"
    $ onde("Budd Lake", "09:10")
    $ autoteste = False
    scene bg lanchonete tarde
    $ ultimo_teste = preparar_teste("religiao", 2)
    call screen dev_foto("rolagem", "t5_rolagem.png", ultimo_teste)
    call screen dev_foto("loja_tela", "t6_loja.png", "Loja de penhores da Agatha", [("pedra_azul", 1), ("mini_amp", 1), ("aco_romano", 1), ("bandagem", 1)])
    scene bg quebra_mar noite
    camera at tom_umbra
    show ceu_vermelho:
        alpha 0.35
    show umbra
    call screen dev_foto("feitico", "t7_feitico.png", embaralhar_versos(), 2)
    camera
    scene bg doca noite
    call screen dev_foto("carta", "t10_carta.png", "Si vis adsequi inferno, exi lucem.")
    call screen dev_foto("escolha_protagonista", "t4_escolha.png")
    $ hud_visivel = False
    $ main_menu = True
    scene preto
    call screen dev_foto("main_menu", "t0_menu.png")
    $ main_menu = False
    $ autoteste = True
    return
