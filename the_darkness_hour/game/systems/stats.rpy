## stats.rpy
## Atributos, vida, sanidade e os testes de pericia.
##
## Regra dos testes (adaptada do roteiro original):
##   rola-se N "dados de 2 faces" (moedas romanas), cada um com 50% de sucesso;
##   N = valor do atributo + bonus de itens, da Marca e da ajuda do grupo.
##   Dificuldade padrao: 2 sucessos.

init -12 python:

    VIDA_MAX = 8
    SANIDADE_MAX = 10

    ## id, nome exibido, descricao curta
    ATRIBUTOS = [
        ("atletismo", "Atletismo", "Correr, saltar, bater e aguentar o tranco."),
        ("tecnologia", "Tecnologia", "Fechaduras, rádios, máquinas e gambiarras."),
        ("humanas", "Humanas", "Lábia, leitura de gente, história e latim de orelhada."),
        ("religiao", "Religião", "Fé, ocultismo e força de vontade."),
        ("sobrevivencia", "Sobrevivência", "Mata, rastros, primeiros socorros e sangue-frio."),
    ]
    NOME_ATRIBUTO = dict((a, n) for a, n, d in ATRIBUTOS)

    ## Valores iniciais por arquetipo (escala 1-5; o forte comeca em 4).
    BASE_ATRIBUTOS = {
        "esp": {"atletismo": 4, "tecnologia": 2, "humanas": 2, "religiao": 2, "sobrevivencia": 3},
        "cul": {"atletismo": 2, "tecnologia": 2, "humanas": 3, "religiao": 4, "sobrevivencia": 2},
        "cie": {"atletismo": 2, "tecnologia": 4, "humanas": 3, "religiao": 2, "sobrevivencia": 2},
        "cam": {"atletismo": 3, "tecnologia": 2, "humanas": 2, "religiao": 2, "sobrevivencia": 4},
        "zom": {"atletismo": 2, "tecnologia": 2, "humanas": 4, "religiao": 2, "sobrevivencia": 3},
    }

    ## Quem do grupo e especialista em cada atributo (ajuda se for seu amigo).
    ESPECIALISTA = dict((ARQUETIPOS[p]["forte"], p) for p in GRUPO)

    def aplicar_arquetipo(pid):
        """Define o protagonista e copia os atributos do arquetipo."""
        store.protagonista = pid
        store.atributos = dict(BASE_ATRIBUTOS[pid])
        atualizar_sujeitos()

    def treinar(atributo, quanto=1):
        store.atributos[atributo] = min(5, store.atributos[atributo] + quanto)
        renpy.notify("%s +%d" % (NOME_ATRIBUTO[atributo], quanto))

    ## ------------------------------------------------------------- vida --
    ## saude[pid] = [dano normal, dano letal]. Dano normal some ao descansar;
    ## dano letal fica ate o fim da historia.
    def vida_de(pid):
        normal, letal = store.saude[pid]
        return max(0, VIDA_MAX - normal - letal)

    def vida():
        return vida_de(store.protagonista)

    def ferir(pid, quanto, letal=False):
        """Aplica dano sem deixar a vida passar de zero. Devolve o dano real."""
        quanto = max(0, min(quanto, vida_de(pid)))
        store.saude[pid][1 if letal else 0] += quanto
        return quanto

    def curar(pid, quanto):
        """Cura apenas dano normal."""
        real = min(quanto, store.saude[pid][0])
        store.saude[pid][0] -= real
        return real

    def curar_grupo(quanto):
        for p in GRUPO:
            curar(p, quanto)

    def descansar():
        """Fim de capitulo: dano normal zera e a cabeca esfria um pouco."""
        for p in GRUPO:
            store.saude[p][0] = 0
        ganhar_sanidade(2, avisar=False)

    def perder_sanidade(quanto, avisar=True):
        if tem("amuleto") and quanto > 1:
            quanto -= 1                      # o amuleto de Mac Bel protege a mente
        antes = store.sanidade
        store.sanidade = max(0, store.sanidade - quanto)
        if avisar and store.sanidade != antes:
            renpy.notify("Sanidade -%d" % (antes - store.sanidade))

    def ganhar_sanidade(quanto, avisar=True):
        antes = store.sanidade
        store.sanidade = min(SANIDADE_MAX, store.sanidade + quanto)
        if avisar and store.sanidade != antes:
            renpy.notify("Sanidade +%d" % (store.sanidade - antes))

    ## ------------------------------------------------------------ dados --
    def rolar(n):
        """n moedas; devolve lista de True (sucesso) / False (falha)."""
        return [renpy.random.random() < 0.5 for i in range(max(0, int(n)))]

    def moedas_texto(resultados):
        """Desenha a rolagem dentro de uma fala: bolinhas douradas e cinzas."""
        if not resultados:
            return "{color=#56607a}—{/color}"
        partes = []
        for r in resultados:
            partes.append("{color=#e2b246}●{/color}" if r else "{color=#56607a}○{/color}")
        return "".join(partes)

    def bonus_do_teste(atributo):
        """Lista de (motivo, valor) aplicada automaticamente a um teste."""
        lista = []
        if atributo == "religiao":
            if store.tem_marca:
                lista.append(("a Marca", 1))
            if tem("amuleto"):
                lista.append(("Amuleto", 1))
        if atributo == "tecnologia" and tem("kit_ferramentas"):
            lista.append(("Kit de ferramentas", 1))
        if atributo == "sobrevivencia" and tem("canivete"):
            lista.append(("Canivete", 1))
        especialista = ESPECIALISTA.get(atributo)
        if especialista and especialista != store.protagonista \
                and store.afinidade.get(especialista, 0) >= 6:
            lista.append(("ajuda de " + nome_de(especialista), 1))
        if store.sanidade <= 3:
            lista.append(("mente abalada", -1))
        return lista

    def preparar_teste(atributo, dificuldade=2, bonus=0, titulo=None):
        """Monta e rola um teste; o resultado vai para a tela `rolagem`."""
        partes = [(NOME_ATRIBUTO[atributo], store.atributos[atributo])]
        partes.extend(bonus_do_teste(atributo))
        if bonus:
            partes.append(("situação", bonus))
        dados = max(1, sum(v for n, v in partes))
        resultados = rolar(dados)
        sucessos = sum(1 for r in resultados if r)
        passou = sucessos >= dificuldade
        automatico = bool(persistent.modo_historia)
        if automatico:
            passou = True
        return {
            "titulo": titulo or ("Teste de " + NOME_ATRIBUTO[atributo]),
            "atributo": atributo, "dificuldade": dificuldade, "partes": partes,
            "resultados": resultados, "sucessos": sucessos, "passou": passou,
            "automatico": automatico,
        }


default atributos = {"atletismo": 2, "tecnologia": 2, "humanas": 2, "religiao": 2, "sobrevivencia": 2}
default saude = {"esp": [0, 0], "cul": [0, 0], "cie": [0, 0], "cam": [0, 0], "zom": [0, 0]}
default sanidade = 10
default ultimo_teste = None

## Opcoes de acessibilidade (ficam em Preferencias).
default persistent.modo_historia = False
default persistent.suavizar = False
default persistent.efeito_vhs = True


## Chamada padrao na historia:
##     call teste("atletismo")
##     if _return:
##         ...sucesso...
label teste(atributo, dificuldade=2, bonus=0, titulo=None):
    $ ultimo_teste = preparar_teste(atributo, dificuldade, bonus, titulo)
    $ som("moedas")
    call screen rolagem(ultimo_teste)
    $ som("sucesso" if ultimo_teste["passou"] else "falha")
    return ultimo_teste["passou"]


transform moeda_cai(atraso):
    alpha 0.0 yoffset -70
    pause atraso
    parallel:
        linear 0.12 alpha 1.0
    parallel:
        easeout_bounce 0.4 yoffset 0

transform surge_depois(atraso):
    alpha 0.0
    pause atraso
    linear 0.25 alpha 1.0

## Tela da rolagem: as moedas caem uma a uma e o veredito aparece no fim.
screen rolagem(t):
    modal True
    zorder 60
    default espera = 0.16 * len(t["resultados"]) + 0.45

    add Solid("#05070dcc")

    frame:
        style "painel"
        xalign 0.5
        yalign 0.42
        xminimum 900
        padding (70, 50, 70, 54)

        vbox:
            spacing 22
            xalign 0.5

            text t["titulo"] style "painel_titulo" xalign 0.5

            text ("Dificuldade: %d sucesso(s)" % t["dificuldade"]) style "painel_sub" xalign 0.5

            hbox:
                xalign 0.5
                spacing 14
                box_wrap True
                for i, r in enumerate(t["resultados"]):
                    add ("images/fx/moeda_sucesso.png" if r else "images/fx/moeda_falha.png"):
                        at moeda_cai(0.16 * i)
                        zoom 4.0
                        nearest True

            hbox:
                xalign 0.5
                spacing 18
                for nome, valor in t["partes"]:
                    text ("%s %+d" % (nome, valor)) style "painel_sub"

            vbox:
                at surge_depois(espera)
                xalign 0.5
                spacing 8
                if t["automatico"]:
                    text "MODO HISTÓRIA" style "painel_titulo" color "#8fd3e8" xalign 0.5
                    text "sucesso automático" style "painel_sub" xalign 0.5
                elif t["passou"]:
                    text "SUCESSO" style "painel_titulo" color "#f3c26b" size 64 xalign 0.5
                    text ("%d sucesso(s)" % t["sucessos"]) style "painel_sub" xalign 0.5
                else:
                    text "FALHA" style "painel_titulo" color "#e0584a" size 64 xalign 0.5
                    text ("%d sucesso(s)" % t["sucessos"]) style "painel_sub" xalign 0.5
                text "clique para continuar" style "painel_sub" size 24 xalign 0.5

    ## Clique em qualquer lugar (ou Enter/Espaco) para seguir.
    button:
        xfill True
        yfill True
        background None
        action Return()
    key "dismiss" action Return()

    if renpy.is_skipping() or autoteste:
        timer 0.05 action Return()
