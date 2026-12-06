## 03_dia2.rpy
## Dia 2 — Um dia de sol. Briga na diretoria, primeiro mapa, Sussurradores
## e o sonho do Cultista.

label dia2:
    $ capitulo = "dia2"
    $ dia_titulo = "Dia 2"
    call capitulo("Dia 2", "Um dia de sol")

    $ onde("Caminho da escola", "07:30")
    camera
    scene bg rua dia
    with lento
    $ musica("calma")
    "A manhã de Harrison está diferente."
    "O dia está... ensolarado?"
    "As nuvens, a neblina de pós-verão que grudava em tudo: foram embora de uma vez. Os pássaros voam. A senhora Abernathy cantarola."
    "É bonito. É bonito de um jeito que dá arrepio, como um sorriso numa foto de velório."
    $ som("bicicleta")
    "Mas você não pode se atrasar. Bicicleta, ladeira, portão."

    ## ---------------------------------------------- discurso da diretora ---
    $ onde("Harrison High — Auditório", "12:00")
    scene bg auditorio dia
    with tr_portas
    $ musica("escola")
    "Ao meio-dia, a escola inteira é chamada ao auditório."
    diretora sorriso "Boa tarde, Harrison High."
    "A diretora Evelyn Hart. Óculos, terninho marrom, a voz de quem nunca precisou de microfone."
    $ anotar("pf_diretora", False)
    diretora neutro "Sei que este ano começou sob uma sombra. Perdemos uma pessoa querida. Muitos de vocês não dormem bem. Eu também não."
    diretora sorriso "Mas hoje eu tenho uma boa notícia. Conversei com o conselho da cidade. A partir da semana que vem, o toque de recolher pode ser estendido. Talvez suspenso."
    "O auditório explode em aplausos. Alguém grita \"BAILE DE OUTONO!\"."
    diretora neutro "Os dias de terror em Harrison terminaram. Eu tenho certeza disso. Eu..."
    $ som("porta_abre")
    "As portas do fundo se abrem com força."
    mike bravo "Diretora Hart. Uma palavrinha. Agora."
    "O xerife Mike Thompson atravessa o corredor central com o chapéu na mão. Hampton vem atrás, sem graça, olhando para o chão."
    diretora bravo "Xerife, eu estou no meio de um—"
    mike bravo "Agora, Evelyn."
    "Os dois a escoltam para fora do palco. O auditório fica em silêncio, depois explode em cochichos."
    zom surpreso "O xerife acabou de prender a diretora no meio do discurso?"
    cie neutro "Ele não prendeu. Escoltou. Tem diferença jurídica."
    cam aflito "Ele parecia com medo."
    cul neutro "Ela também."
    $ limpar_palco()

    menu:
        "Os alunos são liberados para o almoço. E você?"

        "Espiar a conversa na diretoria.":
            $ espiou_diretor = True
            jump dia2_espiar
        "Seguir o dia normalmente e aproveitar a tarde para treinar.":
            jump dia2_treinar

label dia2_espiar:
    $ onde("Harrison High — Diretoria", "12:15")
    scene bg corredor dia
    with tr_diagonal
    $ musica("misterio")
    "O duto de ventilação do almoxarifado dá direto na diretoria. [S_cam] descobriu isso no primeiro ano, fugindo de uma prova."
    "Vocês se espremem entre caixas de giz e esfregões. Hampton passa no corredor: saiu para fazer a guarda do portão. Lá dentro, ficam só os dois."
    scene bg diretoria dia
    with corte_preto
    "A conversa é bem \"amigável\"."
    mike bravo "Suspender o toque de recolher? Você ficou louca? Tem um maníaco solto nesta cidade!"
    diretora bravo "Não fale comigo nesse tom no meu escritório, Michael."
    mike bravo "Eu não vou deixar essas crianças correrem risco porque você quer fazer bonito para o conselho!"
    $ som("livro")
    with vpunch
    "Um baque. Livros no chão. Mike derrubou a pilha da mesa."
    diretora bravo "Que tenham piedade de você, porque eu não terei. Você vem ao meu trabalho e me trata desta maneira?"
    diretora triste "Eu sei o que você está fazendo, Michael. Eu sei por que você está com medo de verdade."
    diretora neutro "Conhece-te a ti mesmo."
    mike bravo "Cale a boca!"
    $ som("impacto")
    with vpunch
    "Algo de metal cai e rola. Um troféu. Depois outro."
    diretora bravo "BASTA! RETIRE-SE IMEDIATAMENTE!"
    "Silêncio. Uma respiração pesada. Passos."
    "A porta se abre e o xerife sai para o corredor, ajeitando o chapéu."
    "Ele para bem na frente da grade do duto. Sem olhar para baixo."
    mike neutro "Crianças, não sejam que nem esta idiota."
    "E dá uma piscadela. Para a grade. Para vocês."
    "Depois vai embora assobiando."
    $ limpar_palco()
    zom aflito "Ele sabia. Ele sabia o tempo todo que a gente estava aqui."
    esp neutro "Ele piscou. Isso é bom, não é? Piscar é bom?"
    cie neutro "\"Conhece-te a ti mesmo.\" Nosce te ipsum. É a inscrição do templo de Delfos."
    cul aflito "Ela não estava dando conselho. Estava acusando."
    $ anotar("p_briga")
    $ anotar("lat_nosce")
    jump dia2_tarde

label dia2_treinar:
    $ onde("Harrison High", "13:00")
    scene bg ginasio dia
    with tr_diagonal
    $ musica("escola")
    "O resto do dia segue normal. Normal demais."
    "Na hora livre da tarde, vocês ficam no ginásio. Cada um com a sua mania."
    menu:
        "Como você passa a tarde?"

        "Treinar arremessos e corrida com [nome_esp]. (+1 Atletismo)":
            $ treinou = "atletismo"
            $ treinar("atletismo")
            $ afin("esp", 1)
            esp sorriso "Mais rápido! Você corre como quem foge de um urso imaginário!"
        "Consertar o placar eletrônico com [nome_cie]. (+1 Tecnologia)":
            $ treinou = "tecnologia"
            $ treinar("tecnologia")
            $ afin("cie", 1)
            cie sorriso "Viu? Solda fria. Todo mal deste mundo é solda fria."
        "Ler os livros velhos da biblioteca com [nome_cul]. (+1 Religião)":
            $ treinou = "religiao"
            $ treinar("religiao")
            $ afin("cul", 1)
            cul neutro "Escuta essa: \"o que se oferece ao lago, o lago devolve em dobro\". De um almanaque de 1890."
        "Treinar nós e primeiros socorros com [nome_cam]. (+1 Sobrevivência)":
            $ treinou = "sobrevivencia"
            $ treinar("sobrevivencia")
            $ afin("cam", 1)
            cam sorriso "Nó de escota, nó de correr, torniquete. Se um dia eu cair, você sabe o que fazer."
        "Ensaiar um número de comédia com [nome_zom]. (+1 Humanas)":
            $ treinou = "humanas"
            $ treinar("humanas")
            $ afin("zom", 1)
            zom rindo "Timing! A piada é dez por cento texto e noventa por cento a pausa..."
    $ limpar_palco()
    "Pela janela do ginásio, você vê o xerife Mike sair da escola a passos largos, batendo a porta da viatura."
    "E, lá em cima, na janela da diretoria, a diretora Hart olhando para ele. Ela está com a mão no peito."
    jump dia2_tarde

label dia2_tarde:
    $ limpar_palco()
    ## ------------------------------------------------- o amuleto de Mac Bel
    $ onde("Harrison High — Saída", "15:30")
    scene bg escola tarde
    with tr_horizonte
    $ musica("misterio")
    "Na saída, alguém está esperando no portão, encostada no muro. Sobretudo comprido."
    macbel neutro "Vocês. Venham cá."
    macbel aflito "Ontem à noite a luz da diretoria acendeu. Eu moro aqui na frente. Eu vi."
    macbel neutro "Vocês a viram, não é? A carta. O fogo frio."
    "Ninguém responde. Não precisa."
    macbel triste "Eu vi esse fogo uma vez. Em 1970, numa aldeia perto de Khe Sanh. Os moradores pagavam um tributo ao rio, todo ano, para não serem levados por ele."
    macbel neutro "E tem gente nesta cidade fazendo a mesma conta. Com o lago."
    "Ela tira do pescoço um cordão. Na ponta, um medalhão de latão: um círculo cortado por uma linha sinuosa."
    macbel neutro "Trouxe de lá. Uma enfermeira aprende cedo que nem todo ferimento é no corpo. Isto protege a cabeça. Dos sonhos, principalmente."
    macbel aflito "Usem. Revezem, se precisar. E não vão ao lago."
    $ ganhar("amuleto")
    $ anotar("p_amuleto")
    macbel neutro "Ah, e mais uma coisa. Se o Padre Luiz oferecer alguma coisa a vocês... água benta, uma bênção, um biscoito, qualquer coisa..."
    macbel bravo "Recusem."
    $ limpar_palco()

    ## ------------------------------------------------------- detencao ---
    $ onde("Sala 12 — Detenção", "16:00")
    scene bg sala_aula tarde
    with tr_mosaico
    show frente carteira tarde zorder 5
    $ musica("comedia")
    "Detenção. Hora de conversar."
    zom neutro "Recapitulando: carta em latim, fogo azul, xerife bravo, diretora acusando o xerife, freira-soldado dando colar mágico."
    cam neutro "Reverenda. Ela é luterana."
    zom rindo "Reverenda-soldado. Desculpa."
    esp neutro "E o que a gente faz com isso?"
    menu:
        "O que você propõe?"

        "\"A gente investiga. Juntos.\"":
            esp sorriso "Juntos. Tá. Eu topo."
            cie sorriso "Finalmente alguém falou o óbvio."
            $ afin("esp", 1)
            $ afin("cie", 1)
        "\"A gente toma cuidado e fica de olho.\"":
            cam neutro "Sensato. Olho aberto, ouvido atento."
            cul neutro "Eu não consigo fechar o olho, de qualquer jeito."
            $ afin("cam", 1)
            $ afin("cul", 1)
        "\"A gente conta tudo para o Hamp.\"":
            zom surpreso "Pro Hamp? O Hamp que chora quando sente cheiro de papel queimado?"
            zom neutro "...Na verdade, faz sentido. Ele estava lá. Ele sabe de alguma coisa."
            $ afin("zom", 1)
    hide frente

    $ som("porta_abre")
    coordenador "Dezessete horas. Saiam mais cedo, vai. Hoje eu estou de bom humor."
    coordenador "E vocês ficaram até tarde ontem, né mesmo?"
    "Ele dá uma piscadela. Hoje todo mundo pisca para vocês."
    $ limpar_palco()

    ## ------------------------------------------------------- mapa ------
    $ onde("Harrison", "17:00")
    $ visitas_dia2 = []
    $ blocos_dia2 = 2
    "Vocês estão livres para rodar por Harrison até escurecer."
    "Duas paradas, no máximo. Depois tem que passar na escola: o [nome_esp] prometeu devolver as bolas que pegou emprestado \"para práticas independentes\"."

label dia2_mapa:
    $ musica("passeio")
    call screen mapa(["videolocadora", "fliperama", "doca", "lanchonete", "escola"], visitas_dia2, blocos_dia2, ultimo="escola", titulo="Harrison — fim de tarde")
    $ destino = _return
    $ visitas_dia2.append(destino)
    if destino == "escola":
        jump dia2_escola
    $ blocos_dia2 -= 1
    $ avancar_relogio(25)
    call expression "dia2_" + destino
    jump dia2_mapa

label dia2_videolocadora:
    $ onde("Videolocadora Rewind", relogio)
    scene bg videolocadora tarde
    with tr_portas
    "A Rewind tem cheiro de plástico quente e pipoca de micro-ondas. Um pôster gigante na vitrine: {i}A NIGHTMARE AFTER OPERA{/i}, a maratona de sábado na TV a cabo."
    zom rindo "É hoje a maratona! Jovens de Shoreditch com poderes místicos, cantando ópera no escuro. É horrível. É perfeito."
    esp sorriso "Lá em casa. Meus pais deixam, se for antes das dez. Pizza por minha conta."
    "Na caixa de devolução, alguém deixou uma fita sem capa. Dentro do estojo, uma moeda pesada, de ouro fosco, com um rosto de imperador gasto."
    cie surpreso "Isso é um dobrão romano? Verdadeiro?"
    cam neutro "A velha Agatha da loja de penhores troca essas moedas por qualquer coisa. Dizem que ela é a única na cidade que aceita."
    $ ganhar_dobroes(1)
    $ afin("zom", 1)
    return

label dia2_fliperama:
    $ onde("Fliperama Galaxy", relogio)
    scene bg fliperama tarde
    with tr_mosaico
    $ musica("comedia")
    "O Galaxy está lotado de garotos do primeiro ano. O recorde da máquina de {i}Lake Raider{/i} está no nome \"HMP\" há onze anos."
    zom surpreso "HMP. Hamp?! O Hamp tem o recorde do fliperama?"
    esp sorriso "Desafio aceito."
    menu:
        "Tentar bater o recorde do Hamp. (Atletismo)":
            call teste("atletismo", 3, titulo="Lake Raider: reflexos")
        "Abrir a máquina de prêmios e ajustar a garra. (Tecnologia)":
            call teste("tecnologia", 2, titulo="A garra honesta")
    if _return:
        "Luzes, sirenes, a máquina cospe um rolo de bilhetes. O dono, enojado, troca os bilhetes pelo que tem na gaveta: duas moedas antigas que alguém deixou de penhor."
        $ ganhar_dobroes(2)
        $ afin("esp", 1)
    else:
        "A máquina engole as fichas e mostra GAME OVER com uma musiquinha debochada."
        zom rindo "Pelo menos o nome do Hamp continua lá. A lenda permanece."
        $ ganhar_dobroes(1, avisar=False)
        "Na saída, você acha uma moeda antiga grudada no chiclete do chão. Dá nojo. Mas é um dobrão."
        $ renpy.notify("Dobrões romanos +1")
    return

label dia2_doca:
    $ onde("Doca do Budd Lake", relogio)
    scene bg doca tarde
    with tr_onda
    $ ambiente("lago")
    $ musica("sombras")
    "O Budd Lake ao pôr do sol. Água parada como vidro escuro."
    "A doca onde a carta foi achada tem uma faixa amarela da polícia, desbotada, enrolada num poste."
    cam aflito "A água está escura demais para setembro. E está quente. Olha."
    "[S_cam] mergulha a mão. A água está morna como sopa."
    cul aflito "Não fiquem olhando muito para ela."
    "Entre as tábuas, presa numa farpa, uma moeda de ouro. E, ao lado, um pedaço de cera vermelha. Do mesmo lacre da carta."
    $ ganhar_dobroes(1)
    "Na hora em que você pega a moeda, a água embaixo da doca faz um barulho. Uma bolha grande, sozinha."
    $ som("agua")
    "Como se algo lá embaixo tivesse soltado o ar."
    $ perder_sanidade(1)
    $ afin("cam", 1)
    $ ambiente(None)
    return

label dia2_lanchonete:
    $ onde("Lanchonete da Marina", relogio)
    scene bg lanchonete tarde
    with tr_diagonal
    show frente mesa tarde zorder 5
    $ musica("lanchonete")
    $ ambiente("cafe")
    "A Lanchonete da Marina: bancos de couro verde, jukebox, a melhor torta de cereja do condado."
    "Vocês dividem dois milkshakes para cinco, que é a matemática possível da mesada."
    zom sorriso "A gente devia vir mais aqui. Sabe, como gente normal. Sem carta pegando fogo."
    cie sorriso "Gente normal. Que conceito exótico."
    "A garçonete deixa um milkshake extra na mesa, \"por conta da casa, vocês estão com cara de quem precisa\"."
    $ ganhar("milkshake")
    $ ganhar_sanidade(1)
    $ afin("zom", 1)
    $ afin("cie", 1)
    hide frente
    $ ambiente(None)
    return

label dia2_escola:
    $ limpar_palco()
    $ onde("Harrison High — Pista", "17:50")
    scene bg pista tarde
    with tr_horizonte
    $ musica("misterio")
    "Vocês voltam à escola com a desculpa das \"práticas independentes\". O ginásio está aberto. O depósito de material, também."
    if not tem("taco"):
        "No depósito, entre bolas murchas, um taco de beisebol de alumínio. Ninguém vai sentir falta."
        $ ganhar("taco")
    "E encostada no portão da pista, com o motor ligado, está uma viatura."
    mike sorriso "Ora, ora. Os espiões de duto de ventilação."
    tyler rindo "E a gangue da biblioteca. Que coincidência."
    if espiou_diretor:
        mike sorriso "Quando eu era garoto, também sabia onde espreitar, garotos. O duto do almoxarifado, né? Clássico."
        mike neutro "Só não contem para ninguém o que ouviram. A diretora e eu... temos uma história. Coisa de gente velha."
    else:
        mike neutro "Quando eu era garoto, também sabia onde espreitar. Só tomem cuidado com o que encontram por aí."
    mike neutro "O que fazem aqui depois das cinco?"
    esp neutro "Práticas independentes, xerife."
    tyler rindo "Práticas independentes. Com um taco de beisebol. Ao entardecer."
    tyler neutro "Olha só. Eu sempre carrego isso comigo, para dar sorte."
    "Ele tira do bolso de trás um estilingue de forquilha de madeira escura, gasta de tanto uso. O elástico é novo."
    tyler sorriso "Acho que está na hora de passar adiante. Talvez ajude nessas \"práticas independentes\"."
    $ ganhar("estilingue")
    tyler neutro "E as bolinhas de aço estão na bolsinha. Mira no meio. Sempre no meio."
    mike neutro "Ty. Para com isso. Eles são crianças."
    tyler sorriso "Por isso mesmo, chefe."
    mike neutro "Vão para casa antes de escurecer. Todos. Isso é uma ordem."
    "A viatura vai embora. No retrovisor, você vê o Tyler olhando para vocês até virar a esquina."
    $ limpar_palco()

    ## -------------------------------------------- os Sussurradores ------
    $ onde("Estrada do lago", "18:00")
    scene bg estrada tarde
    with tr_horizonte
    $ musica("sombras")
    "Às seis, o sol cai atrás dos pinheiros de uma vez, como se alguém tivesse puxado uma cortina."
    "Vocês voltam pedalando pela estrada do lago, em fila."
    scene bg estrada noite
    with lento
    $ som("vento")
    "E o vento vem."
    "Não é uma rajada. É uma parede. Ela derruba vocês das bicicletas como se fossem de papel."
    with vpunch
    $ som("impacto")
    "Você bate o ombro no asfalto. As rodas ainda giram, sozinhas, fazendo tic-tic-tic."
    $ som("sussurros")
    "E então os sussurros começam."
    show sombra a as sombra1 at tremula:
        xalign 0.2 yalign 1.0 zoom 0.55
    show sombra b as sombra2 at tremula:
        xalign 0.5 yalign 1.0 zoom 0.55
    show sombra c as sombra3 at tremula:
        xalign 0.8 yalign 1.0 zoom 0.55
    with lento
    "Três sombras compridas saem do meio dos pinheiros. Têm forma de gente. Altura de gente."
    "Olhos completamente pretos."
    cul aflito "Eu conheço o jeito dessa aí andar. É o carteiro. O senhor Pruitt."
    zom aflito "O senhor Pruitt não é feito de FUMAÇA, [nome_cul]!"
    cam bravo "Levantem! Costas com costas! Agora!"
    $ anotar("p_sussurradores")
    scene bg estrada noite
    call combate("sussurradores")
    $ resultado_d2 = _return
    scene bg estrada noite
    with dissolve
    if resultado_d2 == "vitoria":
        "A última sombra se desfaz como fumaça de vela apagada. O vento para no mesmo instante."
        "No asfalto, onde ela estava, fica um pedaço de papel amarelado. E algumas moedas de ouro, tilintando."
        $ ganhar_dobroes(2)
        $ tem_pagina = True
        $ ganhar("pagina")
        call mostrar_carta("...e só depois de abandonada a luz\né que o fogo responde.")
        cie neutro "Não queimou. Essa não queimou."
        cul aflito "Porque essa não é recado. É instrução. Alguém arrancou isso de um livro."
        hide screen carta
        with dissolve
        $ anotar("p_pagina")
    else:
        $ fugiu_dos_sussurradores = True
        "Vocês pedalam como nunca pedalaram na vida. Os sussurros ficam para trás, chamando os seus nomes com a voz das suas mães."
        "Só param quando chegam às luzes da Main Street. Ninguém fala nada por um bom tempo."
    esp aflito "Aquilo... aquilo era gente. Gente da cidade."
    cam aflito "Possuídos. Ou alguma coisa vestindo eles."
    zom aflito "Ótimo. Ótimo! Sexta-feira normal em Harrison."
    $ limpar_palco()

    ## ---------------------------------------- maratona e o sonho do cul ---
    $ onde("Casa de " + nome_esp, "19:30")
    scene bg sala noite
    with tr_lanterna
    $ musica("ternura")
    "Mesmo assim, vocês vão para a maratona. Ninguém quer dormir sozinho hoje."
    "A sala da casa de [nome_esp] vira acampamento: colchonetes, pizza fria, a TV de tubo ligada no canal a cabo."
    "{i}A Nightmare After Opera{/i}: jovens de Shoreditch, na Inglaterra, com poderes místicos, que derrotam demônios cantando ópera. É tão ruim que é ótimo."
    zom rindo "\"MEU CORAÇÃO É UMA ÁRIA SEM FIIIM!\" Gente, isso ganhou um prêmio. Um prêmio de VERDADE."
    cie rindo "O efeito especial é um fio de náilon. Dá para ver o fio de náilon."
    esp sorriso "Shh! É a parte que ela vira um corvo!"
    cam sorriso "Ela não vira um corvo, ela veste um casaco de penas."
    "Vocês riem. Pela primeira vez na semana, riem de verdade."
    "E, no meio do segundo filme, [S_cul] cai no sono."
    "Encolhido no canto do sofá, com o amuleto de Mac Bel esquecido na mesinha."
    "Um por um, os outros também apagam."

    call boa_noite("Boa noite, sonhadores.")

    $ marcar_sonho("cul")
    $ olhos_cul = olhos_de("cul")
    $ culto_sabe_do_cultista = True
    sonho "\"Você não está sozinho...\""
    if eh("cul"):
        sonho "Você sonha. E sabe que está sonhando, e sabe que não deveria."
    else:
        sonho "Você sonha. Mas não é o seu sonho: você vê tudo [olhos_cul], como se estivesse sentado atrás dos olhos dele."
    scene bg delegacia noite
    with lento
    sonho "Você passa pela delegacia. Uma noite boa, quente, estrelada."
    scene bg capela noite
    with tr_lanterna
    sonho "Sobe a Elm Street. Para na frente da Capela Romana."
    sonho "O Padre Luiz está em casa. A luz da sacristia está acesa. A porta dos fundos se abre..."
    show diretora triste at palco_centro
    with dissolve
    sonho "...e de lá sai a diretora Hart."
    sonho "São três da manhã. Ela está sem os óculos. Ela está chorando."
    hide diretora
    scene bg mata noite
    with tr_onda
    sonho "Ela desce a trilha do Budd Lake. Você vai atrás. Sem barulho. Os seus pés sabem onde pisar."
    show diretora aflito at palco_centro
    with dissolve
    diretora aflito "{i}Olá. Está por aqui a essas horas?{/i}"
    sonho "Ela se vira e olha direto para você. Não parece surpresa. Parece triste."
    diretora triste "{i}Eu sabia que eles mandariam alguém. Só não achei que seria tão jovem.{/i}"
    hide diretora
    show sangue
    with piscar_vermelho
    $ som("grito")
    if persistent.suavizar:
        sonho "E então tudo fica vermelho, e você não vê mais nada. Só ouve. E é pior."
    else:
        sonho "E então, num súbito ataque de ódio que não é seu, você lembra. Lembra como se tivesse acontecido: o corpo dela na margem, desfeito, as moedas, os galhos."
    scene bg clareira noite
    with piscar_vermelho
    sonho "Uma árvore. Na casca, fundo, fresco, alguém escreveu:"
    show screen frase_central("II", "#c8372d")
    with vpunch
    pause 1.0
    hide screen frase_central
    scene bg enseada noite
    with lento
    $ som("agua")
    sonho "Você desce até a água para lavar as mãos. Elas estão escuras até o pulso."
    sonho "Este é um erro enorme."
    sonho "Porque no reflexo do lago, parado, olhando de volta..."
    if eh("cul"):
        sonho "...está o seu próprio rosto."
    else:
        sonho "...está o rosto de [nome_cul]."
    sonho "E, atrás do reflexo, bem no fundo da água, dois olhos vermelhos se abrem."
    show olho_vermelho as olho1:
        xalign 0.47 yalign 0.55 zoom 1.2
    show olho_vermelho as olho2:
        xalign 0.53 yalign 0.55 zoom 1.2
    with dissolve
    voz "{i}Você cometeu um erro.{/i}"
    voz "{i}Ele agora sabe quem você é.{/i}"
    $ anotar("p_sonho_ii")
    $ perder_sanidade(2)

    call acorde("Acorda, sonhador.")
    scene bg sala dia
    with despertar
    "Você acorda no chão da sala de [nome_esp], com a TV chiando fora do ar."
    "[S_cul] já está acordado, sentado no sofá, olhando para as próprias mãos."
    cul aflito "Vocês viram também. Não viram?"
    "Ninguém precisa responder."
    cul triste "Eu não fiz aquilo. Eu juro que eu não fiz aquilo. Eu nem sei onde fica aquela árvore."
    cam neutro "Eu sei onde fica."
    call bom_dia("Bom dia, Harrison.")
    return

default blocos_dia2 = 2
default destino = ""
default resultado_d2 = ""
default olhos_cul = ""
