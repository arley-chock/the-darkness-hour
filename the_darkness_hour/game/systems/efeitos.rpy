## efeitos.rpy
## Registro de imagens (com placeholders automaticos), sprites dinamicos,
## clima, tons de cena, transicoes, audio seguro e o "palco" que mostra
## sozinho quem esta falando.
##
## Regra geral: nada aqui quebra se um arquivo de arte ou de audio faltar.

init -20 python:

    ## Camadas extras: o clima fica acima dos personagens e o efeito VHS
    ## (grao + vinheta) acima de tudo, mas abaixo da interface.
    renpy.add_layer("clima", above="master")
    renpy.add_layer("vhs", above="clima")

    TEMPO_PACOTE = {"dia": "day", "tarde": "sunset", "noite": "night"}
    TEMPO_NOME = {"dia": "dia", "tarde": "entardecer", "noite": "noite"}

    def placeholder(texto, cor="#141a28", tamanho=(1920, 1080), letra=44):
        """Fundo solido com um rotulo: usado quando a arte ainda nao existe."""
        return Fixed(
            Solid(cor),
            Text(texto, size=letra, color="#8ea0bd", xalign=0.5, yalign=0.5,
                 text_align=0.5, outlines=[]),
            xysize=tamanho)

    def pixel(caminho, zoom=3.0):
        """Amplia arte em pixel sem suavizar (640x360 -> 1920x1080)."""
        return Transform(caminho, zoom=zoom, nearest=True)

    def primeiro_arquivo(*caminhos):
        for c in caminhos:
            if renpy.loadable(c):
                return c
        return None

    ## ------------------------------------------------------------ cenarios
    ## nome no jogo -> (arquivo do pacote Everyday Life, descricao do placeholder)
    CENARIOS = {
        "delegacia": ("police_reception", "Delegacia de Harrison"),
        "capela": ("chapel_exterior", "Capela Romana da Elm Street (fachada)"),
        "nave": ("wedding_hall", "Capela Romana (nave)"),
        "praca": ("town_square", "Praca central de Harrison"),
        "arquivo": ("archive_room", "Arquivo municipal"),
        "quarto": ("bedroom", "Quarto do protagonista"),
        "sala": ("living_room", "Sala de estar"),
        "casa_frente": ("detached_house_front", "Casa dos Winston (gramado)"),
        "casa_winston": ("old_coastal_house", "Casa dos Winston (interior)"),
        "rua": ("residential_lane", "Rua residencial"),
        "jardim": ("back_garden", "Jardim dos fundos"),
        "escola": ("front_gate", "Harrison High (portao)"),
        "corredor": ("hallway", "Harrison High (corredor)"),
        "sala_aula": ("classroom", "Harrison High (sala de aula)"),
        "saguao": ("entrance_lobby", "Harrison High (saguao)"),
        "diretoria": ("small_office", "Harrison High (diretoria)"),
        "escadaria": ("stairwell", "Harrison High (escadaria)"),
        "auditorio": ("auditorium", "Harrison High (auditorio)"),
        "ginasio": ("gymnasium", "Harrison High (ginasio)"),
        "pista": ("athletics_track", "Harrison High (pista)"),
        "laboratorio": ("science_lab", "Harrison High (laboratorio)"),
        "biblioteca": ("library", "Harrison High (biblioteca)"),
        "terraco": ("rooftop", "Harrison High (terraco)"),
        "rua_comercio": ("shopping_street", "Rua do comercio"),
        "parque": ("park", "Parque"),
        "margem": ("riverbank", "Margem do Budd Lake"),
        "mirante": ("hilltop", "Mirante sobre Harrison"),
        "praia": ("beach", "Praia do Budd Lake"),
        "lanchonete": ("seaside_diner", "Lanchonete da Marina"),
        "loja_discos": ("record_shop", "Loja de discos do shopping"),
        "ferragens": ("hardware_shop", "Loja de ferramentas"),
        "videolocadora": ("electronics_shop", "Videolocadora"),
        "shopping": ("indoor_mall_atrium", "Shopping de Harrison"),
        "penhores": ("antique_shop", "Loja de penhores"),
        "loja_fechada": ("closed_storefront", "Loja de penhores (fechada)"),
        "bicicletario": ("bicycle_parking", "Bicicletario"),
        "estrada": ("coastal_road", "Estrada de saida da cidade"),
        "hospital_corredor": ("hospital_corridor", "Hospital (corredor)"),
        "hospital_quarto": ("hospital_room", "Hospital (quarto)"),
        "cinema_saguao": ("cinema_lobby", "Cinema (saguao)"),
        "cinema_sala": ("cinema_auditorium", "Cinema (sala)"),
        "fliperama": ("arcade", "Fliperama"),
        "quadra": ("indoor_court", "Quadra de basquete"),
        "estudio": ("radio_studio", "Estudio"),
        "anfiteatro": ("outdoor_amphitheater", "Palco"),
        "faculdade": ("lecture_hall", "Universidade em Boston"),
        "doca": ("pier", "Doca do Budd Lake"),
        "marina": ("marina", "Barcos no Budd Lake"),
        "quebra_mar": ("breakwater", "Budd Lake (pedras)"),
        "cabana": ("boathouse_interior", "Cabana de pesca"),
        "mata": ("forest_trail", "Mata do Budd Lake"),
        "clareira": ("woodland_clearing", "Clareira da arvore marcada"),
        "enseada": ("rocky_cove", "Enseada do Budd Lake"),
        "pinheiros": ("coastal_pine_walk", "Trilha dos pinheiros"),
        "ponte": ("rural_footbridge", "Interior dos Paises Baixos"),
        "riacho": ("mountain_stream", "Vale distante"),
        "beco": ("service_alley", "Beco de servico"),
        "porao": ("storage_basement", "Porao da capela"),
    }

    for _nome, (_slug, _desc) in CENARIOS.items():
        for _pt, _en in TEMPO_PACOTE.items():
            ## 1) arte propria em images/bg/  2) pacote  3) placeholder
            _proprio = primeiro_arquivo("images/bg/%s_%s.png" % (_nome, _pt),
                                        "images/bg/%s_%s.jpg" % (_nome, _pt))
            _pacote = "images/el/bg/%s_%s.png" % (_slug, _en)
            if _proprio:
                _d = Transform(_proprio, xysize=(1920, 1080))
            elif renpy.loadable(_pacote):
                _d = pixel(_pacote)
            else:
                _d = placeholder("BG: %s - %s" % (_desc, TEMPO_NOME[_pt]))
            renpy.image(("bg", _nome, _pt), _d)

    ## Ilustracoes (CG). nome -> (arquivo do pacote, descricao)
    CGS = {
        "carta": ("cafe_letter", "CG: carta lacrada"),
        "caderno": ("bedroom_journal", "CG: caderno em branco"),
        "guarda_chuva": ("school_umbrella", "CG: guarda-chuva esquecido"),
        "partida": ("station_departure", "CG: partida"),
        "lembranca": ("beach_keepsake", "CG: lembranca na praia"),
        "desejo": ("shrine_wish", "CG: desejo"),
    }
    for _nome, (_arq, _desc) in CGS.items():
        _proprio = primeiro_arquivo("images/cg/%s.png" % _nome, "images/cg/%s.jpg" % _nome)
        _pacote = "images/el/cg/%s.png" % _arq
        if _proprio:
            _d = Transform(_proprio, xysize=(1920, 1080))
        elif renpy.loadable(_pacote):
            _d = pixel(_pacote)
        else:
            _d = placeholder(_desc)
        renpy.image(("cg", _nome), _d)

    ## As duas imagens do autor: o mapa antigo e a capa do livro de Umbra.
    if renpy.loadable("images/cg/mapa_antigo.jpg"):
        renpy.image("cg mapa_antigo", Fixed(
            Solid("#0b0d14"),
            Transform("images/cg/mapa_antigo.jpg", xalign=0.5, yalign=0.5, zoom=1.02),
            xysize=(1920, 1080)))
    else:
        renpy.image("cg mapa_antigo", placeholder("CG: mapa antigo de Harrison"))

    if renpy.loadable("gui/capa_umbra.jpg"):
        renpy.image("cg livro_umbra", Fixed(
            Solid("#000000"),
            Transform("gui/capa_umbra.jpg", xalign=0.5, yalign=0.5, zoom=1.02),
            xysize=(1920, 1080)))
    else:
        renpy.image("cg livro_umbra", placeholder("CG: livro dourado de Umbra"))

    ## Molduras de primeiro plano (carteira da sala, mesa da lanchonete).
    for _nome, _arq in (("carteira", "classroom_desk"), ("mesa", "cafe_table"),
                        ("grade", "park_railing")):
        for _pt, _en in TEMPO_PACOTE.items():
            _frente_arq = "images/el/frente/%s_%s.png" % (_arq, _en)
            renpy.image(("frente", _nome, _pt), pixel(_frente_arq) if renpy.loadable(_frente_arq) else Null())

    ## ---------------------------------------------------------- personagens
    ## id no jogo -> personagem do pacote (e cor do placeholder)
    ELENCO = {
        "esp": ("golden_athlete", "#b8863a"),
        "cul": ("tattooed_resident", "#4a3a6a"),
        "cie": ("cardigan_student", "#3a6a7a"),
        "cam": ("sporty_student", "#6a4a2a"),
        "zom": ("creative_student", "#6a7a9a"),
        "mike": ("office_worker", "#2a4a6a"),
        "hamp": ("coastal_resident", "#3a3a4a"),
        "tyler": ("jacket_student", "#2a5a5a"),
        "macbel": ("shopkeeper", "#8a6a2a"),
        "luiz": ("older_man", "#5a2a2a"),
        "diretora": ("teacher", "#5a3a2a"),
        "agatha": ("older_woman", "#5a3a6a"),
        "henry": ("cafe_worker", "#7a4a2a"),
    }
    EXPRESSOES = {
        "neutro": "neutral", "sorriso": "smile", "aflito": "worried", "rindo": "laughing",
        "triste": "sad", "bravo": "annoyed", "surpreso": "surprised", "vergonha": "embarrassed",
    }
    COM_CAPA = ("esp", "cul", "cie", "cam", "zom", "tyler", "luiz", "mike")

    _cache_sprite = {}

    def luz_atual():
        """Descobre dia/tarde/noite pelo cenario que esta na tela."""
        forcada = getattr(store, "luz_forcada", None)
        if forcada:
            return forcada
        try:
            atributos = renpy.get_attributes("bg") or ()
        except Exception:
            atributos = ()
        for a in atributos:
            if a in TEMPO_PACOTE:
                return TEMPO_PACOTE[a]
        return "day"

    def sprite_dinamico(st, at, pid, expr):
        """Escolhe o arquivo do sprite conforme a luz da cena e a roupa."""
        pacote, cor = ELENCO[pid]
        luz = luz_atual()
        capa = "chuva_" if (getattr(store, "roupa_chuva", False) and pid in COM_CAPA) else ""
        chave = (pid, expr, luz, capa)
        if chave not in _cache_sprite:
            ingles = EXPRESSOES[expr]
            arquivo = primeiro_arquivo(
                "images/chars/%s_%s.png" % (pid, expr),
                "images/el/chars/%s/%s%s_%s.png" % (pacote, capa, ingles, luz),
                "images/el/chars/%s/%s_%s.png" % (pacote, ingles, luz),
                "images/el/chars/%s/neutral_day.png" % pacote)
            if arquivo is None:
                nome = getattr(store, "NOMES_ELENCO", {}).get(pid, pid)
                d = placeholder("SPRITE\n%s\n(%s)" % (nome, expr), cor, (576, 960), 34)
            elif arquivo.startswith("images/chars/"):
                d = Image(arquivo)
            else:
                d = pixel(arquivo)
            _cache_sprite[chave] = d
        return _cache_sprite[chave], None

    for _pid in ELENCO:
        for _expr in EXPRESSOES:
            renpy.image((_pid, _expr), DynamicDisplayable(sprite_dinamico, _pid, _expr))

    ## Sombras: silhuetas dos proprios moradores (os Sussurradores sao gente
    ## possuida), escurecidas por matriz de cor.
    def silhueta(pacote, tinta="#0d1020", zoom=3.0, alfa=0.93):
        p = "images/el/chars/%s/neutral_night.png" % pacote
        if not renpy.loadable(p):
            return placeholder("SOMBRA", "#05060c", (576, 960), 34)
        return Transform(p, zoom=zoom, nearest=True, matrixcolor=TintMatrix(tinta), alpha=alfa)

    renpy.image("sombra a", silhueta("office_worker"))
    renpy.image("sombra b", silhueta("older_woman"))
    renpy.image("sombra c", silhueta("jacket_student"))
    renpy.image("sombra d", silhueta("teacher"))
    renpy.image("sombra e", silhueta("florist"))
    renpy.image("sombra boa", silhueta("florist", "#2a4a7a", 3.0, 0.8))
    renpy.image("fanatico", silhueta("older_man", "#3a1010", 3.0, 1.0))

    ## Umbra: alta, distorcida, olhos vermelhos.
    def montar_umbra():
        z = 4.5
        corpo = silhueta("florist", "#4a0c1c", z, 0.94)
        olho = "images/fx/olho_vermelho.png"
        partes = []
        ## Aura escura atras do corpo, para destacar a silhueta no ceu.
        if renpy.loadable("images/fx/brilho_azul.png"):
            partes.append(Transform("images/fx/brilho_azul.png", matrixcolor=TintMatrix("#ff2a3a"),
                                    zoom=13.0, alpha=0.35, xpos=int(96 * z) - 416, ypos=int(150 * z) - 416))
        partes.append(corpo)
        ## "Algo brilha em seu interior": a luz dourada presa no peito.
        if renpy.loadable("images/fx/brilho_azul.png"):
            partes.append(Transform("images/fx/brilho_azul.png", matrixcolor=TintMatrix("#ffd36a"),
                                    zoom=2.2, xpos=int(96 * z) - 70, ypos=int(150 * z) - 70))
        if renpy.loadable(olho):
            for ox, oy in ((79.0, 68.5), (99.5, 68.0)):
                partes.append(Transform(olho, xpos=int(ox * z) - 24, ypos=int(oy * z) - 24))
        return Fixed(*partes, xysize=(int(192 * z), int(320 * z)))

    renpy.image("umbra_base", montar_umbra())

    ## ---------------------------------------------------------------- clima
    def clima_animado(efeito, quadros):
        partes = []
        for i in range(quadros):
            p = "images/el/clima/%s/%03d.png" % (efeito, i)
            if not renpy.loadable(p):
                return Null()
            partes.extend((Image(p, mipmap=False), 1.0 / 12.0))
        return Transform(Animation(*partes), xysize=(1920, 1080), nearest=True)

    CLIMAS = {"chuva": ("light_rain", 48), "tempestade": ("heavy_rain", 48),
              "nevoa": ("drifting_fog", 96), "folhas": ("falling_leaves", 96)}
    for _nome, (_arq, _n) in CLIMAS.items():
        renpy.image(("clima", _nome), clima_animado(_arq, _n))

    def clima(nome=None):
        """clima("chuva") liga; clima() desliga. Fica acima dos personagens."""
        renpy.scene(layer="clima")
        if nome:
            renpy.show("clima " + nome, layer="clima")

    ## ----------------------------------------------------------- transicoes
    def mascara(nome, tempo=0.7):
        p = "images/el/trans/%s.png" % nome
        if renpy.loadable(p):
            return ImageDissolve(p, tempo, ramplen=8)
        return Dissolve(tempo)

    ## ---------------------------------------------------------------- audio
    renpy.music.register_channel("ambiente", mixer="sfx", loop=True, tight=True)

    _EL_M = "audio/el/music/el_music_%s_loop.ogg"
    MUSICAS = {
        "tema": "audio/music/titulo.wav",
        "sombras": "audio/music/sombras.wav",
        "sonho": "audio/music/sonho.wav",
        "combate": "audio/music/combate.wav",
        "umbra": "audio/music/umbra.wav",
        "misterio": _EL_M % "a_question_at_dusk",
        "noite": _EL_M % "blue_hour",
        "escola": _EL_M % "after_class",
        "lanchonete": _EL_M % "corner_table",
        "passeio": _EL_M % "harbor_walk",
        "tristeza": _EL_M % "words_left_unsent",
        "final": _EL_M % "tomorrow_by_the_sea",
        "comedia": _EL_M % "wrong_umbrella",
        "manha": _EL_M % "quiet_morning",
        "calma": _EL_M % "open_windows",
        "luzes": _EL_M % "lantern_evening",
        "ternura": _EL_M % "almost_said_it",
    }
    _EL_S = "audio/el/sfx/el_sfx_%s.ogg"
    SONS = {
        "telefone": "audio/sfx/telefone.wav", "tiro": "audio/sfx/tiro.wav",
        "sino": "audio/sfx/sino.wav", "sussurros": "audio/sfx/sussurros.wav",
        "coracao": "audio/sfx/coracao.wav", "impacto": "audio/sfx/impacto.wav",
        "chama": "audio/sfx/chama.wav", "vento": "audio/sfx/vento.wav",
        "moedas": "audio/sfx/moedas.wav", "estatica": "audio/sfx/estatica.wav",
        "explosao": "audio/sfx/explosao.wav", "agua": "audio/sfx/agua.wav",
        "grito": "audio/sfx/grito.wav", "sucesso": "audio/sfx/sucesso.wav",
        "falha": "audio/sfx/falha.wav",
        "porta_abre": _EL_S % "door_open", "porta_fecha": _EL_S % "door_close",
        "batida": _EL_S % "door_knock", "macaneta": _EL_S % "door_handle",
        "pagina": _EL_S % "page_turn", "livro": _EL_S % "book_close",
        "caneta": _EL_S % "pen_writing", "bicicleta": _EL_S % "bicycle_bell",
        "interruptor": _EL_S % "light_switch", "ziper": _EL_S % "bag_zipper",
        "passo": _EL_S % "footstep_tile", "passo_mata": _EL_S % "footstep_gravel",
        "passo_madeira": _EL_S % "footstep_wood", "xicara": _EL_S % "cup_set_down",
        "teclado": _EL_S % "keyboard_typing",
        "notificacao": "audio/el/ui/el_ui_notification.ogg",
        "capitulo": "audio/el/ui/el_ui_chapter.ogg",
        "destrava": "audio/el/ui/el_ui_unlock.ogg",
    }
    _EL_A = "audio/el/amb/el_amb_%s.ogg"
    AMBIENTES = {
        "chuva": _EL_A % "rain_outdoors", "chuva_janela": _EL_A % "rain_window",
        "noite": _EL_A % "night_town", "brisa": _EL_A % "park_breeze",
        "lago": _EL_A % "ocean_shore", "cafe": _EL_A % "cafe_room",
        "sala": _EL_A % "classroom_room",
    }

    def _achar_audio(pasta, nome, tabela):
        ## Um arquivo proprio em audio/<pasta>/<nome>.ogg substitui o padrao.
        return primeiro_arquivo("audio/%s/%s.ogg" % (pasta, nome), tabela.get(nome, ""))

    def musica(nome=None, fade=1.5):
        """Toca uma musica pelo apelido; sem argumento, para. Nunca quebra."""
        arquivo = _achar_audio("music", nome, MUSICAS) if nome else None
        if arquivo:
            renpy.music.play(arquivo, channel="music", fadein=fade, fadeout=fade, if_changed=True)
        else:
            renpy.music.stop(channel="music", fadeout=fade)

    def som(nome):
        arquivo = _achar_audio("sfx", nome, SONS)
        if arquivo:
            renpy.sound.play(arquivo, channel="sound")

    def ambiente(nome=None, fade=1.0):
        arquivo = _achar_audio("amb", nome, AMBIENTES) if nome else None
        if arquivo:
            renpy.music.play(arquivo, channel="ambiente", fadein=fade, fadeout=fade, if_changed=True)
        else:
            renpy.music.stop(channel="ambiente", fadeout=fade)

    ## ---------------------------------------------------------------- palco
    ## Mostra automaticamente o sprite de quem fala. Ficam ate dois na tela:
    ## quem fala em destaque, o outro levemente escurecido.

    def palco_callback(pid):
        def chamada(evento, interact=True, **kwargs):
            if evento == "begin":
                palco_falar(pid)
        return chamada

    def palco_falar(pid):
        if not getattr(store, "palco_ligado", True):
            return
        lugares = list(store.palco_lugares)
        for i in (0, 1):
            if lugares[i] and not renpy.showing(lugares[i]):
                lugares[i] = None
        ## Mostrado a mao pela cena (show ... at ...): respeita a posicao.
        if renpy.showing(pid) and pid not in lugares:
            return
        if pid in lugares:
            i = lugares.index(pid)
        else:
            if lugares[0] is None:
                i = 0
            elif lugares[1] is None:
                i = 1
            else:
                i = 1 - store.palco_ultimo
            if lugares[i]:
                renpy.hide(lugares[i])
            lugares[i] = pid
        store.palco_lugares = lugares
        store.palco_ultimo = i
        da_fala = [a for a in (renpy.get_say_attributes() or ()) if a in EXPRESSOES]
        for j in (0, 1):
            quem = lugares[j]
            if not quem:
                continue
            atributos = [a for a in (renpy.get_attributes(quem) or ()) if a in EXPRESSOES]
            if j == i and da_fala:
                atributos = da_fala
            expr = atributos[0] if atributos else "neutro"
            posicao = store.palco_esquerda if j == 0 else store.palco_direita
            foco = store.palco_falando if j == i else store.palco_ouvindo
            renpy.show("%s %s" % (quem, expr), at_list=[posicao, foco], tag=quem)

    def limpar_palco():
        """Tira os personagens da tela (narracao longa, sonhos, cortes)."""
        for quem in store.palco_lugares:
            if quem and renpy.showing(quem):
                renpy.hide(quem)
        store.palco_lugares = [None, None]

    def vhs_ligar():
        renpy.scene(layer="vhs")
        renpy.show("vhs_overlay", layer="vhs")


default palco_lugares = [None, None]
default palco_ultimo = 0
default palco_ligado = True
default roupa_chuva = False
default luz_forcada = None

## Posicoes e foco do palco automatico.
transform palco_esquerda:
    xanchor 0.5 yanchor 1.0 xpos 0.27 ypos 1.0 yoffset 70

transform palco_direita:
    xanchor 0.5 yanchor 1.0 xpos 0.73 ypos 1.0 yoffset 70

transform palco_centro:
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 1.0 yoffset 70

transform palco_falando:
    matrixcolor BrightnessMatrix(0.0)

transform palco_ouvindo:
    matrixcolor BrightnessMatrix(-0.2) * SaturationMatrix(0.75)

## Cores chapadas uteis.
image preto = Solid("#000000")
image branco = Solid("#ffffff")
image sangue = Solid("#3d0408")
image ceu_vermelho = Solid("#7a0d12")

## Umbra respira e ondula: "bela, alta, distorcida".
image umbra:
    "umbra_base"
    xanchor 0.5 yanchor 0.0 xpos 0.5 ypos -10 zoom 0.85
    parallel:
        ease 2.6 yoffset 26
        ease 2.6 yoffset 0
        repeat
    parallel:
        ease 1.9 xzoom 1.035
        ease 1.9 xzoom 0.97
        repeat

## Sombras tremulam.
transform tremula:
    alpha 0.9
    parallel:
        ease 0.9 alpha 0.72
        ease 0.9 alpha 0.95
        repeat
    parallel:
        ease 1.3 xoffset 8
        ease 1.3 xoffset -8
        repeat

## Efeito VHS: grao animado + vinheta (desligavel nas preferencias).
image grao_filme:
    Transform("images/fx/grao_0.png", xysize=(1920, 1080))
    pause 0.09
    Transform("images/fx/grao_1.png", xysize=(1920, 1080))
    pause 0.09
    Transform("images/fx/grao_2.png", xysize=(1920, 1080))
    pause 0.09
    Transform("images/fx/grao_3.png", xysize=(1920, 1080))
    pause 0.09
    repeat

image vinheta = Transform("images/fx/vinheta.png", xysize=(1920, 1080))

image vhs_overlay = ConditionSwitch(
    "persistent.efeito_vhs", Fixed("grao_filme", "vinheta", xysize=(1920, 1080)),
    "True", Null())

## Tons de cena, aplicados a camada inteira com `camera at ...`.
transform tom_normal:
    matrixcolor IdentityMatrix()

transform tom_nublado:
    ## O verao acabou: tudo fica azul-acinzentado.
    matrixcolor TintMatrix("#b7c4d6") * SaturationMatrix(0.5)

transform tom_pantano:
    matrixcolor TintMatrix("#a9c4b4") * SaturationMatrix(0.55) * BrightnessMatrix(-0.05)

transform tom_sonho:
    matrixcolor TintMatrix("#ff8e8e") * SaturationMatrix(0.55) * ContrastMatrix(1.2)
    xalign 0.5 yalign 0.5
    block:
        ease 4.0 zoom 1.03
        ease 4.0 zoom 1.0
        repeat

transform tom_eclipse:
    matrixcolor TintMatrix("#d97f7f") * BrightnessMatrix(-0.1) * SaturationMatrix(0.7)

transform tom_umbra:
    matrixcolor TintMatrix("#ff5a5a") * ContrastMatrix(1.25) * BrightnessMatrix(-0.05)

transform tom_escuro:
    matrixcolor BrightnessMatrix(-0.35) * SaturationMatrix(0.5)

## Transicoes.
define tr_iris = mascara("diamond_iris", 0.8)
define tr_mosaico = mascara("mosaic_tiles", 0.8)
define tr_lanterna = mascara("lantern_glow", 0.8)
define tr_onda = mascara("shoreline_sweep", 0.7)
define tr_portas = mascara("train_doors", 0.7)
define tr_diagonal = mascara("postcard_diagonal", 0.7)
define tr_faixas = mascara("crosswalk", 0.7)
define tr_horizonte = mascara("sunset_horizon", 0.7)

define despertar = Fade(0.25, 0.4, 1.4, color="#ffffff")
define adormecer = Fade(1.3, 0.9, 1.0, color="#000000")
define corte_preto = Fade(0.35, 0.45, 0.6, color="#000000")
define piscar_vermelho = Fade(0.07, 0.0, 0.5, color="#8a0b0b")
define piscar_branco = Fade(0.05, 0.0, 0.4, color="#ffffff")
define piscar_azul = Fade(0.06, 0.0, 0.6, color="#bfe6ff")
define lento = Dissolve(1.2)

## --------------------------------------------------------------- cartas ---
## Toda carta enigmatica aparece, e lida, e depois queima em chama fria.

transform carta_surge:
    alpha 0.0 yoffset 40 rotate -2.0
    easeout 0.5 alpha 1.0 yoffset 0

transform carta_queima:
    matrixcolor IdentityMatrix()
    parallel:
        linear 0.45 matrixcolor TintMatrix("#a8dcff") * BrightnessMatrix(0.3)
    parallel:
        pause 0.3
        linear 1.1 alpha 0.0
    parallel:
        pause 0.3
        easein 1.1 yoffset -70

transform chama_pulsa:
    alpha 0.0 zoom 6.0 xalign 0.5 yalign 0.42
    linear 0.4 alpha 0.9 zoom 11.0
    linear 0.5 alpha 0.6 zoom 14.0
    linear 0.6 alpha 0.0 zoom 17.0

screen carta(texto, queimando=False):
    zorder 40
    if queimando:
        add "images/fx/brilho_azul.png" at chama_pulsa
    frame:
        at (carta_queima if queimando else carta_surge)
        background Solid("#e9dfc6")
        xalign 0.5
        yalign 0.38
        xsize 980
        padding (70, 60, 70, 60)
        vbox:
            spacing 26
            xfill True
            text texto:
                font gui.fonte_maquina
                size 46
                color "#2a1612"
                text_align 0.5
                xalign 0.5
                outlines []
                line_spacing 10
            add Solid("#7a1b12", xysize=(140, 4)) xalign 0.5

label mostrar_carta(texto):
    $ som("pagina")
    show screen carta(texto)
    with dissolve
    return

label queimar_carta(texto):
    $ som("chama")
    show screen carta(texto, queimando=True)
    pause 1.5
    hide screen carta
    with piscar_azul
    return

## Olho vermelho solto (sonhos, cenas de Umbra).
image olho_vermelho = "images/fx/olho_vermelho.png"
