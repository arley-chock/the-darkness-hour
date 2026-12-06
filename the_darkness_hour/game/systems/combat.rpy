## combat.rpy
## Combate por turnos: o grupo age, depois os inimigos.
##
##   call combate("sussurradores")
##   -> _return vale "vitoria", "fuga" ou "derrota" (esta ultima so quando o
##      jogador escolhe aceitar a derrota contra Umbra)
##
## O jogador controla o protagonista; os colegas atacam (ou seguram as
## sombras) sozinhos. Dano NORMAL some ao fim do capitulo; dano LETAL nao.

init -10 python:
    import copy

    TIPOS_INIMIGO = {
        "sussurrador": {"nome": "Sussurrador", "vida": 8, "etereo": True,
                        "imagens": ["sombra a", "sombra b", "sombra c"]},
        "vigia": {"nome": "Vigia do Lago", "vida": 10, "etereo": True, "imagens": ["sombra d"]},
        "sombra": {"nome": "Sombra", "vida": 3, "etereo": False, "libertavel": True,
                   "imagens": ["sombra a", "sombra b", "sombra c", "sombra d", "sombra e"]},
        "sacristao": {"nome": "Sacristão", "vida": 12, "escudo": 2, "imagens": ["fanatico"]},
        "fanaticos": {"nome": "Fanáticos", "vida": 30, "escudo": 5, "imagens": ["fanatico"]},
        "umbra": {"nome": "Umbra", "vida": 50, "chefe": True, "imagens": ["umbra"]},
    }

    ENCONTROS = {
        "sussurradores": {
            "titulo": "Sussurradores Sombrios", "inimigos": ["sussurrador"] * 3, "fuga": True,
            "dica": "Forma etérea: golpes comuns perdem 1 de dano. O ataque de medo se resiste rezando."},
        "vigia": {
            "titulo": "O Vigia do Lago", "inimigos": ["vigia"], "fuga": True,
            "dica": "Sozinho, mas teimoso. Cada vez que o medo vence, ele engorda."},
        "sacristao": {
            "titulo": "O Sacristão", "inimigos": ["sacristao"], "fuga": True,
            "dica": "O escudo de madeira absorve os primeiros golpes."},
        "fanaticos": {
            "titulo": "Os Cinco da Elm Street", "inimigos": ["fanaticos"], "fuga": False,
            "dica": "Bastões de pedra vermelha: 5 ou 6 acertos atordoam. Quebre o escudo primeiro."},
        "sombras": {
            "titulo": "As Dez Sombras do Lago", "inimigos": ["sombra"] * 10, "fuga": False,
            "libertar": True, "frente": 3,
            "dica": "São gente da cidade. LIBERTAR devolve cada uma a si mesma, e as libertas curam o grupo."},
        "umbra": {
            "titulo": "Umbra, a Deusa das Sombras", "inimigos": ["umbra"], "fuga": False,
            "libertar": True, "musica": "umbra",
            "dica": "Ela não morre: precisa ser contida. Sobreviva até o feitiço."},
    }

    PESO_ALVO_JOGADOR = 3
    PESO_ALVO_COLEGA = 2

    ## ------------------------------------------------------------ estado --
    def combate_iniciar(encontro):
        dados = ENCONTROS[encontro]
        inimigos = []
        contagem = {}
        for tipo in dados["inimigos"]:
            contagem[tipo] = contagem.get(tipo, 0) + 1
            inimigos.append(novo_inimigo(tipo, contagem[tipo], dados["inimigos"].count(tipo)))
        store.cb = {
            "id": encontro, "titulo": dados["titulo"], "dica": dados.get("dica", ""),
            "inimigos": inimigos, "rodada": 1, "log": [], "resultado": None,
            "defesa": 0, "jogador_atordoado": 0, "colegas_atordoados": [],
            "usou_amp": False, "usou_colete": False, "etereo_anulado": False,
            "postura": "atacar", "feitico_tentado": False, "furia": False,
            "caidos": [p for p in companheiros() if vida_de(p) <= 0],
            "pode_fugir": dados.get("fuga", False), "pode_libertar": dados.get("libertar", False),
            "frente": dados.get("frente", 99), "musica": dados.get("musica", "combate"),
            "invocadas": 0,
        }
        ## Copia de seguranca para "tentar de novo" sem perder progresso.
        store.cb_backup = {
            "saude": copy.deepcopy(dict(store.saude)), "inventario": dict(store.inventario),
            "sanidade": store.sanidade, "libertadas": store.sombras_libertadas,
            "destruidas": store.sombras_destruidas, "arma": store.arma_equipada,
        }

    def combate_restaurar():
        b = store.cb_backup
        store.saude = copy.deepcopy(b["saude"])
        store.inventario = dict(b["inventario"])
        store.sanidade = b["sanidade"]
        store.sombras_libertadas = b["libertadas"]
        store.sombras_destruidas = b["destruidas"]
        store.arma_equipada = b["arma"]

    def novo_inimigo(tipo, numero=1, total=1):
        base = TIPOS_INIMIGO[tipo]
        nome = base["nome"] if total == 1 else "%s %d" % (base["nome"], numero)
        return {
            "tipo": tipo, "nome": nome, "vida": base["vida"], "vida_max": base["vida"],
            "escudo": base.get("escudo", 0), "atordoado": 0, "stun_pronto": False,
            "libertado": False,
            "imagem": base["imagens"][(numero - 1) % len(base["imagens"])],
        }

    def vivos():
        return [i for i in store.cb["inimigos"] if i["vida"] > 0 and not i["libertado"]]

    def indices_vivos():
        return [n for n, i in enumerate(store.cb["inimigos"]) if i["vida"] > 0 and not i["libertado"]]

    def colegas_de_pe():
        return [p for p in companheiros() if vida_de(p) > 0]

    def umbra_viva():
        for i in store.cb["inimigos"]:
            if i["tipo"] == "umbra":
                return i if i["vida"] > 0 else None
        return None

    def cb_log(texto):
        store.cb["log"].append(texto)

    def lista_nomes(ids):
        nomes = [nome_de(p) for p in ids]
        if len(nomes) <= 1:
            return "".join(nomes)
        return ", ".join(nomes[:-1]) + " e " + nomes[-1]

    ## ------------------------------------------------------------- dano --
    def aplicar_dano(inimigo, dano, bento=False):
        """Aplica dano a um inimigo (forma eterea e escudo). Devolve o texto."""
        notas = []
        tipo = TIPOS_INIMIGO[inimigo["tipo"]]
        if dano > 0 and tipo.get("etereo") and not bento and not store.cb["etereo_anulado"]:
            dano = max(1, dano - 1)
            notas.append("forma etérea")
        if dano > 0 and inimigo["escudo"] > 0:
            absorvido = min(inimigo["escudo"], dano)
            inimigo["escudo"] -= absorvido
            dano -= absorvido
            notas.append("o escudo apara %d" % absorvido if inimigo["escudo"] > 0
                         else "o escudo racha e cai")
        inimigo["vida"] = max(0, inimigo["vida"] - dano)
        texto = "%d de dano" % dano
        if notas:
            texto += " (%s)" % ", ".join(notas)
        if inimigo["vida"] <= 0:
            if inimigo["tipo"] == "sombra":
                store.sombras_destruidas += 1
                texto += ". {color=#e0584a}%s se desfaz em fumaça.{/color}" % inimigo["nome"]
            elif inimigo["tipo"] == "umbra":
                texto += "."
            else:
                texto += ". {color=#f3c26b}%s cai.{/color}" % inimigo["nome"]
        else:
            texto += "."
        return texto

    def ferir_membro(pid, normal=0, letal=0):
        """Fere alguem do grupo; a defesa do jogador abate o dano. Devolve texto."""
        if pid == store.protagonista and store.cb["defesa"] > 0:
            corte = store.cb["defesa"]
            tirado = min(letal, corte)
            letal -= tirado
            corte -= tirado
            normal = max(0, normal - corte)
            if normal == 0 and letal == 0:
                return "Você aguenta firme: {color=#8fd3e8}nenhum dano{/color}."
        partes = []
        if letal:
            real = ferir(pid, letal, True)
            if real:
                partes.append("{color=#e0584a}%d de dano LETAL{/color}" % real)
        if normal:
            real = ferir(pid, normal, False)
            if real:
                partes.append("%d de dano" % real)
        if not partes:
            return ""
        quem = "Você sofre" if pid == store.protagonista else "%s sofre" % nome_de(pid)
        texto = "%s %s." % (quem, " e ".join(partes))
        if vida_de(pid) <= 0 and pid != store.protagonista and pid not in store.cb["caidos"]:
            store.cb["caidos"].append(pid)
            texto += " {color=#e0584a}%s cai de joelhos, fora da luta.{/color}" % nome_de(pid)
        return texto

    def escolher_alvo():
        opcoes = [(store.protagonista, PESO_ALVO_JOGADOR)]
        opcoes.extend((p, PESO_ALVO_COLEGA) for p in colegas_de_pe())
        total = sum(peso for p, peso in opcoes)
        sorte = renpy.random.random() * total
        for p, peso in opcoes:
            sorte -= peso
            if sorte <= 0:
                return p
        return store.protagonista

    def nome_alvo(pid):
        return "você" if pid == store.protagonista else nome_de(pid)

    ## ------------------------------------------------------ acoes: voce --
    def dados_de_ataque():
        """(dados, dano extra, bento, nome da arma) do ataque do jogador."""
        arma = store.arma_equipada
        if arma and tem(arma):
            d = ITENS[arma]
            dados = store.atributos[d["atributo"]] + d["dados"]
            return dados, d["dano"], d["bento"] or store.tem_marca, d["nome"].lower()
        return store.atributos["atletismo"], 0, store.tem_marca, "os punhos"

    def combate_jogador(acao):
        """Resolve a acao escolhida na tela `combate_acoes`."""
        cb = store.cb
        tipo = acao[0]
        if tipo == "atacar":
            cb["postura"] = "atacar"
            alvo = cb["inimigos"][acao[1]]
            dados, extra, bento, arma = dados_de_ataque()
            r = rolar(dados)
            s = sum(r)
            if s == 0:
                cb_log("Você ataca %s com %s: %s — erra." % (alvo["nome"], arma, moedas_texto(r)))
            else:
                som("impacto")
                cb_log("Você ataca %s com %s: %s — %s" % (
                    alvo["nome"], arma, moedas_texto(r), aplicar_dano(alvo, s + extra, bento)))
        elif tipo == "libertar":
            cb["postura"] = "libertar"
            combate_libertar()
        elif tipo == "rezar":
            cb["postura"] = "atacar"
            dados = store.atributos["religiao"] + sum(v for n, v in bonus_do_teste("religiao"))
            r = rolar(max(1, dados))
            s = sum(r)
            cb["defesa"] = s
            texto = "Você firma os pés e reza baixinho: %s — " % moedas_texto(r)
            if s >= 2:
                ganhar_sanidade(1, avisar=False)
                texto += "{color=#8fd3e8}a mente clareia{/color} e os próximos golpes pesam %d a menos." % s
            elif s == 1:
                texto += "os próximos golpes pesam 1 a menos."
            else:
                texto += "as palavras não vêm."
            cb_log(texto)
        elif tipo == "item":
            combate_item(acao[1])
        elif tipo == "fugir":
            r = rolar(store.atributos["atletismo"] + sum(v for n, v in bonus_do_teste("atletismo")))
            if sum(r) >= 2 or persistent.modo_historia:
                cb_log("Vocês correm para as bicicletas: %s — {color=#8fd3e8}conseguem escapar!{/color}" % moedas_texto(r))
                cb["resultado"] = "fuga"
            else:
                cb_log("Vocês tentam correr: %s — as sombras fecham o caminho." % moedas_texto(r))
        elif tipo == "pular":
            for i in vivos():
                i["vida"] = 0
            cb_log("{color=#8fd3e8}Modo história:{/color} o grupo vence o embate.")
            cb["resultado"] = "vitoria"

    def combate_libertar():
        """Devolve sombras a si mesmas em vez de destrui-las."""
        cb = store.cb
        alvos = [i for i in vivos() if TIPOS_INIMIGO[i["tipo"]].get("libertavel")]
        if not alvos:
            cb_log("Não há ninguém para libertar: Umbra não é gente. Nunca foi.")
            return
        melhor = "religiao" if store.atributos["religiao"] >= store.atributos["humanas"] else "humanas"
        dados = store.atributos[melhor] + sum(v for n, v in bonus_do_teste(melhor))
        if colegas_de_pe():
            dados += 1
        r = rolar(max(1, dados))
        s = sum(r)
        libertas = min(len(alvos), max(0, s - 1))
        if persistent.modo_historia:
            libertas = max(libertas, min(len(alvos), 2))
        if libertas == 0:
            cb_log("Você chama as sombras pelo nome de gente: %s — nenhuma escuta ainda." % moedas_texto(r))
            return
        for i in alvos[:libertas]:
            i["libertado"] = True
            i["vida"] = 0
        store.sombras_libertadas += libertas
        curar_grupo(libertas)
        som("sucesso")
        cb_log("Você chama as sombras pelo nome de gente: %s — {color=#8fa7ff}%d %s e toca o grupo: todos recuperam %d de vida.{/color}" % (
            moedas_texto(r), libertas, "se liberta" if libertas == 1 else "se libertam", libertas))

    def combate_item(item):
        cb = store.cb
        if item == "pedra_azul":
            gastar("pedra_azul")
            cb["etereo_anulado"] = True
            ganhar_sanidade(2, avisar=False)
            texto = "A pedra azul estala na sua mão e esfria o ar: {color=#8fd3e8}as sombras ficam sólidas{/color} até o fim da luta."
            chefe = umbra_viva()
            if chefe:
                chefe["atordoado"] = 1
                texto += " Umbra recua, cega por um instante."
            cb_log(texto)
        elif item == "mini_amp":
            if cb["usou_amp"]:
                cb_log("O mini amp só chia baixinho: a pilha não aguenta outra dessas agora.")
                return
            cb["usou_amp"] = True
            som("estatica")
            afetados = [i for i in vivos() if i["tipo"] != "umbra"]
            for i in afetados:
                i["atordoado"] = 1
            if afetados:
                cb_log("Você gira o volume até o fim. O chiado rasga o ar e {color=#8fd3e8}os inimigos se contorcem, atordoados.{/color}")
            else:
                cb_log("O chiado rasga o ar, mas Umbra só inclina a cabeça, curiosa.")
        elif item == "colete":
            if cb["usou_colete"]:
                cb_log("O colete já está vazio.")
                return
            cb["usou_colete"] = True
            som("explosao")
            partes = []
            for i in vivos():
                partes.append("%s: %s" % (i["nome"], aplicar_dano(i, 3, True)))
            cb_log("Os rojões do colete estouram em cadeia, clarão atrás de clarão! " + " ".join(partes))
        else:
            texto = usar_item(item)
            cb_log(texto or "Você procura na mochila, mas não acha nada.")

    ## ---------------------------------------------------- acoes: grupo ---
    def combate_colegas():
        cb = store.cb
        prontos = [p for p in colegas_de_pe() if p not in cb["colegas_atordoados"]]
        cb["colegas_atordoados"] = []
        if not prontos or not vivos():
            return
        candidatos = vivos()
        if cb["postura"] == "libertar":
            ## Ninguem fere quem ainda pode ser libertado.
            candidatos = [i for i in vivos() if not TIPOS_INIMIGO[i["tipo"]].get("libertavel")]
            if not candidatos:
                cb_log("%s %s as sombras sem ferir ninguém." % (
                    lista_nomes(prontos), "segura" if len(prontos) == 1 else "seguram"))
                return
        dados = 2 * len(prontos)
        if "cam" in prontos and store.campista_tem_arco:
            dados += 1
        alvo = min(candidatos, key=lambda i: (i["vida"] + i["escudo"], i["nome"]))
        r = rolar(dados)
        s = sum(r)
        verbo = "ataca" if len(prontos) == 1 else "atacam juntos"
        if s == 0:
            cb_log("%s %s: %s — ninguém acerta." % (lista_nomes(prontos), verbo, moedas_texto(r)))
        else:
            cb_log("%s %s %s: %s — %s" % (lista_nomes(prontos), verbo, alvo["nome"],
                                        moedas_texto(r), aplicar_dano(alvo, s)))

    ## ------------------------------------------------- acoes: inimigos ---
    def garras(inimigo, dados, tabela, verbo="rasga"):
        """tabela: {sucessos: (normal, letal)}; usa o maior limiar atingido."""
        alvo = escolher_alvo()
        r = rolar(dados)
        s = sum(r)
        normal, letal = 0, 0
        for limite in sorted(tabela):
            if s >= limite:
                normal, letal = tabela[limite]
        if normal == 0 and letal == 0:
            cb_log("%s avança sobre %s: %s — erra." % (inimigo["nome"], nome_alvo(alvo), moedas_texto(r)))
        else:
            som("impacto")
            cb_log("%s %s %s: %s — %s" % (inimigo["nome"], verbo, nome_alvo(alvo), moedas_texto(r),
                                        ferir_membro(alvo, normal, letal) or "sem efeito."))
        return alvo, s

    def ataque_medo(inimigo):
        cb = store.cb
        som("sussurros")
        if cb["defesa"] >= 2:
            cb_log("%s sussurra o seu nome... mas a sua reza fala mais alto." % inimigo["nome"])
            return
        dados = store.atributos["religiao"] + sum(v for n, v in bonus_do_teste("religiao"))
        r = rolar(max(1, dados))
        s = sum(r)
        if len(r) - s > s:
            inimigo["vida"] = min(inimigo["vida_max"] + 4, inimigo["vida"] + 2)
            perder_sanidade(1, avisar=False)
            cb_log("%s sussurra o seu nome com a voz de alguém que você ama. Você resiste com Religião: %s — {color=#e0584a}o medo vence. A sombra engorda (+2 de vida) e você perde 1 de sanidade.{/color}" % (
                inimigo["nome"], moedas_texto(r)))
        else:
            cb_log("%s sussurra o seu nome com a voz de alguém que você ama. Você resiste com Religião: %s — {color=#8fd3e8}você não escuta.{/color}" % (
                inimigo["nome"], moedas_texto(r)))

    def bastoes(inimigo):
        """Bastoes de pedra vermelha dos fanaticos (regra do roteiro)."""
        cb = store.cb
        alvo = escolher_alvo()
        r = rolar(6)
        s = sum(r)
        stun = inimigo["stun_pronto"]
        inimigo["stun_pronto"] = False
        normal, letal = 0, 0
        if s >= 6:
            stun, letal = True, 1
        elif s == 5:
            stun = True
        elif s == 4:
            letal = 1
        elif s == 3:
            normal = 2
        elif s == 2:
            normal = 1
        elif s == 1:
            inimigo["stun_pronto"] = True
        texto = "%s descem os bastões de pedra vermelha sobre %s: %s — " % (
            inimigo["nome"], nome_alvo(alvo), moedas_texto(r))
        if s <= 1 and not stun:
            texto += "o golpe passa no vazio" + (", mas as pedras começam a brilhar." if s == 1 else ".")
            cb_log(texto)
            return
        som("impacto")
        texto += ferir_membro(alvo, normal, letal) or "o golpe só assusta."
        if stun:
            if alvo == store.protagonista:
                cb["jogador_atordoado"] = 1
                texto += " {color=#e0584a}A luz vermelha te cega: você perde a próxima ação.{/color}"
            elif alvo not in cb["colegas_atordoados"]:
                cb["colegas_atordoados"].append(alvo)
                texto += " {color=#e0584a}%s fica zonzo e perde a vez.{/color}" % nome_de(alvo)
        cb_log(texto)

    def turno_umbra(chefe):
        cb = store.cb
        fase = fase_umbra()
        if (fase == 1 and cb["rodada"] % 2 == 1) or cb["furia"]:
            som("vento")
            partes = []
            for p in [store.protagonista] + colegas_de_pe():
                s = sum(rolar(3))
                if s == 3:
                    t = ferir_membro(p, 1, 0)
                    if t:
                        partes.append(t)
            cb_log("Umbra sopra o vento do lago sobre todos. " + (" ".join(partes) if partes
                else "O grupo se agarra ao que pode e ninguém cai."))
        if fase >= 2 or cb["furia"]:
            garras(chefe, 5, {3: (1, 0), 4: (2, 0), 5: (0, 1)}, "crava as garras em")
        if fase == 2:
            presentes = [i for i in vivos() if i["tipo"] == "sombra"]
            if cb["rodada"] % 2 == 0 and len(presentes) < 3 and cb["invocadas"] < 6:
                for n in range(2):
                    cb["invocadas"] += 1
                    nova = novo_inimigo("sombra", cb["invocadas"], 99)
                    cb["inimigos"].append(nova)
                som("sussurros")
                cb_log("Umbra abre os braços e {color=#e0584a}duas sombras sobem da água{/color}: gente da cidade, de olhos vazios.")
            presentes = [i for i in vivos() if i["tipo"] == "sombra"]
            if presentes and chefe["vida"] < chefe["vida_max"]:
                ganho = min(len(presentes), chefe["vida_max"] - chefe["vida"])
                chefe["vida"] += ganho
                cb_log("Umbra bebe das sombras que a cercam e recupera %d de vida. Tire-as dela!" % ganho)

    def fase_umbra():
        chefe = umbra_viva()
        if not chefe:
            return 0
        if chefe["vida"] > 36:
            return 1
        if chefe["vida"] > 20:
            return 2
        return 3

    def combate_inimigos():
        cb = store.cb
        atacantes = vivos()[:cb["frente"]]
        for inimigo in atacantes:
            if vida() <= 0:
                break
            if inimigo["atordoado"] > 0:
                inimigo["atordoado"] -= 1
                cb_log("%s cambaleia, sem conseguir atacar." % inimigo["nome"])
                continue
            tipo = inimigo["tipo"]
            if tipo in ("sussurrador", "vigia"):
                if renpy.random.random() < 0.3:
                    ataque_medo(inimigo)
                else:
                    garras(inimigo, 5, {2: (1, 0), 3: (2, 0), 4: (0, 1)})
            elif tipo == "sombra":
                garras(inimigo, 4, {2: (1, 0), 3: (2, 0), 4: (0, 1)})
            elif tipo == "sacristao":
                garras(inimigo, 5, {2: (1, 0), 3: (2, 0), 4: (0, 1)}, "acerta o bastão em")
            elif tipo == "fanaticos":
                bastoes(inimigo)
                if vida() > 0 and inimigo["vida"] > 10:
                    bastoes(inimigo)
            elif tipo == "umbra":
                turno_umbra(inimigo)
        ## Fim da rodada.
        cb["defesa"] = 0
        if store.sanidade <= 0 and vida() > 0:
            store.sanidade = 3
            cb["jogador_atordoado"] = 1
            cb_log("{color=#e0584a}O pânico toma conta: você congela e perde a próxima ação.{/color} (A sanidade volta a 3.)")
        cb["rodada"] += 1

    def combate_checar():
        """Atualiza cb['resultado'] se a luta acabou."""
        cb = store.cb
        if cb["resultado"]:
            return
        if vida() <= 0:
            cb["resultado"] = "derrota"
        elif cb["id"] == "umbra":
            if not umbra_viva():
                cb["resultado"] = "vitoria"
        elif not vivos():
            cb["resultado"] = "vitoria"

    def hora_do_feitico():
        cb = store.cb
        return cb["id"] == "umbra" and not cb["feitico_tentado"] and fase_umbra() == 3

    def autoteste_acao():
        """Escolhe uma acao valida ao acaso (somente no teste automatico)."""
        cb = store.cb
        import os
        if os.environ.get("TDH_ESTRATEGIA") == "boa":
            if cb["pode_libertar"] and [i for i in vivos() if i["tipo"] == "sombra"]:
                return ("libertar",)
            if cb["rodada"] > 40:
                return ("pular",)
            alvo = min(indices_vivos(), key=lambda n: cb["inimigos"][n]["vida"])
            return ("atacar", alvo)
        opcoes = [("atacar", n) for n in indices_vivos()] * 3
        opcoes.append(("rezar",))
        if cb["pode_libertar"] and [i for i in vivos() if i["tipo"] == "sombra"]:
            opcoes.extend([("libertar",)] * 4)
        if cb["pode_fugir"] and renpy.random.random() < 0.08:
            opcoes.append(("fugir",))
        for item in itens_de_combate():
            opcoes.append(("item", item))
        if cb["rodada"] > 40 or store.cb_tentativas >= 2:
            return ("pular",)
        return renpy.random.choice(opcoes)


default cb = None
default cb_backup = None
default campista_tem_arco = False

## ------------------------------------------------------------- fluxo ------

label combate(encontro):
    $ cb_tentativas = 0
    $ combate_iniciar(encontro)
    $ limpar_palco()
    $ musica(cb["musica"])
    show screen combate_hud
    with dissolve
    $ linha_combate = "{b}EMBATE: %s{/b}\n{size=-6}%s{/size}" % (cb["titulo"], cb["dica"])
    "[linha_combate]"

label combate_turno:
    $ combate_checar()
    if cb["resultado"]:
        jump combate_fim

    ## O feitico de contencao interrompe a luta quando Umbra enfraquece.
    if hora_do_feitico():
        $ cb["feitico_tentado"] = True
        call feitico_contencao
        if feitico_completo:
            $ cb["resultado"] = "vitoria"
            jump combate_fim
        $ cb["furia"] = True

    if cb["jogador_atordoado"] > 0:
        $ cb["jogador_atordoado"] -= 1
        "Você ainda está zonzo. O grupo luta sem você por um instante."
    else:
        call screen combate_acoes
        $ combate_jogador(_return)
        call combate_narrar

    $ combate_checar()
    if cb["resultado"]:
        jump combate_fim

    $ combate_colegas()
    call combate_narrar
    $ combate_checar()
    if cb["resultado"]:
        jump combate_fim

    $ combate_inimigos()
    call combate_narrar
    jump combate_turno

label combate_narrar:
    while cb["log"]:
        $ linha_combate = cb["log"].pop(0)
        "[linha_combate]"
    return

label combate_fim:
    if cb["resultado"] == "derrota":
        $ musica(None)
        $ som("coracao")
        call screen derrota(cb["id"] == "umbra")
        if _return == "aceitar":
            $ derrotas_registro.append(cb["id"] + "(aceitou)")
            hide screen combate_hud
            $ aceitou_escuridao = True
            return "derrota"
        ## Tentar de novo: volta ao inicio da luta, sem perder progresso.
        $ derrotas_registro.append(cb["id"])
        $ combate_restaurar()
        $ encontro_atual = cb["id"]
        $ cb_tentativas += 1
        jump combate_reinicio

    hide screen combate_hud
    with dissolve
    return cb["resultado"]

label combate_reinicio:
    $ combate_iniciar(encontro_atual)
    $ musica(cb["musica"])
    "De novo. Desta vez, de olhos abertos."
    jump combate_turno

default linha_combate = ""
default encontro_atual = ""
default cb_tentativas = 0
default derrotas_registro = []

## ------------------------------------------------- feitico de contencao ---
## Quatro versos em latim; o grupo precisa recita-los na ordem certa usando
## as pistas reunidas (diario, pagina, loja de discos, filme).

init -9 python:

    VERSOS = [
        ("unus", "Unus multorum, tot mortes.", "Um dentre muitos, tantas mortes."),
        ("sivis", "Si vis adsequi inferno, exi lucem.", "Se queres alcançar o inferno, abandona a luz."),
        ("urere", "Urere, urere, dea, projice aquam tuam.", "Queima, queima, deusa, lança tua água."),
        ("pace", "Ut illa in pace.", "Que ela descanse em paz."),
    ]
    ORDEM_CERTA = ["unus", "sivis", "urere", "pace"]

    def tentativas_feitico():
        return 1 + (1 if store.diagrama_montado else 0) + (1 if tem("pedra_azul") else 0)

    def pistas_do_feitico():
        """Frases de pista que o jogador realmente reuniu."""
        lista = ["Diário do fundador: \"Primeiro nomeia-se a dívida: unus multorum, tot mortes.\""]
        if store.tem_pagina:
            lista.append("Página rasgada: \"...e só depois de abandonada a luz é que o fogo responde.\"")
        if store.ouviu_disco:
            lista.append("Loja de discos: a voz da diretora repetia \"urere, urere, dea\" e contava: \"o terceiro, o terceiro\".")
        if store.viu_filme_umbra:
            lista.append("O filme: a heroína fecha o rito com as últimas palavras, \"ut illa in pace\".")
        if store.diagrama_montado:
            lista.append("Diagrama da Henry: o ressonador segura um verso errado no ar. Uma tentativa a mais.")
        if tem("pedra_azul"):
            lista.append("Pedra azul: esfria um erro antes que ele se espalhe. Uma tentativa a mais.")
        return lista

    def embaralhar_versos():
        ordem = [v[0] for v in VERSOS]
        renpy.random.shuffle(ordem)
        if ordem == ORDEM_CERTA:
            ordem.reverse()
        return ordem

    def autoteste_feitico():
        import os
        ordem = list(ORDEM_CERTA)
        if os.environ.get("TDH_ESTRATEGIA") == "boa":
            return ordem
        if not (store.viu_filme_umbra or store.ouviu_disco or store.tem_pagina):
            renpy.random.shuffle(ordem)
        elif renpy.random.random() < 0.25:
            ordem[1], ordem[2] = ordem[2], ordem[1]
        return ordem


default feitico_restantes = 1

label feitico_contencao:
    $ feitico_restantes = tentativas_feitico()
    $ musica("sonho")
    "Umbra vacila. A coisa que brilha dentro dela pisca, como vela em corrente de ar."
    "É agora. O diário do fundador abre sozinho na página certa, e as quatro frases que perseguiram vocês a semana inteira estão ali, fora de ordem."

label feitico_tentativa:
    call screen feitico(embaralhar_versos(), feitico_restantes)
    $ recitado = _return
    if recitado == ORDEM_CERTA:
        $ feitico_completo = True
        $ som("sino")
        with piscar_branco
        "As quatro frases saem na ordem em que a cidade as sofreu. A dívida. A porta. O fogo. A paz."
        "O lago responde com um som de sino debaixo d'água."
        return

    $ feitico_restantes -= 1
    $ som("grito")
    with vpunch
    if feitico_restantes > 0:
        if tem("pedra_azul"):
            $ gastar("pedra_azul")
            "O verso errado estala no ar... e a pedra azul o engole, rachando ao meio. Ainda dá para tentar."
        else:
            "O ressonador da Henry segura o verso errado no ar, zumbindo, e o devolve em silêncio. Mais uma chance."
        jump feitico_tentativa

    $ feitico_completo = False
    $ musica("umbra")
    "A ordem estava errada. As palavras caem na água como pedras, e a coisa dentro de Umbra volta a brilhar, firme."
    umbra "{i}Vocês leram a minha fome em voz alta... e erraram a conta.{/i}"
    return

default recitado = []

screen feitico(ordem, restantes):
    modal True
    zorder 60
    default escolhidos = []

    add Solid("#05070ddd")

    hbox:
        xalign 0.5
        yalign 0.5
        spacing 30

        frame:
            style "painel"
            xsize 1000
            padding (44, 30, 44, 32)
            vbox:
                spacing 10
                text "Feitiço de contenção" style "painel_titulo"
                text ("Recite os quatro versos na ordem certa. Tentativas: %d" % restantes) style "painel_sub"

                for vid in ordem:
                    $ verso = [v for v in VERSOS if v[0] == vid][0]
                    textbutton ("%s\n{size=-8}{color=#91aac6}%s{/color}{/size}" % (verso[1], verso[2])):
                        style "bt_verso"
                        sensitive (vid not in escolhidos)
                        action SetScreenVariable("escolhidos", escolhidos + [vid])

                text "Ordem recitada:" style "painel_sub"
                for n in range(4):
                    if n < len(escolhidos):
                        $ verso = [v for v in VERSOS if v[0] == escolhidos[n]][0]
                        text ("%d. %s" % (n + 1, verso[1])) style "painel_sub" size 24 color "#fac371"
                    else:
                        text ("%d. ..." % (n + 1)) style "painel_sub" size 24 color "#55617a"

                hbox:
                    spacing 20
                    xalign 0.5
                    textbutton "Limpar":
                        style "bt_pequeno"
                        action SetScreenVariable("escolhidos", [])
                    textbutton "Recitar":
                        style "bt_pequeno"
                        sensitive (len(escolhidos) == 4)
                        action Return(escolhidos)

        frame:
            style "painel"
            xsize 700
            padding (40, 30, 40, 32)
            vbox:
                spacing 14
                text "O que vocês sabem" style "painel_titulo"
                for pista in pistas_do_feitico():
                    text pista style "painel_sub"

    if autoteste:
        timer 0.05 action Return(autoteste_feitico())

## ---------------------------------------------------------------- telas ---

transform barra_pisca:
    alpha 1.0
    linear 0.5 alpha 0.55
    linear 0.5 alpha 1.0
    repeat

## Barra de vida de um membro do grupo: verde = vida, vermelho = dano letal.
screen barra_vida(pid, largura=260):
    $ normal, letal = saude[pid]
    $ atual = vida_de(pid)
    fixed:
        xysize (largura, 20)
        add Solid("#0b1020")
        add Solid("#3fae7a", xysize=(int(largura * atual / float(VIDA_MAX)), 20))
        add Solid("#8a1c1c", xysize=(int(largura * letal / float(VIDA_MAX)), 20)) xalign 1.0

screen combate_hud():
    zorder 20

    ## Inimigos no centro da tela.
    $ lista = [i for i in cb["inimigos"] if i["vida"] > 0 and not i["libertado"]]
    $ muitos = len(lista) > 3
    if lista:
        hbox:
            xpos 560
            ypos (70 if muitos else 110)
            spacing (10 if muitos else 40)
            box_wrap True
            xmaximum 1320
            for i in lista:
                $ chefe = (i["tipo"] == "umbra")
                vbox:
                    spacing 6
                    if not chefe:
                        fixed:
                            xysize ((222, 240) if muitos else (330, 528))
                            add i["imagem"]:
                                at tremula
                                zoom (0.25 if muitos else 0.55)
                                xalign 0.5
                                yalign 1.0
                    frame:
                        style "cartao"
                        xalign 0.5
                        padding (16, 8, 16, 10)
                        vbox:
                            spacing 4
                            text i["nome"] style "painel_sub" size (22 if muitos else 26) color "#fdf5cc" xalign 0.5
                            fixed:
                                xysize ((190, 14) if not chefe else (620, 22))
                                add Solid("#0b1020")
                                add Solid("#c8372d", xysize=(int((190 if not chefe else 620) * i["vida"] / float(max(i["vida_max"], i["vida"]))), (14 if not chefe else 22)))
                            hbox:
                                xalign 0.5
                                spacing 10
                                text ("%d/%d" % (i["vida"], i["vida_max"])) style "painel_sub" size 20
                                if i["escudo"] > 0:
                                    text ("escudo %d" % i["escudo"]) style "painel_sub" size 20 color "#f3c26b"
                                if i["atordoado"] > 0:
                                    text "atordoado" style "painel_sub" size 20 color "#8fd3e8"

    ## O grupo, no canto superior esquerdo.
    frame:
        style "painel"
        xpos 30
        ypos 100
        padding (26, 20, 26, 22)
        vbox:
            spacing 10
            text ("Rodada %d" % cb["rodada"]) style "painel_sub" color "#fac371"
            for pid in [protagonista] + companheiros():
                hbox:
                    spacing 12
                    text nome_de(pid) style "painel_sub" size 24 min_width 150 color ("#fdf5cc" if pid == protagonista else "#91aac6")
                    use barra_vida(pid, 220)
                    text ("%d" % vida_de(pid)) style "painel_sub" size 22 min_width 30
            hbox:
                spacing 12
                text "Sanidade" style "painel_sub" size 24 min_width 150
                fixed:
                    xysize (220, 20)
                    add Solid("#0b1020")
                    add Solid("#6a7fd6", xysize=(int(220 * sanidade / float(SANIDADE_MAX)), 20))
                text ("%d" % sanidade) style "painel_sub" size 22 min_width 30
            if combate_libertadas_visivel():
                text ("Sombras libertadas: %d" % sombras_libertadas) style "painel_sub" size 22 color "#8fa7ff"

init -9 python:
    def combate_libertadas_visivel():
        return bool(store.cb and store.cb["pode_libertar"])

screen combate_acoes():
    zorder 30
    default modo = "raiz"
    $ alvos = indices_vivos()
    $ dados, extra, bento, arma = dados_de_ataque()

    frame:
        style "painel"
        xalign 0.5
        yalign 0.97
        xsize 1500
        padding (40, 26, 40, 30)

        vbox:
            spacing 14
            xfill True

            if modo == "raiz":
                text ("Sua vez. Arma: %s (%d dados%s)" % (arma, dados, ", fere sombras" if bento else "")) style "painel_sub" xalign 0.5
                hbox:
                    xalign 0.5
                    spacing 16
                    textbutton "Atacar":
                        style "bt_acao"
                        action (Return(("atacar", alvos[0])) if len(alvos) == 1 else SetScreenVariable("modo", "alvo"))
                    if cb["pode_libertar"]:
                        textbutton "Libertar":
                            style "bt_acao"
                            sensitive bool([i for i in vivos() if i["tipo"] == "sombra"])
                            action Return(("libertar",))
                    textbutton "Item":
                        style "bt_acao"
                        sensitive bool(itens_de_combate())
                        action SetScreenVariable("modo", "item")
                    textbutton "Resistir / Rezar":
                        style "bt_acao"
                        action Return(("rezar",))
                    if cb["pode_fugir"]:
                        textbutton "Fugir":
                            style "bt_acao"
                            action Return(("fugir",))
                    if persistent.modo_historia:
                        textbutton "Vencer (modo história)":
                            style "bt_acao"
                            action Return(("pular",))

            elif modo == "alvo":
                text "Atacar quem?" style "painel_sub" xalign 0.5
                hbox:
                    xalign 0.5
                    spacing 12
                    box_wrap True
                    for n in alvos:
                        textbutton ("%s (%d)" % (cb["inimigos"][n]["nome"], cb["inimigos"][n]["vida"])):
                            style "bt_acao"
                            action Return(("atacar", n))
                    textbutton "Voltar":
                        style "bt_acao"
                        action SetScreenVariable("modo", "raiz")

            else:
                text "Usar qual item?" style "painel_sub" xalign 0.5
                hbox:
                    xalign 0.5
                    spacing 12
                    box_wrap True
                    for item in itens_de_combate():
                        textbutton ("%s ×%d" % (ITENS[item]["nome"], inventario[item])):
                            style "bt_acao"
                            tooltip ITENS[item]["desc"]
                            action Return(("item", item))
                    textbutton "Voltar":
                        style "bt_acao"
                        action SetScreenVariable("modo", "raiz")
                $ dica_item = GetTooltip()
                if dica_item:
                    text dica_item style "painel_sub" size 24 xalign 0.5

    if autoteste:
        timer 0.05 action Return(autoteste_acao())

## "Acorde, sonhador..." — derrota nunca apaga o progresso.
screen derrota(contra_umbra=False):
    modal True
    zorder 70
    add Solid("#000000")
    vbox:
        xalign 0.5
        yalign 0.45
        spacing 40
        text "Acorde, sonhador..." style "painel_titulo" size 84 color "#e0584a" xalign 0.5 at surge_depois(0.4)
        text "Você caiu. Mas isto ainda pode ter sido só um sonho ruim." style "painel_texto" xalign 0.5 at surge_depois(1.0)
        vbox:
            at surge_depois(1.6)
            xalign 0.5
            spacing 16
            textbutton "Tentar de novo (recomeça a luta)":
                style "bt"
                xalign 0.5
                action Return("tentar")
            if contra_umbra:
                textbutton "Deixar a escuridão vencer":
                    style "bt"
                    xalign 0.5
                    action Return("aceitar")

    if autoteste:
        timer 0.05 action Return("aceitar" if (contra_umbra and renpy.random.random() < 0.5) else "tentar")
