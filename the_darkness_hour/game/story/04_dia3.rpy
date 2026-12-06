## 04_dia3.rpy
## Dia 3 — Nao foram ursos. Rotas Escola/Lago, dia livre com 7 pontos,
## a capela a noite e o sonho do sacrificio.

label dia3:
    $ capitulo = "dia3"
    $ dia_titulo = "Dia 3"
    call capitulo("Dia 3", "Não foram ursos")

    $ roupa_chuva = True
    $ nome_carta = nome_de(quem_abriu_carta or "cie")
    $ onde("Caminho da escola", "07:20")
    camera at tom_pantano
    scene bg rua dia
    with lento
    $ clima("chuva")
    $ ambiente("chuva")
    $ musica("sombras")
    "Ontem fez sol. Hoje chove."
    "O que será amanhã?"
    "Capas de chuva, pneus espirrando água, o céu baixo e verde como água de pântano."
    "Na encruzilhada da Lake Road, vocês se encontram como combinado. Ninguém dormiu direito depois do sonho."

    if eh("cul"):
        "Mas as suas pernas não querem ir para a escola. Elas querem ir para o lago. Para aquela árvore."
        "Você precisa ver. Precisa saber se foi só um sonho."
        esp aflito "[nome_cul]? A escola é para lá."
        menu:
            "O que você faz?"

            "Ir para o lago. Quem quiser, que venha.":
                $ rota_dia3 = "lago"
                cam neutro "Eu vou. Você não conhece a trilha."
                "Ninguém deixa você ir sozinho."
            "Engolir o medo e ir para a escola com os outros.":
                $ rota_dia3 = "escola"
                cul neutro "...Tá. A escola. Tá."
    else:
        "E então vocês veem [nome_cul] pedalando para o lado errado. Não para a escola."
        "Para a trilha do Budd Lake."
        zom aflito "Ei! [nome_cul]! A escola é para LÁ!"
        cul aflito "Eu preciso ver a árvore. Eu preciso saber se fui eu."
        "Ele some na chuva."
        menu:
            "Vocês vão atrás dele?"

            "Sim. Ninguém vai sozinho para aquele lago.":
                $ rota_dia3 = "lago"
            "Não. Vamos para a escola e avisamos alguém.":
                $ rota_dia3 = "escola"

    if rota_dia3 == "lago":
        jump dia3_lago
    jump dia3_escola

## ----------------------------------------------------------- rota lago ---
label dia3_lago:
    $ onde("Budd Lake", "07:50")
    scene bg mata dia
    with tr_onda
    "A trilha está um mingau de lama e agulhas de pinheiro. [S_cam] vai na frente, escolhendo onde pisar."
    scene bg marina dia
    with tr_onda
    $ ambiente("lago")
    "Na margem, faixas amarelas da polícia, novinhas, batendo ao vento. Marcas de pneu. Um saco de evidências esquecido num tronco."
    cul surpreso "Não. Não, não..."
    "[S_cul] fica parado, branco, olhando as faixas."
    $ nome_carta = nome_de(quem_abriu_carta)
    if quem_abriu_carta == protagonista:
        "E você reconhece o barco. O barco a remo amarrado na doca velha, pintado de verde descascado. O barco do seu sonho."
    else:
        da_carta aflito "Aquele barco. O verde. Eu estava sentado nele no sonho."
    cam neutro "A árvore é por aqui. Na clareira."
    scene bg clareira dia
    with tr_onda
    "Um carvalho velho, sozinho no meio da clareira. E na casca, entalhado fundo, fresco, a seiva ainda escorrendo:"
    show screen frase_central("II", "#c8372d")
    with vpunch
    pause 0.8
    hide screen frase_central
    cie neutro "Não é faca. As bordas estão queimadas. Isso foi feito com alguma coisa quente."
    "O número parece pulsar. Bem devagar. Como quem respira."
    "Alguém precisa ver isso de perto."

    menu:
        "Quem toca o II?"

        "Você toca.":
            $ quem_tem_marca = protagonista
            $ tem_marca = True
        "[nome_cam] estende a mão primeiro." if protagonista != "cam":
            $ quem_tem_marca = "cam"
        "[nome_cul] não consegue se segurar." if protagonista != "cul":
            $ quem_tem_marca = "cul"

    $ nome_marca = nome_de(quem_tem_marca)
    if tem_marca:
        "Você encosta os dedos no número. A casca está quente como pele."
    else:
        "[S_cam] e [S_cul] trocam um olhar. Então [nome_marca] encosta os dedos no número."
    $ som("coracao")
    $ musica("umbra")
    scene bg quebra_mar dia
    with piscar_vermelho
    camera at tom_umbra
    show ceu_vermelho:
        alpha 0.35
    $ clima("tempestade")
    "Algo emerge das águas."
    show umbra
    with lento
    if persistent.suavizar:
        "Ela é bela. Alta demais. Calma demais."
    else:
        "Ela é bela, virtuosa. Alta demais, longa demais, como uma pintura esticada. E em seu esplendor remanesce ódio, e fúria."
    "Os céus, antes nublados, ficam vermelhos de sangue."
    "E do semblante escuro dela, olhos vermelhos se abrem e encontram os seus."
    umbra "{i}...Ah. Mais um. Que bom.{/i}"
    $ anotar("pf_umbra")
    hide umbra
    scene preto
    with piscar_branco
    camera
    $ clima("chuva")
    pause 1.0
    "Um despertar no meio da manhã."
    scene bg clareira dia
    with despertar
    if tem_marca:
        "Você está no chão, encharcado, com o grupo inteiro em volta gritando o seu nome."
        "A palma da sua mão arde. Quando você abre a mão, há um sinal ali, gravado na pele como queimadura antiga: um círculo, cortado por uma linha sinuosa."
        "É o mesmo desenho do amuleto de Mac Bel."
        "Quando você olha para o lago, ela arde mais."
    else:
        "[nome_marca] desmaiou. Vocês o arrastam para longe da árvore e ele acorda tossindo água, mesmo sem ter caído na água."
        da_marca aflito "A minha mão. A minha mão tá queimando."
        "Na palma de [nome_marca], um sinal: um círculo cortado por uma linha sinuosa. O mesmo desenho do amuleto de Mac Bel."
        da_marca neutro "Arde quando eu olho para o lago. Arde mais quando eu olho para... ela."
    $ anotar("p_marca")
    voz "Ei! Vocês aí! Saiam daí, isso é área da polícia!"
    "Uma lanterna, ao longe, entre as árvores. Uma silhueta de chapéu."
    call teste("sobrevivencia", titulo="Sumir na neblina")
    if _return:
        $ clima("nevoa")
        "A neblina sobe do lago como se tivesse sido chamada. [S_cam] puxa vocês pela trilha dos pinheiros e, em dois minutos, não há mais ninguém para ver."
    else:
        $ clima("nevoa")
        "Vocês correm, escorregam, alguém cai na lama. A lanterna chega a pegar vocês de raspão, por um segundo."
        "Vocês escapam na neblina. Mas quem estava com a lanterna viu a mão com a Marca. Você tem certeza disso."
        $ marca_vista = True
    $ limpar_palco()
    $ clima("chuva")
    $ ambiente("chuva")
    $ onde("Harrison High", "09:40")
    scene bg escola dia
    with tr_horizonte
    "Vocês chegam à escola encharcados, atrasados, com lama até os joelhos."
    "E a escola está em silêncio."
    "Uma bandeira a meio mastro. Alunos chorando nos degraus."
    hamp triste "A diretora Hart morreu, pirralhos."
    hamp neutro "Foi achada ontem à noite perto do lago. Levaram para o hospital. Não resistiu."
    hamp bravo "Dizem que foi um urso."
    cam aflito "Um urso?"
    "[S_cam] sente algo estranho no ar, como um cheiro errado."
    cam bravo "Os ursos de Harrison são vistos do OUTRO lado do lago. Depois da serraria. Eles não atravessam a água. Nunca atravessaram."
    hamp aflito "Eu sei, menina. Eu sei."
    $ anotar("p_ursos")
    jump dia3_hamp

## --------------------------------------------------------- rota escola ---
label dia3_escola:
    $ onde("Harrison High", "07:55")
    scene bg escola dia
    with tr_horizonte
    "Na escola, duas viaturas paradas no portão. Policiais conversando baixo, debaixo dos guarda-chuvas."
    "Uma bandeira a meio mastro."
    "Um policial que vocês não conhecem dá a notícia como quem lê a previsão do tempo: a diretora Hart foi atacada por um urso perto do lago, ontem à noite. Está no hospital."
    cam bravo "Um urso. Daquele lado do lago?"
    "Ninguém responde. As aulas são suspensas. E vocês pedalam para o hospital."
    $ anotar("p_ursos")
    $ onde("Hospital do Condado", "08:40")
    scene bg hospital_corredor dia
    with tr_portas
    $ ambiente(None)
    $ musica("tristeza")
    "O corredor do hospital cheira a álcool e café velho. Na porta do quarto, de pé, Tyler. Fardado, sério, sem piada nenhuma."
    "E no banco do corredor, com as mãos cruzadas sobre um rosário de contas vermelhas, um homem de batina."
    "O Padre Luiz. Quase ninguém na cidade o viu fora da capela."
    $ anotar("pf_luiz", False)
    luiz neutro "Ut ille in pace."
    tyler bravo "O que isso quer dizer, velho?"
    luiz sorriso "Calma, garoto. O descanso dela será merecido."
    tyler bravo "Ela ainda está viva lá dentro."
    luiz neutro "Está?"
    $ anotar("lat_pace")
    if eh("cul"):
        $ quem_tem_marca = None
        "O Padre Luiz levanta os olhos e encontra os seus. Ele sorri como quem reconhece um sobrinho."
        luiz sorriso "Você é o rapaz dos sonhos, não é? Durma bem esta noite, filho."
    else:
        $ quem_tem_marca = "cul"
        $ nome_marca = nome_cul
        "Passos no corredor. O xerife Mike, molhado de chuva, empurrando [nome_cul] pela gola da capa."
        mike bravo "Este estava no lago. Na cena do crime. Mexendo na árvore."
        mike neutro "Está com o grupo de vocês agora, seu baderneiro. Agradeça por eu não ter te levado para a delegacia."
        "[S_cul] está com a mão enrolada num lenço. Quando ele abre a mão, por um segundo, você vê: um sinal na palma, como queimadura antiga. Um círculo cortado por uma linha sinuosa."
        cul aflito "Eu toquei no II. E eu vi ela. Ela saiu da água e o céu ficou vermelho."
        $ anotar("p_marca")
        "O Padre Luiz olha para a mão de [nome_cul] e para de sorrir."
    $ som("porta_abre")
    "A porta do quarto se abre. O médico sai tirando as luvas."
    medico "Ela se foi..."
    "Tyler soca a parede. Mike tira o chapéu e fica olhando para dentro dele."
    "O Padre Luiz se levanta, faz o sinal da cruz ao contrário, e vai embora sem pressa."
    $ limpar_palco()
    $ onde("Harrison High", "10:30")
    scene bg escola dia
    with tr_horizonte
    $ musica("sombras")
    $ ambiente("chuva")
    "A escola entra em luto. Vocês voltam para buscar as mochilas."
    hamp triste "A Evelyn. Logo a Evelyn."
    jump dia3_hamp

## ----------------------------------------------- Hamp, debaixo da chuva ---
label dia3_hamp:
    "Hampton está no portão, de capa, sem guarda-chuva, a água escorrendo do boné."
    hamp neutro "Escutem aqui, pirralhos. Eu vou falar uma vez."
    hamp aflito "Na noite da Clarice, eu atirei em alguma coisa. Duas vezes, no peito. Ela riu. Ela tinha a altura de um homem e a cara de um homem que eu conheço há vinte anos."
    hamp bravo "Eu não vou dizer quem. Porque se eu disser e estiver errado, eu sou um velho louco. E se eu estiver certo... eu sou um velho morto."
    hamp neutro "Hoje à noite eu vou tirar isso a limpo."
    "Ele tira do bolso um distintivo da polícia de Harrison, gasto, com o número 112."
    hamp sorriso "Guardem isso para mim. Eu nunca devolvi. Um dia eu volto a merecer."
    $ ganhar("distintivo")
    hamp neutro "E se eu não voltar a merecer..."
    hamp sorriso "...não façam nada que o velho tio Hamp faria."
    "Ele vira as costas e vai embora na chuva. Vocês nunca o viram andar tão reto."
    $ limpar_palco()

    ## --------------------------------------------------- dia livre -----
    $ onde("Harrison", "11:00")
    $ visitas_dia3 = []
    $ blocos_dia3 = 4
    "A escola fecha. Dia livre, de luto."
    "Vocês têm até o fim da tarde. Não dá para ir a todos os lugares. Escolham bem: no fim, encontro marcado na Lanchonete da Marina."

label dia3_mapa:
    $ musica("misterio")
    call screen mapa(["capela", "ferragens", "cinema", "delegacia", "penhores", "shopping", "lanchonete"], visitas_dia3, blocos_dia3, ultimo="lanchonete", titulo="Harrison — dia de luto")
    $ destino = _return
    $ visitas_dia3.append(destino)
    if destino == "lanchonete":
        jump dia3_lanchonete
    $ blocos_dia3 -= 1
    $ avancar_relogio(90)
    call expression "dia3_" + destino
    $ limpar_palco()
    jump dia3_mapa

## ---------------------------------------------------------- 1. capela ---
label dia3_capela:
    $ onde("Capela Romana — Elm Street", relogio)
    $ visitou_capela = True
    scene bg capela dia
    with tr_lanterna
    $ som("batida")
    "Na frente da Capela Romana, alguém esmurra a porta debaixo da chuva."
    tyler bravo "Luiz! Abre essa porta! Eu só quero conversar, velho!"
    "Tyler, sem farda, de jaqueta encharcada. Ninguém abre. Atrás de um vitral, uma sombra passa e some."
    "Quando ele vê vocês, vira o Tyler de sempre num piscar de olhos."
    tyler sorriso "Ah! A gangue da biblioteca. Vieram rezar? A missa aqui é só de madrugada, pelo jeito."
    tyler neutro "Vão para casa, crianças."
    "Mas a mão dele está tremendo. E não é de frio."
    $ anotar("p_capela")
    tyler aflito "...Olha. Se vocês virem alguma coisa estranha hoje à noite, não liguem para a delegacia. Liguem para mim. Direto."
    tyler neutro "Para mim. Não para o Mike. Entenderam?"
    $ limpar_palco()
    "Tyler vai embora. A capela fica em silêncio. Pela grade do porão, ao nível da calçada, sai um cheiro de cera e de lago."
    menu:
        "O que você faz?"

        "Forçar a janela do porão. (Tecnologia)":
            call teste("tecnologia", titulo="A janela do porão")
            $ porao_ok = _return
        "Tocar a campainha e enrolar quem atender, enquanto os outros entram pelos fundos. (Humanas)":
            call teste("humanas", titulo="Distrair a capela")
            $ porao_ok = _return
        "Ir embora. Não vale o risco.":
            "Vocês saem dali sem olhar para trás. A sombra no vitral volta a aparecer quando vocês viram a esquina."
            return

    scene bg porao dia
    with corte_preto
    $ musica("sombras")
    if not porao_ok:
        "Vocês entram. Mas não estão sozinhos."
        "Um homem de batina preta e cara de pedra desce a escada com um bastão de madeira cravejado de pedras vermelhas."
        fanatico "Ninguém entra na casa da Deusa sem ser convidado."
        call combate("sacristao")
        scene bg porao dia
        with dissolve
        if _return == "fuga":
            "Vocês correm escada acima e saem pela janela, de mãos vazias, com o coração na boca."
            return
        "O sacristão cai sentado no chão e não levanta. Vocês têm um minuto. Talvez menos."
    else:
        "O porão está vazio. Ou parece."
    $ invadiu_porao = True
    "Estandartes vermelhos enrolados como tapetes. Caixas de velas. E, numa estante, um livro de registro com capa de couro."
    "Dez linhas, numeradas em romano. Três preenchidas com tinta marrom:"
    call mostrar_carta("I — a que guarda as chaves do mercado.\nII — a que guarda as chaves da escola.\nIII — o justiceiro.")
    zom aflito "Clarice. A diretora. E..."
    cam aflito "O justiceiro. Quem é o justiceiro?"
    hide screen carta
    with dissolve
    "Embaixo da última linha preenchida, mais sete linhas em branco."
    "E num canto da estante, uma moeda de ouro. Vocês levam. É o mínimo."
    $ ganhar_dobroes(1)
    $ anotar("p_porao")
    return

## ------------------------------------------------------- 2. ferragens ---
label dia3_ferragens:
    $ onde("Loja de ferramentas Cole & Filha", relogio)
    scene bg ferragens dia
    with tr_portas
    $ musica("passeio")
    "Sininho na porta. Cheiro de óleo e serragem. Atrás do balcão, desmontando um motor de cortador de grama, está Henry."
    henry sorriso "Bom dia, gente miúda. Eu sou a Henry. Henrietta, se você for a minha mãe. Em que posso ajudar?"
    $ anotar("pf_henry", False)
    if not tem("kit_ferramentas"):
        "Vocês compram o que dá com a mesada: alicate, fita, gazuas \"para emergências\". A Henry não pergunta para que é."
        $ ganhar("kit_ferramentas")
    henry neutro "Agora me digam por que vocês estão com cara de quem viu assombração."
    if ouviu_disco or tem("cinzas"):
        "Vocês contam, aos pedaços. A carta, as cinzas que não esquentam, a frase em latim que faz o lago borbulhar."
    else:
        "Vocês contam, aos pedaços. A carta que queimou sozinha, as sombras na estrada, a água morna do lago."
    henry neutro "Eu não acredito em fantasma. Acredito em ressonância."
    henry sorriso "Se uma frase faz a água vibrar, ela tem uma frequência. E se tem frequência, outra coisa pode segurar a frase no ar antes que ela se espalhe."
    henry neutro "Um ressonador. Bobina, um diapasão, um cone de alto-falante. Me ajuda a desenhar?"
    call teste("tecnologia", bonus=1, titulo="O diagrama da Henry")
    if _return:
        "Vocês passam uma hora debruçados no balcão. No fim, a Henry dobra uma folha de papel quadriculado cheia de setas e números."
        henry sorriso "Pronto. Monta isso com sucata e vai ter um verso errado de segunda chance. Não me pergunte como eu sei disso."
        $ diagrama_montado = True
        $ ganhar("diagrama")
    elif dobroes >= 1:
        henry neutro "Vocês erraram a bobina três vezes. Deixa que eu termino. Mas as peças boas custam caro: aquela moedinha de ouro aí paga."
        $ dobroes -= 1
        $ diagrama_montado = True
        $ ganhar("diagrama")
    else:
        henry triste "Não deu, gente. Falta peça e falta tempo. Voltem amanhã, quem sabe."
    $ anotar("p_diagrama")
    henry neutro "E tomem cuidado. Meu pai dizia que o Budd Lake é a única coisa nesta cidade que não dá para consertar."
    return

## ---------------------------------------------------------- 3. cinema ---
label dia3_cinema:
    $ onde("Cinema Lakeview", relogio)
    scene bg cinema_saguao dia
    with tr_portas
    "O Lakeview está passando uma matinê especial, \"em memória da diretora Hart\". O cartaz foi escrito à mão:"
    call mostrar_carta("A DEUSA DO LAGO TENEBROSO\nUMBRA\n(1958)")
    hide screen carta
    zom surpreso "Um filme. Sobre ela. Passando HOJE."
    $ ganhar("ingresso")
    scene bg cinema_sala dia
    with corte_preto
    $ musica("sonho")
    "A sala está quase vazia. O projetor engasga e começa."
    "Filme B em preto e branco. Uma cidadezinha à beira de um lago. Uma deusa das sombras que dorme no fundo e uma cidade que a alimenta, uma vida de cada vez, para ser poupada da fome."
    "Quando a deusa sobe da água, a sala inteira prende a respiração."
    "Ela é bela. Alta. Distorcida. Os olhos pintados à mão, quadro a quadro, de vermelho."
    "Exatamente como a visão."
    $ perder_sanidade(1)
    cie aflito "Isso é de 1958. Alguém viu ela. Alguém viu ela antes da gente e fez um FILME."
    "No final, a heroína entra no lago com um livro aberto e recita um rito. A última frase, ela grita para o céu:"
    "\"UT ILLA IN PACE!\""
    "E a deusa afunda, uivando."
    cul neutro "Ut illa in pace. \"Que ela descanse em paz.\" Illa. Ela."
    cul aflito "O Padre Luiz disse \"ille\". Ele. Para a diretora."
    cul neutro "Mas para fechar o rito, a frase é para ELA. E vem por último."
    $ viu_filme_umbra = True
    $ anotar("p_filme")
    $ anotar("lat_illa")
    $ anotar("pf_umbra", False)
    return

## ------------------------------------------------------- 4. delegacia ---
label dia3_delegacia:
    $ onde("Delegacia de Harrison", relogio)
    $ visitou_delegacia = True
    scene bg delegacia dia
    with tr_lanterna
    $ musica("tristeza")
    "A delegacia está quase vazia. Metade da corporação está no lago, a outra metade no enterro improvisado."
    "O xerife Mike está sentado na própria sala, com a porta aberta, olhando uma foto antiga: dois adolescentes com uma taça estadual."
    mike triste "Turma de 71. Os Hornets. Ela era a capitã do time feminino e a melhor armadora que eu já vi."
    mike triste "Levamos os dois times às finais estaduais naquele ano. A cidade inteira parou."
    mike neutro "E agora ela está morta. E o relatório diz \"urso\"."
    mike aflito "Talvez... aquilo não fossem ursos."
    "Ele diz isso olhando para a própria mão direita. Abrindo e fechando os dedos."
    $ anotar("p_delegacia")
    if marca_vista or quem_tem_marca:
        mike neutro "Algum de vocês esteve no lago hoje cedo?"
        "Ninguém responde."
        if quem_tem_marca:
            "Os olhos dele descem, devagar, até a mão de [nome_marca]. E ficam lá um segundo a mais."
        mike sorriso "Não? Ótimo. Fiquem longe de lá. Amanhã vai ter muita gente no lago."
    else:
        mike sorriso "Vão para casa, crianças. Amanhã vai ser um dia longo para todo mundo."
    "Na mesa dele, debaixo de uma pilha de relatórios, há um rosário de contas vermelhas."
    "Igualzinho ao do Padre Luiz."
    return

## ------------------------------------------------------- 5. penhores ---
label dia3_penhores:
    $ onde("Loja de penhores da Agatha", relogio)
    scene bg penhores dia
    with tr_portas
    $ musica("passeio")
    "Cabeças de alce na parede. Rifles sem gatilho. Relógios parados, todos marcando 3:15."
    agatha bravo "Fechem a porta, a chuva estraga o couro!"
    "A velha Agatha. Oitenta anos, chapéu de caçador, um cachimbo apagado no canto da boca. Dizem que caçou alce até os setenta e cinco."
    $ anotar("pf_agatha", False)
    agatha bravo "Essa cidade está uma bagunça! Uma BAGUNÇA! Gente morrendo, padre romano tocando sino às três da manhã, o lago fervendo. Vocês sabem por quê?"
    menu:
        "\"Por causa da Capela Romana.\"":
            agatha surpreso "Hah! Pelo menos alguém tem miolo nessa geração."
        "\"Por causa da coisa no lago.\"":
            agatha aflito "...Então vocês viram ela."
        "\"A gente não sabe.\"":
            agatha neutro "Honesto. Pelo menos isso."
    agatha neutro "Eu vi ela uma vez. Em 1958. Eu tinha a idade de vocês. Fizeram até um filme depois, lembram? Ninguém acreditou que era verdade."
    agatha neutro "Agora, quem de vocês é a menina do mato? A que sabe andar no lago sem quebrar galho?"
    if eh("cam"):
        "Ela olha direto para você."
    else:
        "Ela aponta o cachimbo para [nome_cam]."
    agatha sorriso "Tome. Um canivete e um arco composto. Eram do meu marido."
    agatha bravo "Seja sábia. E, acima de tudo: atire para matar."
    if eh("cam"):
        $ ganhar("canivete")
        $ ganhar("arco")
    else:
        $ campista_tem_arco = True
        "[S_cam] segura o arco como quem reencontra um amigo. Nos embates, os golpes do grupo ficam mais certeiros."
        $ renpy.notify(nome_cam + " agora tem o arco composto")
    $ campista_tem_arco = True
    agatha neutro "E o resto, se tiverem dobrão romano, eu vendo. Só aceito dobrão. Dinheiro de papel é para quem confia em governo."
    call loja("Loja de penhores da Agatha", [("pedra_azul", 1), ("mini_amp", 1), ("aco_romano", 1), ("bandagem", 1)])
    agatha neutro "Agora fora. E se ouvirem o sino da capela tocar de madrugada... não vão ver o que é."
    return

## ------------------------------------------------------- 6. shopping ---
label dia3_shopping:
    $ onde("Shopping de Harrison", relogio)
    scene bg shopping dia
    with tr_portas
    $ musica("calma")
    "O shopping que a Clarice gerenciava. A fonte do meio está desligada desde junho. Ainda tem flores murchas na beira, de quem veio deixar."
    scene bg loja_discos dia
    with tr_diagonal
    $ musica(None)
    "Na loja de discos, toca Tears for Fears baixinho. O vendedor está dormindo no balcão."
    $ som("estatica")
    with vpunch
    "E então todos os alto-falantes chiam ao mesmo tempo."
    $ ouviu_disco = True
    if abriu_a_carta:
        "O chiado entra direto no seu ouvido. Ninguém mais parece ouvir a voz que vem por baixo dele."
        "Uma voz de mulher. Britânica de pontualidade."
        voz "{i}Urere... urere, dea... projice aquam tuam...{/i}"
        voz "{i}O terceiro. É o terceiro. Não o primeiro, não o último. O terceiro...{/i}"
        "É a diretora Hart."
    else:
        "Os outros só ouvem chiado. Mas [nome_carta], que abriu a carta, fica branco e segura o seu braço."
        da_carta aflito "Vocês não estão ouvindo? É a voz da diretora. Ela está dizendo... urere, urere, dea, projice aquam tuam."
        da_carta aflito "E depois: \"o terceiro. É o terceiro. Não o primeiro, não o último.\""
    cie neutro "Eu tô com o gravador ligado. Pega na fita?"
    $ ganhar("fita")
    "Na fita, depois, só tem chiado. Mas, se você aperta o ouvido no fone, dá para jurar que tem alguém respirando."
    cul neutro "\"Queima, queima, deusa, lança tua água.\" É um verso. Parte de um rito."
    $ anotar("p_disco")
    $ anotar("lat_urere")
    $ perder_sanidade(1)
    return

## ---------------------------------------------- 7. lanchonete (final) ---
label dia3_lanchonete:
    $ onde("Lanchonete da Marina", "17:40")
    scene bg lanchonete tarde
    with tr_diagonal
    show frente mesa tarde zorder 5
    $ musica("lanchonete")
    $ ambiente("cafe")
    "O último destino. A mesa do canto, a jukebox tocando baixinho, a chuva escorrendo na vitrine."
    "Vocês espalham na mesa tudo o que juntaram. Parece um quadro de detetive de série de TV."
    zom neutro "Muito bem. Teorias. Vale tudo, inclusive as idiotas."
    menu:
        "Qual é a sua teoria?"

        "\"Tem um culto. A Capela Romana. E eles estão alimentando o lago.\"":
            cie sorriso "Concordo. Dados: carta, latim, rosário vermelho, sino de madrugada."
            $ afin("cie", 1)
        "\"A coisa no lago escolhe as vítimas. A gente só está vendo a lista.\"":
            cul aflito "E se a gente estiver na lista?"
            $ afin("cul", 1)
        "\"Alguém da polícia está envolvido.\"":
            esp surpreso "O Mike? O Mike levou o time às finais. Ele é... o Mike."
            cam neutro "O Mike tinha um rosário vermelho na mesa."
            $ afin("cam", 1)
        "\"Eu não sei. Mas eu sei que a gente vai até o fim.\"":
            esp sorriso "Isso. Isso aí. Até o fim."
            $ afin("esp", 1)
    if invadiu_porao:
        cie neutro "O livro do porão tinha dez linhas. Três preenchidas. Clarice, a diretora... e \"o justiceiro\"."
        cam aflito "O Hamp. O Hamp disse que hoje ia \"tirar a limpo\"."
    if viu_filme_umbra:
        cul neutro "E o filme disse como fecha o rito. Ut illa in pace. Por último."
    if ouviu_disco:
        da_carta neutro "E a voz da diretora disse que \"urere, urere\" é o terceiro verso."

    ## Troca de itens: o colete de bombinhas do Cultista.
    if not eh("cul"):
        cul neutro "Eu trouxe uma coisa. Não riam."
        "[S_cul] abre a mochila: o colete de pesca do avô, com cada bolso recheado de rojões do 4 de Julho, ligados por um pavio só."
        zom rindo "Você fez um colete-bomba de fogos de artifício."
        cul vergonha "Fogo espanta sombra. Todo livro diz isso."
        cul neutro "Fica com você. Você é quem vai na frente."
        $ ganhar("colete")
        $ afin("cul", 1)
    else:
        "Você abre a mochila e mostra o colete de pesca do seu avô, cada bolso recheado de rojões do 4 de Julho, ligados por um pavio só."
        zom rindo "Você fez um colete-bomba de fogos de artifício."
        "Fogo espanta sombra. Todo livro diz isso."
        $ ganhar("colete")
    "Dividem também o que resta da mesada: sanduíches embrulhados, uma barra de chocolate, um rolo de gaze da farmácia."
    $ ganhar("sanduiche")
    $ ganhar("chocolate")

    $ som("porta_abre")
    "O sininho da porta toca. A Reverenda Mac Bel entra, sacudindo a chuva do sobretudo, e se senta na ponta da mesa sem pedir licença."
    macbel neutro "Achei vocês. Óbvio. Todo adolescente desta cidade acaba nesta mesa."
    macbel aflito "Eu vou ser rápida. Isto estava no baú da paróquia desde que a paróquia existe. Eu nunca abri. Tive medo."
    "Ela coloca na mesa um diário de couro rachado e uma gravura dobrada em quatro."
    macbel neutro "O diário do fundador de Harrison. E um mapa da cidade de antes de existir a cidade."
    call mostrar_carta("\"Num inverno de fome, acordamos a senhora do lago.\nEla nos poupou. Pediu dez por ciclo.\nPrimeiro nomeia-se a dívida:\nunus multorum, tot mortes.\"")
    hide screen carta
    with dissolve
    "O resto da página foi arrancado."
    cie surpreso "A página que caiu da sombra!"
    if tem_pagina:
        "Vocês encostam a página rasgada no diário. O rasgo encaixa perfeitamente."
        cul neutro "\"...e só depois de abandonada a luz é que o fogo responde.\" Si vis adsequi inferno, exi lucem. Depois, urere. É a ordem!"
    $ ganhar("diario_fundador")
    $ ganhar("mapa_antigo")
    $ anotar("p_diario")
    show cg mapa_antigo
    with lento
    "No mapa antigo, Harrison é meia dúzia de ruas. E no morro onde hoje está a Capela Romana, não há igreja nenhuma."
    "Só uma cruz riscada a pena e uma palavra: PORTA."
    $ anotar("p_mapa_antigo")
    hide cg
    with lento
    macbel aflito "Amanhã tem eclipse. O primeiro em setenta anos visível daqui."
    macbel neutro "Se eu fosse alguém querendo abrir uma porta, eu escolheria amanhã."
    macbel triste "Eu queria poder dizer para vocês ficarem em casa. Mas eu vi o que acontece com quem fica em casa."
    hide frente
    $ limpar_palco()

    ## --------------------------------------------- 22h, 23h: a capela ---
    $ onde("Lanchonete da Marina", "22:00")
    scene bg lanchonete noite
    with lento
    $ ambiente("chuva_janela")
    "Às dez, o rádio da lanchonete anuncia: o conselho da cidade retirou o toque de recolher. \"Em homenagem à diretora Hart, que tanto lutou por isso.\""
    zom triste "Ela morreu e ganhou o que queria. Que piada horrível."
    $ onde("Elm Street", "23:00")
    scene bg rua noite
    with tr_horizonte
    $ ambiente("noite")
    $ clima("nevoa")
    $ musica("noite")
    $ som("bicicleta")
    "Onze da noite. A neblina que sobrou da chuva toma as ruas. Só se ouve o pedalar constante das bicicletas."
    "Casas apagadas. Em algumas, só o clarão azul de televisão."
    scene bg capela noite
    with tr_lanterna
    "E a Capela Romana, que ocupa o quarteirão inteiro no alto da Elm Street, está... com gente."
    "Luz nos vitrais. Vultos de sobretudo entrando pela porta lateral. O Padre Luiz na escada, recebendo um por um."
    "Até que faróis cortam a neblina. Uma viatura."
    "O xerife Mike desce, ajeita o chapéu e sobe a escada até o padre."
    menu:
        "Vocês estão escondidos atrás do muro da loja de penhores. O que fazem?"

        "Chegar mais perto para ouvir. (Sobrevivência)":
            call teste("sobrevivencia", titulo="Espreitar a capela")
            $ ouviu_capela = _return
        "Ficar onde estão e só observar.":
            $ ouviu_capela = False

    if ouviu_capela:
        "Vocês rastejam por trás das lixeiras até ficar a três metros da escada."
        mike neutro "Recebi uma ligação, padre. Dizem que a diretora esteve aqui ontem, de madrugada. Antes de ser pega pelo urso."
        luiz sorriso "Anedotas, xerife. Blasfêmias. Desde que cheguei, a Reverenda Bel me persegue com essas histórias."
        mike neutro "Só estou fazendo o meu trabalho."
        luiz neutro "Então faça. E vá para casa, Michael. Amanhã é um grande dia."
        "Mike desce a escada. No último degrau, ele para e diz, baixo, sem se virar:"
        mike neutro "{i}O décimo é amanhã?{/i}"
        luiz sorriso "{i}Amanhã são todos de uma vez.{/i}"
        $ anotar("pf_mike", False)
    else:
        "De longe, vocês só veem os dois conversando na escada. O padre balança a cabeça, gesticula, aponta a rua."
        "O xerife desce a escada e vai embora. Parece que foi dispensado."
    "A porta da capela se fecha. O sino toca uma vez, sozinho, sem ninguém na torre."
    $ som("sino")
    "Vocês ficam à espreita mais um tempo. Depois, um a um, vão para casa."
    $ limpar_palco()
    $ clima()
    $ ambiente(None)

    call boa_noite("Boa noite, pequeno sonhador.")

    ## --------------------------------------- o sonho do sacrificio -----
    $ sonhador_iii = sonhador_restante()
    $ marcar_sonho(sonhador_iii)
    $ olhos_iii = olhos_de(sonhador_iii)
    $ nome_iii = nome_de(sonhador_iii)
    if sonhador_iii == protagonista:
        sonho "O único do grupo que ainda não tinha sonhado era você."
    else:
        sonho "O único do grupo que ainda não tinha sonhado era [nome_iii]. Esta noite, você sonha [olhos_iii]."
    scene bg lanchonete noite
    with lento
    sonho "No sonho, você vê o seu grupo na lanchonete. Pela vitrine. De fora."
    sonho "Você está dentro de um carro, estacionado do outro lado da rua, observando. Esperando."
    sonho "E então, em vez de entrar, você vê uma viatura passar. Se encolhe no banco. Espera ela sumir."
    scene bg capela noite
    with lento
    sonho "Três da manhã. Você caminha com um sobretudo que não é seu, sobe a escada, bate na porta lateral."
    $ som("batida")
    sonho "Diz que está atrasado. Deixam você entrar."
    scene bg nave noite
    with tr_lanterna
    $ musica("umbra")
    sonho "A cerimônia desta noite é exclusiva."
    sonho "Velas vermelhas. Estandartes vermelhos. Os bancos cheios de gente de sobretudo, gente que você vê todo dia no mercado, no posto, na missa."
    sonho "E no altar, amarrado de braços abertos numa cruz de madeira, de cabeça baixa..."
    show hamp triste at palco_centro
    with lento
    sonho "...está Hampton."
    if persistent.suavizar:
        sonho "Ele está machucado. Está com medo. Está vivo, por enquanto."
    else:
        sonho "Só de camiseta, descalço, amordaçado, as cordas cortando os pulsos. Vivo. Por enquanto."
    show luiz sorriso at palco_direita
    with dissolve
    luiz sorriso "Irmãos. Este é o justiceiro."
    luiz neutro "Ele estava na noite de Clarice. E na noite da nossa irmã Evelyn. Ele viu. E ele contaria."
    hamp aflito "{i}Eu não sei de nada! Eu não ia contar nada pra ninguém! Eu não sei de nada!{/i}"
    luiz neutro "Ah, não? E a marca na sua perna, Hampton?"
    hamp aflito "{i}E-eu já tinha essa marca. Não foi de agora. Foi da guerra.{/i}"
    luiz sorriso "Pois bem. Agora eu lhe dou uma nova."
    $ som("grito")
    show sangue
    with piscar_vermelho
    hide sangue
    if persistent.suavizar:
        sonho "Você fecha os olhos no sonho. Mesmo assim, ouve."
    else:
        sonho "Luiz desenha um símbolo no peito de Hamp com a ponta de um sabre antigo. Você não olha. Ouve."
    sonho "E o mesmo símbolo aparece, em tempo real, queimando sozinho, em todos os estandartes da nave."
    luiz neutro "Esta dor vai passar. O seu sacrifício será digno. A recompensa do juízo final."
    $ anotar("p_hamp")
    hide hamp
    hide luiz
    show sombra a as sombra1 at tremula:
        xalign 0.12 yalign 1.0 zoom 0.5
    show sombra b as sombra2 at tremula:
        xalign 0.37 yalign 1.0 zoom 0.5
    show sombra c as sombra3 at tremula:
        xalign 0.63 yalign 1.0 zoom 0.5
    show sombra d as sombra4 at tremula:
        xalign 0.88 yalign 1.0 zoom 0.5
    with lento
    $ som("sussurros")
    sonho "E todos ali tiram os sobretudos ao mesmo tempo."
    sonho "Por baixo, não há gente. Há sombras. Sussurradores. Com o rosto dos seus vizinhos."
    sonho "Eles comemoram. Um som de festa de bairro, debaixo d'água."
    sonho "Você aproveita a euforia e sai de costas. Ninguém percebe."
    scene bg mata noite
    with tr_onda
    sonho "Você corre. Corre para bem longe."
    if sonhador_iii == "cul":
        sonho "E percebe que o seu colete de bombinhas não seria suficiente. Nem perto disso."
    sonho "O céu fica vermelho. Os ventos sopram. E você sabe, do jeito que só se sabe em sonho:"
    show ceu_vermelho:
        alpha 0.5
    with lento
    sonho "o próximo dia vai ser mais que um dia."
    $ perder_sanidade(2)
    $ roupa_chuva = False
    call acorde("Então você... acorda.")
    return

default blocos_dia3 = 4
default nome_marca = ""
default marca_vista = False
default porao_ok = False
default ouviu_capela = False
default sonhador_iii = ""
default olhos_iii = ""
default nome_iii = ""
