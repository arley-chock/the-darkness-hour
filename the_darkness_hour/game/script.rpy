## script.rpy
## Ponto de entrada: aviso de conteudo, label start, roteamento entre os
## capitulos, seletor de capitulos e os bordoes de cada noite.

init python:

    def onde(local, hora=None):
        """Atualiza o HUD: local atual e (opcional) a hora."""
        store.local_atual = local
        if hora:
            store.relogio = hora

    def olhos_de(pid):
        """No sonho compartilhado: 'seus proprios olhos' ou 'os olhos de X'."""
        if pid == store.protagonista:
            return "pelos seus próprios olhos"
        return "pelos olhos de " + nome_de(pid)

    def marcar_sonho(pid):
        if pid not in store.ja_sonharam:
            store.ja_sonharam.append(pid)

    def registrar_final(nome):
        store.final_obtido = nome
        persistent.zerou = True
        if nome not in persistent.finais_vistos:
            persistent.finais_vistos.append(nome)
        if autoteste:
            ## Relatorio para o teste automatico.
            import os
            caminho = os.path.join(config.basedir, "autoteste_resultado.txt")
            with open(caminho, "a", encoding="utf-8") as f:
                f.write("FINAL=%s protagonista=%s libertadas=%d pistas=%d feitico=%s carta=%s marca=%s rota=%s derrotas=%s\n" % (
                    nome, store.protagonista, store.sombras_libertadas, total_pistas(),
                    store.feitico_completo, store.quem_abriu_carta, store.quem_tem_marca, store.rota_dia3,
                    ",".join(store.derrotas_registro)))

    ## Escolha automatica de opcoes no teste automatico.
    def autoteste_escolha(itens):
        validos = [i for i in itens if i.action and getattr(i.action, "get_sensitive", lambda: True)()]
        return renpy.random.choice(validos or itens).action


## O efeito VHS volta sozinho ao carregar um jogo salvo.
init python:
    def _vhs_ao_carregar():
        vhs_ligar()
    config.after_load_callbacks.append(_vhs_ao_carregar)


## ------------------------------------------------ aviso de conteudo ------
label splashscreen:
    if autoteste:
        return
    scene preto
    with Pause(0.4)
    show screen aviso_conteudo
    with dissolve
    pause
    hide screen aviso_conteudo
    with dissolve
    return

screen aviso_conteudo():
    vbox:
        xalign 0.5
        yalign 0.46
        spacing 34
        xsize 1300
        text "AVISO DE CONTEÚDO" style "painel_titulo" size 60 color "#e0584a" xalign 0.5
        text "The Darkness Hour é uma história de horror sobrenatural. Contém mortes, violência sugerida, cultos, pesadelos e luto. Nenhuma cena é mostrada de forma gráfica." style "painel_texto" text_align 0.5 xalign 0.5
        text "Em Preferências você pode ligar o {color=#fac371}Modo história{/color} (testes de perícia sempre passam) e {color=#fac371}Suavizar descrições{/color} (texto menos explícito)." style "painel_sub" text_align 0.5 xalign 0.5
        text "clique para continuar" style "painel_sub" size 24 xalign 0.5


## No teste automatico, pula o menu principal e comeca direto.
label main_menu:
    if autoteste:
        return
    call screen main_menu
    return


## ----------------------------------------------------------- inicio ------
label start:
    $ vhs_ligar()
    $ veio_da_selecao = False
    if autoteste:
        $ renpy.game.preferences.skip_unseen = True
        $ renpy.game.preferences.skip_after_choices = True
        $ renpy.config.skip_delay = 0
        $ renpy.config.skipping = "slow"
        if _os_auto.environ.get("TDH_CAPITULO"):
            call expression _os_auto.environ["TDH_CAPITULO"]
            $ renpy.quit()
    call prologo
    call dia0
    call dia1
    call dia2
    call dia3
    call dia4
    call final_decidir
    if autoteste:
        $ renpy.quit()
    return


## ----------------------------------------- bordoes de cada noite ---------
## "Boa noite, sonhador" -> sonho -> "Acorde, sonhador" -> "Bom dia, Harrison."
label boa_noite(frase="Boa noite, sonhador."):
    $ limpar_palco()
    $ clima()
    $ ambiente(None)
    $ hud_visivel = False
    $ musica("sonho")
    scene preto
    with adormecer
    show screen frase_central(frase)
    with lento
    pause 2.2
    hide screen frase_central
    with lento
    camera at tom_sonho
    return

label acorde(frase="Acorde, sonhador."):
    $ limpar_palco()
    $ clima()
    $ som("coracao")
    scene preto
    with corte_preto
    camera
    show screen frase_central(frase, "#e0584a")
    with vpunch
    pause 1.6
    hide screen frase_central
    scene branco
    with despertar
    return

label bom_dia(frase="Bom dia, Harrison."):
    $ descansar()
    show screen frase_central(frase, "#10182e")
    with lento
    pause 1.6
    hide screen frase_central
    with lento
    return

screen frase_central(frase, cor="#fdf5cc"):
    zorder 70
    text frase style "painel_titulo" size 72 color cor xalign 0.5 yalign 0.45 italic True


## ------------------------------------------------ seletor de capitulos ---
## Cada ponto de entrada monta um estado plausivel para os dias anteriores.

label preparar_selecao:
    $ vhs_ligar()
    $ veio_da_selecao = True
    call escolher_protagonista
    return

label cap_prologo:
    jump start

label cap_dia0:
    $ vhs_ligar()
    call dia0
    call dia1
    call dia2
    call dia3
    call dia4
    call final_decidir
    return

label cap_dia1:
    call preparar_selecao
    $ anotar("lat_unus", False)
    $ anotar("p_clarice", False)
    $ anotar("p_cacada", False)
    $ anotar("pf_grupo", False)
    call dia1
    call dia2
    call dia3
    call dia4
    call final_decidir
    return

label cap_dia2:
    call preparar_selecao
    $ estado_ate_dia1()
    call dia2
    call dia3
    call dia4
    call final_decidir
    return

label cap_dia3:
    call preparar_selecao
    $ estado_ate_dia1()
    $ estado_ate_dia2()
    call dia3
    call dia4
    call final_decidir
    return

label cap_dia4:
    call preparar_selecao
    $ estado_ate_dia1()
    $ estado_ate_dia2()
    $ estado_ate_dia3()
    call dia4
    call final_decidir
    return

init python:

    def estado_ate_dia1():
        for e in ("lat_unus", "p_clarice", "p_cacada", "pf_grupo", "p_macbel", "lat_sivis",
                  "p_diretoria", "pf_mike", "pf_hamp", "pf_tyler", "pf_macbel"):
            anotar(e, False)
        store.foi_a_diretoria = True
        store.quem_abriu_carta = "cie" if store.protagonista != "cie" else "zom"
        store.abriu_a_carta = False
        store.escapou_do_hamp = True
        marcar_sonho(store.quem_abriu_carta)
        marcar_sonho(store.protagonista)
        ganhar("cinzas", avisar=False)

    def estado_ate_dia2():
        for e in ("p_briga", "lat_nosce", "p_sussurradores", "p_pagina", "p_sonho_ii", "p_amuleto",
                  "pf_diretora", "pf_clarice"):
            anotar(e, False)
        store.espiou_diretor = True
        store.tem_pagina = True
        store.culto_sabe_do_cultista = True
        marcar_sonho("cul")
        ganhar("estilingue", avisar=False)
        ganhar("amuleto", avisar=False)
        ganhar("pagina", avisar=False)
        ganhar("taco", avisar=False)
        ganhar_dobroes(3, avisar=False)

    def estado_ate_dia3():
        for e in ("p_ursos", "lat_pace", "p_marca", "p_filme", "lat_illa", "p_disco", "lat_urere",
                  "p_diagrama", "p_delegacia", "p_hamp", "p_diario", "pf_umbra", "pf_luiz",
                  "pf_agatha", "pf_henry", "p_mapa_antigo"):
            anotar(e, False)
        store.rota_dia3 = "lago"
        store.quem_tem_marca = "cam"
        store.tem_marca = (store.protagonista == "cam")
        store.viu_filme_umbra = True
        store.ouviu_disco = True
        store.diagrama_montado = True
        store.visitou_delegacia = True
        marcar_sonho(sonhador_restante())
        for item in ("diario_fundador", "diagrama", "pedra_azul", "fita", "ingresso", "mapa_antigo"):
            ganhar(item, avisar=False)
        if store.protagonista == "cam":
            ganhar("canivete", avisar=False)
            ganhar("arco", avisar=False)
            store.campista_tem_arco = True
        else:
            store.campista_tem_arco = True
        ganhar("colete", avisar=False)
        ganhar("sanduiche", 2, avisar=False)


## ---------------------------------------------- criacao do protagonista ---
label escolher_protagonista:
    scene preto
    call screen escolha_protagonista
    $ aplicar_arquetipo(_return)
    $ escolhido = _return
    if not autoteste:
        $ novo_nome = renpy.input("Como você se chama? ({color=#91aac6}Enter mantém %s{/color})" % ARQUETIPOS[escolhido]["nome"],
                                  default=ARQUETIPOS[escolhido]["nome"], length=14).strip()
        if novo_nome:
            $ setattr(store, "nome_" + escolhido, novo_nome)
    $ atualizar_sujeitos()
    $ afinidade = {"esp": 4, "cul": 4, "cie": 4, "cam": 4, "zom": 4}
    return

default escolhido = "esp"
default novo_nome = ""
