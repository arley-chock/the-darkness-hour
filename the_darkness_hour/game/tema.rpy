## tema.rpy
## Visual da interface: usa as pecas do tema "Midnight" do pacote Everyday Life
## (caixa de dialogo, placa de nome, botoes, paineis). Se o pacote nao estiver
## importado, cai num azul-noite chapado e o jogo roda igual.

init -3 python:

    def ui_arquivo(nome, pasta="ui"):
        caminho = "gui/el/%s/%s.png" % (pasta, nome)
        return caminho if renpy.loadable(caminho) else None

    def ui_quadro(nome, bordas=(36, 24, 48, 24), pasta="ui", reserva="#1c2947"):
        """Moldura de 9 fatias com a arte do pacote (ou cor chapada)."""
        caminho = ui_arquivo(nome, pasta)
        if caminho:
            return Frame(caminho, bordas[0], bordas[1], bordas[2], bordas[3], tile=True)
        return Solid(reserva)

    BORDA_BOTAO = (60, 42, 48, 30)
    BORDA_CAIXA = (36, 24, 84, 48)

## Fonte de "maquina de escrever" para cartas e diario: coloque um arquivo em
## game/fonts/maquina.ttf para troca-la; sem ele, usa a fonte padrao.
define gui.fonte_maquina = primeiro_arquivo("fonts/maquina.ttf", "fonts/maquina.otf") or "DejaVuSans.ttf"

## Musica do menu principal (so se o arquivo existir).
init python:
    _tema_menu = primeiro_arquivo("audio/music/tema.ogg", "audio/music/titulo.wav")
    if _tema_menu:
        config.main_menu_music = _tema_menu

## Fundo do menu principal: a capa do livro dourado de Umbra.
image menu_fundo = Fixed(
    Solid("#05070c"),
    Transform("gui/capa_umbra.jpg", xalign=1.0, yalign=0.5, zoom=1.06, xoffset=40) if renpy.loadable("gui/capa_umbra.jpg") else Null(),
    "vinheta",
    xysize=(1920, 1080))

## Os estilos abaixo precisam valer DEPOIS dos de screens.rpy.
init offset = 1

## ------------------------------------------------------------- paineis ----
style painel is default:
    background ui_quadro("el_ui_menu_panel")
    padding (36, 30, 36, 30)

style cartao is default:
    background ui_quadro("el_ui_tooltip")
    padding (20, 12, 20, 14)

style painel_titulo is default:
    font gui.interface_text_font
    size 46
    color "#fac371"
    outlines []

style painel_texto is default:
    size 30
    color "#fdf5cc"
    outlines []

style painel_sub is default:
    size 26
    color "#91aac6"
    outlines []

style maquina is default:
    font gui.fonte_maquina
    size 28
    color "#fdf5cc"
    kerning 0.6
    line_spacing 6
    outlines []

## -------------------------------------------------------------- botoes ----
style bt is default:
    background ui_quadro("el_ui_button_idle", BORDA_BOTAO)
    hover_background ui_quadro("el_ui_button_hover", BORDA_BOTAO)
    insensitive_background ui_quadro("el_ui_button_disabled", BORDA_BOTAO)
    selected_background ui_quadro("el_ui_button_selected", BORDA_BOTAO)
    selected_hover_background ui_quadro("el_ui_button_selected_hover", BORDA_BOTAO)
    padding (60, 22, 46, 28)
    xminimum 432
    hover_sound primeiro_arquivo("audio/el/ui/el_ui_hover.ogg")
    activate_sound primeiro_arquivo("audio/el/ui/el_ui_confirm.ogg")

style bt_text is default:
    size 30
    color "#fdf5cc"
    hover_color "#fac371"
    selected_color "#fac371"
    insensitive_color "#55617a"
    xalign 0.5
    text_align 0.5
    outlines []

style bt_pequeno is bt:
    xminimum 230
    padding (50, 18, 38, 24)

style bt_pequeno_text is bt_text:
    size 26

style bt_acao is bt:
    xminimum 210
    padding (50, 20, 38, 26)

style bt_acao_text is bt_text:
    size 28

style bt_verso is bt:
    xfill True
    padding (60, 14, 46, 20)

style bt_verso_text is bt_text:
    xalign 0.0
    text_align 0.0
    size 28

style bt_aba is default:
    background ui_quadro("el_ui_tab_idle", BORDA_BOTAO)
    hover_background ui_quadro("el_ui_tab_hover", BORDA_BOTAO)
    selected_background ui_quadro("el_ui_tab_selected", BORDA_BOTAO)
    selected_hover_background ui_quadro("el_ui_tab_selected_hover", BORDA_BOTAO)
    padding (50, 18, 38, 24)
    xminimum 200

style bt_aba_text is bt_text:
    size 26

## ---------------------------------------------------- caixa de dialogo ----
style window:
    xalign 0.5
    xfill False
    xsize 1824
    ysize gui.textbox_height
    yalign 1.0
    yoffset -34
    background ui_quadro("el_ui_dialogue_wide", BORDA_CAIXA, reserva="#1b2744ee")

style namebox:
    xminimum 300
    background ui_quadro("el_ui_nameplate")
    padding (36, 12, 40, 18)

style say_label:
    outlines [(3, "#10182e", 0, 0)]

style say_dialogue:
    line_spacing 4
    outlines []

## ------------------------------------------------------------ escolhas ----
style choice_vbox:
    ypos 400

style choice_button:
    background ui_quadro("el_ui_choice_idle", BORDA_BOTAO)
    hover_background ui_quadro("el_ui_choice_hover", BORDA_BOTAO)
    insensitive_background ui_quadro("el_ui_choice_disabled", BORDA_BOTAO)
    hover_sound primeiro_arquivo("audio/el/ui/el_ui_choice_focus.ogg")
    activate_sound primeiro_arquivo("audio/el/ui/el_ui_choice_select.ogg")

style choice_button_text:
    outlines []

## --------------------------------------------------- menus e navegacao ----
style navigation_button:
    background ui_quadro("el_ui_button_idle", BORDA_BOTAO)
    hover_background ui_quadro("el_ui_button_hover", BORDA_BOTAO)
    selected_background ui_quadro("el_ui_button_selected", BORDA_BOTAO)
    selected_hover_background ui_quadro("el_ui_button_selected_hover", BORDA_BOTAO)
    insensitive_background ui_quadro("el_ui_button_disabled", BORDA_BOTAO)
    padding (60, 20, 46, 26)
    xsize 380
    hover_sound primeiro_arquivo("audio/el/ui/el_ui_hover.ogg")
    activate_sound primeiro_arquivo("audio/el/ui/el_ui_confirm.ogg")

## Menus do jogo (Galeria, Preferencias, Salvar...): coluna de navegacao mais
## larga que os botoes e painel escuro liso, sem a linha divisoria padrao.
style game_menu_outer_frame:
    background Solid("#05070cdd")

style game_menu_navigation_frame:
    xsize 480

style game_menu_content_frame:
    left_margin 40

style game_menu_viewport:
    xsize 1360

style return_button:
    xsize 380

style navigation_button_text:
    xalign 0.5
    idle_color "#fdf5cc"
    hover_color "#fac371"
    selected_color "#fac371"
    insensitive_color "#55617a"

style main_menu_frame:
    background Solid("#05070ccc")
    xsize 560

style quick_button_text:
    outlines [(2, "#0b0e14", 0, 0)]

style notify_frame:
    background ui_quadro("el_ui_notification")
    padding (30, 14, 40, 18)
    xalign 1.0
    xoffset -24
    ypos 96

style notify_text:
    color "#fdf5cc"
    outlines []

style confirm_frame:
    background ui_quadro("el_ui_modal")
    padding (70, 60, 70, 60)

style frame:
    background ui_quadro("el_ui_menu_panel")

## ---------------------------------------- barras, sliders e checkboxes ---
## O gerador de GUI do Ren'Py 8.6 nao cria essas imagens; usamos as pecas
## do pacote (com cores chapadas como reserva).
init -3 python:

    def ui_peca(nome, bordas=None, reserva="#33456f", tamanho=None):
        caminho = ui_arquivo(nome)
        if caminho is None:
            return Solid(reserva, xysize=tamanho) if tamanho else Solid(reserva)
        if bordas:
            return Frame(caminho, *bordas, tile=False)
        return caminho

    def ui_caixa(nome, reserva):
        caminho = ui_arquivo(nome)
        if caminho is None:
            return Transform(Solid(reserva, xysize=(48, 48)), yalign=0.5)
        return Transform(caminho, yalign=0.5)

style bar:
    ysize 60
    left_bar ui_peca("el_ui_slider_track_hover", (12, 24, 12, 24), "#fac371")
    right_bar ui_peca("el_ui_slider_track_idle", (12, 24, 12, 24), "#27324f")

style vbar:
    xsize 60
    top_bar Solid("#27324f")
    bottom_bar Solid("#fac371")

style slider:
    ysize 60
    base_bar ui_peca("el_ui_slider_track_idle", (12, 24, 12, 24), "#27324f")
    hover_base_bar ui_peca("el_ui_slider_track_hover", (12, 24, 12, 24), "#33456f")
    thumb ui_peca("el_ui_slider_thumb_idle", None, "#91aac6", (36, 60))
    hover_thumb ui_peca("el_ui_slider_thumb_hover", None, "#fac371", (36, 60))

style vslider:
    xsize 60
    base_bar Solid("#27324f")
    thumb Solid("#91aac6", xysize=(60, 36))
    hover_thumb Solid("#fac371", xysize=(60, 36))

style scrollbar:
    ysize 24
    base_bar Solid("#1c2947")
    thumb Solid("#91aac6")
    hover_thumb Solid("#fac371")

style vscrollbar:
    xsize 36
    base_bar ui_peca("el_ui_scrollbar_track_idle", (0, 12, 0, 12), "#1c2947")
    thumb ui_peca("el_ui_scrollbar_thumb_idle", (12, 24, 12, 24), "#91aac6")
    hover_thumb ui_peca("el_ui_scrollbar_thumb_hover", (12, 24, 12, 24), "#fac371")
    unscrollable "hide"

style check_button:
    foreground ui_caixa("el_ui_checkbox_off_idle", "#27324f")
    hover_foreground ui_caixa("el_ui_checkbox_off_hover", "#33456f")
    selected_foreground ui_caixa("el_ui_checkbox_on_idle", "#fac371")
    selected_hover_foreground ui_caixa("el_ui_checkbox_on_hover", "#fdf5cc")
    padding (74, 8, 8, 8)

style radio_button:
    foreground ui_caixa("el_ui_checkbox_off_idle", "#27324f")
    hover_foreground ui_caixa("el_ui_checkbox_off_hover", "#33456f")
    selected_foreground ui_caixa("el_ui_checkbox_on_idle", "#fac371")
    selected_hover_foreground ui_caixa("el_ui_checkbox_on_hover", "#fdf5cc")
    padding (74, 8, 8, 8)
