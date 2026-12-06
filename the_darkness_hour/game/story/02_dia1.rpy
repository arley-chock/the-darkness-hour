## 02_dia1.rpy
## Dia 1 — A luz na diretoria.

label dia1:
    $ capitulo = "dia1"
    $ dia_titulo = "Dia 1"
    call capitulo("Dia 1", "A luz na diretoria")

    $ onde("Caminho da escola", "07:35")
    camera at tom_nublado
    scene bg rua dia
    with lento
    $ musica("manha")
    $ som("bicicleta")
    "A caminho da escola, as figuras de sempre: colegas de bicicleta, o leiteiro, a senhora Abernathy regando as hortênsias como se nada tivesse acontecido nesta cidade."
    "O céu nublado deixa passar um sol tímido. Faz frio para setembro."
    "Na esquina da Elm Street, a Capela Romana nova está com as portas fechadas, como sempre. Alguém pendurou um estandarte vermelho na janela de cima."
    "Você não lembra de ter visto aquilo ontem."

    ## ------------------------------------------------- aula de religiao ---
    $ onde("Sala 7 — Religião", "09:10")
    scene bg sala_aula dia
    with tr_portas
    show frente carteira dia zorder 5
    $ musica("escola")
    "A aula de religião costuma ser a hora da soneca. Hoje, não."
    "Na frente do quadro está uma mulher alta, de sobretudo comprido e cabelo grisalho preso de qualquer jeito, olhando a turma como quem conta soldados."
    macbel neutro "Bom dia. Sou a Reverenda Margaret Bel, da paróquia luterana. Podem me chamar de Mac Bel. Todo mundo chama."
    macbel neutro "O professor Dawson me cedeu a aula de hoje. O tema é: quem foi Martinho Lutero?"
    esp neutro "{i}(Ótimo. Uma hora de Lutero.){/i}"
    macbel sorriso "Lutero era um monge que pregou noventa e cinco teses numa porta de igreja. Noventa e cinco motivos para desconfiar de quem vende salvação."
    macbel neutro "Ele dizia que uma igreja que cobra para tirar sua alma do fogo não está combatendo o fogo. Está alimentando."
    "Ela anda entre as carteiras. As botas fazem um barulho de quartel no chão de madeira."
    macbel bravo "E eu digo a mesma coisa sobre certas portas desta cidade."
    zom surpreso "{i}(Ih. Lá vem.){/i}"
    macbel bravo "A tal Capela Romana da Elm Street. Chegou faz menos de um ano. Ninguém sabe quem paga a reforma. As portas só abrem de madrugada."
    macbel bravo "Aquilo não é igreja. É uma porta. E alguém está batendo do outro lado."
    "A turma ri, nervosa. Um garoto do fundo assobia a música do Além da Imaginação."
    macbel aflito "Riam. Eu ri também, em 1969, quando um sargento me disse que a selva tinha olhos."
    macbel neutro "Eu fui enfermeira de combate no Vietnã. Aprendi lá que nem todo ferimento é no corpo, e que nem tudo que anda no escuro é inimigo do lado de lá."
    macbel neutro "Às vezes é gente da sua própria cidade."
    $ anotar("p_macbel")
    $ anotar("pf_macbel", False)
    "O sinal toca. A turma sai rindo e imitando a voz dela."
    "Mas, na saída, Mac Bel segura a porta um segundo a mais e olha direto para a fileira de vocês cinco."
    macbel aflito "Vocês. Os da detenção."
    macbel neutro "Durmam com a luz acesa esta semana."

    menu:
        "O que você responde?"

        "\"Isso é uma ameaça, Reverenda?\"":
            macbel sorriso "É um conselho de enfermeira. Ameaça é o que vem de lá."
            "Ela aponta com o queixo para a janela. Para o lado do lago."

        "\"Por que a gente?\"":
            macbel aflito "Porque vocês estão com cara de quem já sonhou com ela."
            "Ela vai embora antes que você pergunte \"ela quem\"."

        "Ficar quieto e só assentir.":
            macbel neutro "Bom. Pelo menos um de vocês escuta."

    ## --------------------------------------------------------- detencao ---
    hide frente
    $ limpar_palco()
    $ onde("Sala 12 — Detenção", "16:00")
    scene bg biblioteca tarde
    with tr_mosaico
    $ musica("comedia")
    "Às quatro, de volta à detenção. Hoje ela é na biblioteca, porque a sala 12 está com goteira."
    "Hampton deixou vocês sozinhos com uma pilha de enciclopédias para encapar e foi fazer a ronda."
    "Três horas, cinco pessoas, nenhum adulto. Dá para conversar com quase todo mundo."
    $ conversas_d1 = []

label dia1_conversa:
    if len(conversas_d1) >= 3:
        jump dia1_fim_conversa
    $ restam_d1 = 3 - len(conversas_d1)

    menu:
        "Com quem você conversa? ([restam_d1] conversa(s) antes de o Hamp voltar)"

        "[nome_esp]: o capitão que não pode treinar." if protagonista != "esp" and "esp" not in conversas_d1:
            $ conversas_d1.append("esp")
            esp neutro "Sabe qual é a pior parte do toque de recolher? Não é ficar em casa."
            esp aflito "É que o olheiro da Michigan State vinha me ver no jogo noturno de outubro. Cancelaram. Sem jogo, sem bolsa."
            menu:
                "\"Você vai dar um jeito. Você sempre dá.\"":
                    $ afin("esp", 2)
                    esp sorriso "...É. É, vou sim. Valeu."
                    esp neutro "Se você precisar de alguém para correr na frente, já sabe quem chamar."
                "\"Tem gente morrendo e você preocupado com bolsa?\"":
                    $ afin("esp", -1)
                    esp bravo "Eu sei que tem gente morrendo. Eu estava na caçada, tá? Com o meu pai. Eu vi o lago."
                    esp aflito "...Pensar em basquete é o que me impede de pensar naquilo."
            jump dia1_conversa

        "[nome_cul]: o que leu o livro proibido." if protagonista != "cul" and "cul" not in conversas_d1:
            $ conversas_d1.append("cul")
            cul neutro "Você também sonhou ontem, não foi?"
            cul aflito "Com velas vermelhas. Estandartes. Uma parede."
            "Você sente o estômago gelar."
            menu:
                "Contar a verdade: \"Sonhei. Eu estava escrevendo um I.\"":
                    $ afin("cul", 2)
                    cul surpreso "...Eu também."
                    cul aflito "Do lado de dentro do quarto. Como se fosse a minha mão."
                    cul neutro "Que bom. Quer dizer, que horror. Mas que bom que não sou só eu."
                "Disfarçar: \"Sonhei com prova de química.\"":
                    $ afin("cul", -1)
                    cul neutro "Tá. Tá bom."
                    cul triste "Você segurou o lápis igual a quem tá escrevendo em parede. Mas tá bom."
            jump dia1_conversa

        "[nome_cie]: a que desmontou o som do auditório." if protagonista != "cie" and "cie" not in conversas_d1:
            $ conversas_d1.append("cie")
            cie neutro "Eu gravei a frequência. Quer ouvir?"
            "Ela tira um walkman da mochila. No fone, um zumbido grave... e, por baixo, algo que parece respiração muito lenta."
            menu:
                "\"Isso é incrível. Você pode rastrear de onde vem?\"":
                    $ afin("cie", 2)
                    cie sorriso "Com uma antena direcional e um mapa, sim. Ninguém nunca me pergunta isso."
                    cie neutro "O lago. Eu aposto no lago."
                "\"Isso é só estática, Nora.\"":
                    $ afin("cie", -1)
                    cie bravo "Estática não respira em ciclos de onze segundos."
            jump dia1_conversa

        "[nome_cam]: a que acampou no telhado." if protagonista != "cam" and "cam" not in conversas_d1:
            $ conversas_d1.append("cam")
            cam neutro "Meu tio diz que foram ursos. Na Clarice."
            cam aflito "Mas ele cresceu aqui igual a mim. Os ursos de Harrison ficam do outro lado do lago, depois da serraria. Eles não atravessam a água."
            menu:
                "\"Então não foram ursos.\"":
                    $ afin("cam", 2)
                    cam sorriso "Finalmente alguém que pensa com a cabeça e não com o jornal."
                    cam neutro "Se um dia vocês forem para o lago, me chamem. Eu sei por onde andar sem ser visto."
                "\"Talvez um urso perdido. Acontece.\"":
                    $ afin("cam", -1)
                    cam bravo "Urso não pendura gente em galho."
                    cam aflito "...Desculpa. Eu não devia ter falado assim."
            jump dia1_conversa

        "[nome_zom]: o comediante da detenção." if protagonista != "zom" and "zom" not in conversas_d1:
            $ conversas_d1.append("zom")
            zom rindo "Quer ver minha imitação nova? \"Aquilo não é igreja, é uma PORTA!\""
            zom sorriso "Ela tem uma voz ótima. Muito material."
            menu:
                "Rir junto: \"Faz a do Hamp agora.\"":
                    $ afin("zom", 2)
                    zom rindo "\"Não façam nada que o velho tio Hamp faria.\" Mas o que o Hamp FARIA, gente? Ninguém nunca pergunta!"
                    zom neutro "...Sério, ninguém pergunta. Ele estava lá naquela noite. E ninguém pergunta nada pra ele."
                "\"Isso não tem graça. Ela parecia assustada de verdade.\"":
                    $ afin("zom", -1)
                    zom triste "Eu sei. É por isso que eu faço piada."
                    zom neutro "Se eu parar de rir disso, eu começo a pensar nisso."
            jump dia1_conversa

        "Ficar quieto, encapando enciclopédias.":
            $ conversas_d1 = ["x", "x", "x"]
            "Você encapa a letra M inteira em silêncio. Os outros conversam baixinho entre si."
            jump dia1_conversa

label dia1_fim_conversa:
    $ onde("Harrison High", "19:00")
    $ som("passo")
    hamp neutro "Muito bem, pirralhos. Sete horas. Sumam daqui antes que eu me arrependa."
    $ limpar_palco()

    ## -------------------------------------------------- luz na diretoria ---
    scene bg bicicletario noite
    with tr_lanterna
    $ musica("misterio")
    $ ambiente("noite")
    "Vocês saem um pouco tarde. Já está escuro. Pegam as bicicletas no bicicletário dos fundos."
    "E, quando passam pela fachada, alguém aponta para cima."
    cam surpreso "Gente. A diretoria."
    "A janela do segundo andar está acesa. Atrás da persiana, uma figura parada. Imóvel."
    cie neutro "A diretora Hart sai às cinco. Todo dia. Ela é britânica de pontualidade."
    zom aflito "Então quem é que tá na sala dela às sete?"
    cul neutro "Ou o quê."
    esp neutro "É o Hamp fazendo ronda. Óbvio."
    cam neutro "O Hamp está ali, ó. No portão. Fumando."
    "Todos olham para o portão. Hampton está lá, de costas, a brasa do cigarro acendendo e apagando."
    "Todos olham de volta para a janela. A figura continua lá."
    "E vocês têm quase certeza de que ela inclinou a cabeça. Como quem espera."

    menu:
        "O que você faz?"

        "Ir até a diretoria.":
            $ foi_a_diretoria = True
            esp neutro "Ah, que se dane. Eu vou."
            cie sorriso "Eu vou junto. Quero saber."
            "Um a um, os outros vêm atrás. Ninguém quer ser o que ficou no bicicletário sozinho."
            jump dia1_diretoria

        "Ir para casa. Não é problema seu.":
            $ foi_a_diretoria = False
            jump dia1_casa

label dia1_diretoria:
    $ onde("Harrison High — Diretoria", "19:06")
    $ limpar_palco()
    scene bg corredor noite
    with corte_preto
    $ som("passo")
    "A porta lateral do ginásio nunca tranca direito. Vocês entram e sobem a escada no escuro."
    "O corredor do segundo andar cheira a cera e giz. A luz da diretoria vaza por baixo da porta."
    $ som("interruptor")
    scene bg corredor noite
    with Fade(0.05, 0.2, 0.3)
    "Assim que vocês viram no corredor, a luz se apaga."
    zom aflito "Ah, não. Não, não, não. Isso foi pra gente."
    $ som("macaneta")
    scene bg diretoria noite
    with tr_portas
    "A porta está destrancada. Lá dentro: ninguém."
    "A persiana balança, como se alguém tivesse acabado de passar por ela. A janela está fechada."
    "Troféus dos Hornets na estante. Uma foto de 1971: dois adolescentes sorrindo com uma taça estadual. Uma garota de óculos e um garoto magrelo com o número 4."
    cam neutro "Aquele é o xerife Mike. Novinho."
    cie neutro "E a de óculos é a diretora Hart."
    "Sobre a mesa, perfeitamente centralizada no mata-borrão, há uma carta branca. Fechada com cera vermelha."
    "Sem nome. Sem endereço. Esperando."

    menu:
        "Quem abre a carta?"

        "Você abre.":
            $ abriu_a_carta = True
            $ quem_abriu_carta = protagonista
            "Você estende a mão antes que alguém diga para não fazer isso."

        "Deixar [nome_cie] abrir. Ela já está estendendo a mão." if protagonista != "cie":
            $ quem_abriu_carta = "cie"
            cie neutro "Deixa comigo. Se for pó, eu sei o que fazer."

        "Deixar [nome_cul] abrir. Ele parece... chamado por ela." if protagonista != "cul":
            $ quem_abriu_carta = "cul"
            cul neutro "Ela está olhando para mim. Eu sei que carta não olha. Ela está."

    $ som("pagina")
    "O lacre de cera se quebra com um estalo seco."
    call mostrar_carta("Si vis adsequi inferno,\nexi lucem.")
    zom aflito "Latim? Por que é SEMPRE latim?"
    cul neutro "\"Se queres alcançar o inferno... abandona a luz.\""
    esp surpreso "Como você sabe isso?"
    cul aflito "Eu não sei. Eu simplesmente... sei."
    "O papel começa a esquentar."
    call queimar_carta("Si vis adsequi inferno,\nexi lucem.")
    $ som("chama")
    "A carta se incendeia numa chama azul e fria, sem fumaça, e vira cinzas que não esquentam."
    $ anotar("lat_sivis")
    $ anotar("p_diretoria")
    $ ganhar("cinzas")
    $ nome_carta = nome_de(quem_abriu_carta)
    if quem_abriu_carta == protagonista:
        "A sua mão formiga. Não dói. Mas, por um segundo, você sente cheiro de lago."
    else:
        "[nome_carta] fica olhando a própria mão. Os dedos tremem."

    $ som("passo")
    hamp bravo "{i}Que cheiro é esse? Papel queimado? Fogo?!{/i}"
    "Passos na escada. A lanterna de Hampton varre o corredor."
    zom aflito "É o Hamp. A gente tá morto. Morto de detenção até a formatura."
    "Vocês têm segundos. Como saem dessa?"

    menu:
        "Como vocês escapam?"

        "Sair de fininho pelo corredor, no ritmo dos passos dele. (Atletismo)":
            $ abordagem_fuga = "atletismo"
            call teste("atletismo", titulo="Fuga: sair de fininho")
        "Destravar a janela e descer pela calha. (Tecnologia)":
            $ abordagem_fuga = "tecnologia"
            call teste("tecnologia", titulo="Fuga: destravar a janela")
        "Fingir ser a diretora Hart pela sombra da persiana. (Humanas)":
            $ abordagem_fuga = "humanas"
            call teste("humanas", titulo="Fuga: imitar a diretora")
        "Rezar para o Hamp achar que é coisa da cabeça dele. (Religião)":
            $ abordagem_fuga = "religiao"
            call teste("religiao", titulo="Fuga: rezar")
    $ escapou_do_hamp = _return

    if escapou_do_hamp:
        jump dia1_escapou
    else:
        jump dia1_pegos

label dia1_escapou:
    if abordagem_fuga == "atletismo":
        "Vocês saem em fila, colados à parede, pisando só quando ele pisa. Hampton passa a meio metro, a lanterna varrendo o chão."
        "Ele para. Fareja. Segue em frente."
    elif abordagem_fuga == "tecnologia":
        $ som("macaneta")
        "A trava da janela é velha e emperrada, mas cede com um clique. Um a um, vocês descem pela calha até o telhado do refeitório e dali para o gramado."
    elif abordagem_fuga == "humanas":
        "Você acende o abajur, pega a caneca da diretora e fica de perfil contra a persiana."
        zom rindo "{i}(sussurrando, com sotaque britânico){/i} \"Hampton, querido, sou eu. Esqueci a minha caneca. Pode ir.\""
        hamp neutro "{i}...Desculpe, diretora. Boa noite, diretora.{/i}"
        "E os passos descem a escada."
    else:
        "Vocês se encolhem atrás da mesa. Você fecha os olhos e reza, sem saber direito para quem."
        "A porta se abre. A lanterna passa por cima de vocês. Hampton fica ali parado, respirando alto."
        hamp triste "{i}...É coisa da minha cabeça. É sempre coisa da minha cabeça.{/i}"
        "A porta se fecha."
    $ limpar_palco()
    scene bg bicicletario noite
    with tr_diagonal
    "No bicicletário, vocês riem daquele jeito de quem quase se molhou de medo."
    esp rindo "A gente conseguiu! A gente conseguiu de verdade!"
    cie neutro "A gente conseguiu ver uma carta pegar fogo sozinha. Isso não é uma vitória. É um dado."
    cul aflito "Uma carta com o nosso nome. Ela estava esperando a gente."
    jump dia1_noite

label dia1_pegos:
    $ som("falha")
    hamp bravo "PARADOS!"
    "A lanterna acerta o seu rosto em cheio."
    hamp bravo "Na sala da diretora. Às sete da noite. Com cheiro de fogo."
    hamp aflito "Vocês têm ideia do que eu pensei quando senti esse cheiro? Têm ideia?!"
    "Ele está tremendo. Não é raiva. É outra coisa."
    $ limpar_palco()
    $ onde("Delegacia de Harrison", "20:15")
    scene bg delegacia noite
    with corte_preto
    "Hampton chama a polícia. Meia hora depois vocês estão numa sala da delegacia, sentados num banco comprido, esperando os pais."
    tyler sorriso "Ora, ora. A gangue da biblioteca."
    "O policial do turno da noite se senta na mesa na frente de vocês, balançando o pé."
    tyler rindo "Invasão de propriedade escolar e incêndio de papelada. Quinze anos de cadeia, no mínimo. Cada."
    zom surpreso "Sério?!"
    tyler rindo "Não. Mas a cara de vocês valeu."
    tyler neutro "Me chamo Tyler. O Hamp diz que vocês estavam queimando alguma coisa na diretoria."
    menu:
        "O que você conta para o Tyler?"

        "A verdade: a carta pegou fogo sozinha.":
            tyler surpreso "Sozinha."
            tyler neutro "Fogo azul? Frio? Que não deixa fumaça?"
            "Vocês se entreolham. Ninguém tinha falado em azul."
            tyler sorriso "Palpite. Li num gibi."
            $ tyler_sabe_carta = True
        "Mentir: era um isqueiro, uma brincadeira.":
            tyler neutro "Uhum. Um isqueiro."
            tyler sorriso "Vocês mentem mal. Gosto disso. Gente que mente bem me preocupa."
    tyler neutro "Olha. Eu não vou registrar nada. Mais uma semana de detenção na escola e a gente esquece."
    tyler aflito "Mas me façam um favor: fiquem longe daquela sala à noite. E longe do lago."
    tyler neutro "O Hamp não estava bravo com vocês. Ele estava com medo. Ele é o único nesta cidade com o bom senso de ter medo."
    $ anotar("pf_tyler", False)
    jump dia1_noite

label dia1_casa:
    $ limpar_palco()
    $ onde("Casa", "19:30")
    scene bg rua noite
    with tr_horizonte
    "Você pedala para casa sem olhar para trás. Ouve os outros discutindo atrás de você, e depois os passos deles indo na direção da porta do ginásio."
    "Você fez a coisa sensata. É o que diz para si mesmo a noite toda."
    $ quem_abriu_carta = "cie" if protagonista != "cie" else "cul"
    scene bg quarto noite
    with tr_lanterna
    $ som("telefone")
    "Às nove e meia, o telefone de casa toca."
    if quem_abriu_carta == "cie":
        cie aflito "Sou eu. A gente subiu. Tinha uma carta. Eu abri."
        cie neutro "Estava em latim. Si vis adsequi inferno, exi lucem. E aí ela pegou fogo. Sozinha. Fogo azul, frio."
        cie aflito "O Hamp quase pegou a gente. Eu... eu só queria que alguém que não estava lá soubesse. Caso aconteça alguma coisa."
    else:
        cul aflito "Sou eu. A carta. Eu abri."
        cul neutro "Si vis adsequi inferno, exi lucem. Se queres alcançar o inferno, abandona a luz."
        cul aflito "Ela queimou na minha mão. Fogo frio. E agora a minha mão está com cheiro de lago."
    $ escapou_do_hamp = True
    $ anotar("lat_sivis")
    $ anotar("p_diretoria")
    "Você desliga e fica olhando para o teto."
    "Talvez a coisa sensata não tenha sido tão sensata assim."

label dia1_noite:
    $ limpar_palco()
    $ onde("Casa", "22:00")
    scene bg quarto noite
    with tr_lanterna
    $ som("sino")
    "A sirene do toque de recolher. Dez horas. As luzes da rua apagam uma por uma."

    call boa_noite("Boa noite, sonhador.")

    ## ---------------------------------------------- sonho de quem abriu ---
    $ marcar_sonho(quem_abriu_carta)
    $ nome_carta = nome_de(quem_abriu_carta)
    $ olhos_carta = olhos_de(quem_abriu_carta)
    scene bg doca noite
    with lento
    $ ambiente("lago")
    if quem_abriu_carta == protagonista:
        sonho "Desta vez, você tem uma noite de sono boa. Ou começa assim."
    else:
        sonho "Você dorme. E, de algum jeito que você não entende, você não sonha o seu sonho."
        sonho "Você sonha o sonho de [nome_carta]. Vê tudo [olhos_carta]."
    show ceu_vermelho:
        alpha 0.25
    with piscar_vermelho
    sonho "Primeiro, a chama carmesim da carta. Ela cresce até virar um horizonte inteiro."
    scene bg marina noite
    with lento
    sonho "Então é noite no Budd Lake. Uma noite assombrosa, sem lua."
    sonho "Você está num barco a remo, sentado, no meio da água parada."
    show sombra a as sombra1 at tremula:
        xalign 0.15 yalign 1.0 zoom 0.5
    show sombra b as sombra2 at tremula:
        xalign 0.85 yalign 1.0 zoom 0.5
    with dissolve
    $ som("sussurros")
    sonho "Na margem, sombras de pé. Muitas. Com o tamanho de gente. Com o jeito de andar de gente que você conhece."
    sonho "Elas não chegam perto da água. Só olham para você."
    sonho "E então, de repente, você não está mais no barco."
    scene preto
    with piscar_azul
    $ som("agua")
    sonho "Você está debaixo d'água. Afundando devagar. Os ouvidos estalam."
    sonho "E das profundezas do Budd Lake..."
    show olho_vermelho as olho1:
        xalign 0.46 yalign 0.5 zoom 1.4
    show olho_vermelho as olho2:
        xalign 0.54 yalign 0.5 zoom 1.4
    with lento
    pause 1.0
    sonho "...algo olha de volta."
    $ anotar("p_sonho_barco")

    call acorde("Acorde, sonhador.")
    scene bg quarto dia
    with despertar
    "Você acorda com o gosto de água na boca."
    "Água doce. De lago."
    call bom_dia("Bom dia, Harrison.")
    return

default conversas_d1 = []
default tyler_sabe_carta = False
default restam_d1 = 3
default nome_carta = ""
default olhos_carta = ""
