## 05_dia4_final.rpy
## Dia 4 — Wake up, little dreamers. Eclipse, os Fanaticos, as Dez Sombras,
## a revelacao de Mike e Umbra.

label dia4:
    $ capitulo = "dia4"
    $ dia_titulo = "Dia 4"
    $ roupa_chuva = False
    call capitulo("Dia 4", "Wake up, little dreamers")

    $ onde("Casa", "08:00")
    camera at tom_eclipse
    scene bg quarto noite
    with lento
    show screen frase_central("Bom dia, Harrison... ou boa noite?", "#fdf5cc")
    with lento
    pause 1.6
    hide screen frase_central
    with lento
    $ musica("sombras")
    $ ambiente("noite")
    "São oito da manhã."
    "Mas está de noite."
    "O sol devia estar no céu. Tudo devia estar claro, com cheiro de café e grama cortada."
    scene bg rua noite
    with tr_horizonte
    "Na rua, as pessoas saem para o trabalho e param na calçada, olhando para cima, horrorizadas."
    "Lá no alto, onde o sol deveria estar, há um disco negro com uma borda de fogo vermelho."
    "Alguns dizem que é o eclipse. Outros sentem que é o prenúncio do fim dos tempos."
    $ som("telefone")
    "O telefone de casa toca. É o Tyler."
    tyler aflito "Escuta. Não tenho tempo. A viatura do Hamp foi achada na beira do lago, de porta aberta. Ele não está lá."
    tyler neutro "O Mike mandou todo mundo para o outro lado da cidade. Todo mundo. Não tem ninguém no lago agora além deles."
    tyler bravo "Eu sei que vocês vão. Eu sei, porque eu iria. Então pelo menos vão juntos."
    tyler neutro "E se ouvirem tiro vindo da mata... não corram na direção dele."
    $ limpar_palco()
    "Ele desliga."
    "Não há tempo a perder, sonhadores. Ajam como nunca. Vão até onde o acesso ao submundo levar vocês."
    "Levantem. E andem."

    ## --------------------------------------------------- os cinco ------
    $ onde("Main Street", "08:20")
    scene bg rua_comercio noite
    with tr_lanterna
    $ musica("misterio")
    "Vocês se encontram na esquina da Main Street, de bicicleta, sem combinar. Os cinco. Ninguém precisou ligar."
    esp neutro "Eu trouxe o taco. E três barras de cereal. Foi o que deu."
    cie neutro "Pilhas, gravador, a fita, o diagrama da Henry montado com sucata. Não me perguntem se funciona."
    cam neutro "Corda, lanterna, canivete. E eu sei a trilha que não passa pela doca."
    cul aflito "Eu não dormi. Eu ouvi ela me chamando a noite inteira."
    zom sorriso "E eu trouxe o meu charme natural. Vamos morrer, mas vamos morrer engraçados."
    $ limpar_palco()
    "E no meio da rua, sob o sol negro, como numa cena de faroeste, eles estão esperando."
    show fanatico as fan1:
        xalign 0.1 yalign 1.0 zoom 0.5
    show fanatico as fan2:
        xalign 0.3 yalign 1.0 zoom 0.55
    show fanatico as fan3:
        xalign 0.5 yalign 1.0 zoom 0.6
    show fanatico as fan4:
        xalign 0.7 yalign 1.0 zoom 0.55
    show fanatico as fan5:
        xalign 0.9 yalign 1.0 zoom 0.5
    with lento
    "Cinco. Não um, não três. Cinco cultistas de sobretudo, enfileirados de uma calçada à outra."
    "Bastões de madeira cravejados de pedras vermelhas. Escudos de madeira pintados com o círculo cortado pela linha sinuosa."
    fanatico "Boas novas, Harrison! A Deusa da forma, UMBRA, subiu das profundezas do lago!"
    "Nas janelas, cortinas se fecham. Alguns vizinhos olham horrorizados. Outros, com medo. Vários... curiosos."
    fanatico "Não há mais nada que possa ser feito, crianças. As ações de vocês vão custar o preço das suas vidas."
    zom neutro "...Tá. Isso foi bem dramático."
    esp bravo "Bem. Hora da porrada."
    scene bg rua_comercio noite
    call combate("fanaticos")
    scene bg rua_comercio noite
    with dissolve
    "O último fanático cai de joelhos e o escudo de madeira racha ao meio sobre o asfalto."
    "Debaixo dos capuzes, rostos conhecidos. O dono do posto. A moça da farmácia. O carteiro, o senhor Pruitt, chorando sem saber por quê."
    cie aflito "Eles não sabem onde estão. Olha os olhos deles."
    cam neutro "Ela estava usando eles. Como luvas."
    "Os fanáticos ficam sentados no meio da rua, como quem acorda de um sonho ruim."
    "Vocês não ficam para explicar."
    $ curar_grupo(2)

    ## --------------------------------------------- as dez sombras ------
    $ onde("Budd Lake", "08:50")
    scene bg mata noite
    with tr_onda
    $ ambiente("lago")
    "A trilha dos pinheiros. A lama ainda mole da chuva de ontem."
    scene bg margem noite
    with tr_onda
    $ musica("sombras")
    "E na margem do Budd Lake, de pé, olhando para a água, esperando..."
    show sombra a as sombra1 at tremula:
        xalign 0.05 yalign 1.0 zoom 0.4
    show sombra b as sombra2 at tremula:
        xalign 0.2 yalign 1.0 zoom 0.42
    show sombra c as sombra3 at tremula:
        xalign 0.35 yalign 1.0 zoom 0.4
    show sombra d as sombra4 at tremula:
        xalign 0.5 yalign 1.0 zoom 0.44
    show sombra e as sombra5 at tremula:
        xalign 0.65 yalign 1.0 zoom 0.4
    show sombra a as sombra6 at tremula:
        xalign 0.8 yalign 1.0 zoom 0.42
    show sombra c as sombra7 at tremula:
        xalign 0.95 yalign 1.0 zoom 0.4
    with lento
    "...as mesmas sombras. Só que agora são dez."
    "Dez vizinhos. Dez pessoas que alguém amava."
    if tem_marca:
        "A Marca na sua mão queima como brasa. E, pela primeira vez, você entende o que ela está dizendo: essas sombras não são inimigas. São reféns."
    elif quem_tem_marca:
        da_marca aflito "A Marca. Ela está me dizendo uma coisa. Essas sombras não são inimigas. São reféns."
    else:
        cul aflito "Escutem. Eles estão pedindo ajuda. Os sussurros. Estão pedindo socorro."
    macbel_voz "{i}Não fujam. Libertem-nas.{/i}"
    "Vocês olham em volta. Não há ninguém. Mas o amuleto de Mac Bel está quente."
    "Boa sorte, sonhadores."
    scene bg margem noite
    call combate("sombras")
    scene bg margem noite
    with dissolve
    if sombras_libertadas > 0:
        $ curar_grupo(3)
        $ ganhar_sanidade(2)
        show sombra boa as boa1 at tremula:
            xalign 0.3 yalign 1.0 zoom 0.45
        show sombra boa as boa2 at tremula:
            xalign 0.7 yalign 1.0 zoom 0.45
        with lento
        "As sombras libertadas não vão embora. Ficam por perto, azuladas, como reflexo de lua."
        "Uma delas toca o seu ombro. Uma onda de calor atravessa o corpo e a dor das pancadas some."
        "Vocês foram curados pelas sombras que restaram. As boas."
        sombra "{i}Obrigado. Eu era o Pruitt. Eu entregava a correspondência de vocês.{/i}"
        sombra "{i}Ela está subindo. Não olhem só para ela. Olhem para o que brilha dentro.{/i}"
        hide boa1
        hide boa2
        with lento
    if sombras_destruidas >= 6:
        "Das sombras que vocês destruíram, não sobra nada. Nem fumaça. Você tenta não pensar em quem elas eram."
        $ perder_sanidade(1)

    ## ------------------------------------------------ Umbra e Mike -----
    $ musica("umbra")
    $ som("agua")
    scene bg quebra_mar noite
    with vpunch
    camera at tom_umbra
    $ clima("nevoa")
    "O lago começa a ferver."
    "Não de calor. De dentro para fora, como se algo enorme estivesse respirando lá embaixo."
    show ceu_vermelho:
        alpha 0.35
    show umbra
    with lento
    "E ela sobe."
    "Bela. Alta. Distorcida. Os olhos vermelhos, a pele feita de noite."
    "E dentro dela, no lugar onde deveria haver um coração, algo brilha. Uma luz fraca, dourada, presa."
    umbra "{i}Os sonhadores. Os cinco. Vocês vieram sozinhos até a minha porta.{/i}"
    umbra "{i}Que gentileza.{/i}"
    $ som("passo_mata")
    "Passos na lama atrás de vocês. Calmos. Sem pressa nenhuma."
    hide umbra
    with dissolve
    mike sorriso "Eu disse para vocês ficarem em casa, crianças. Eu disse. Duas vezes."
    "O xerife Mike Thompson. De sobretudo. Com um rosário de contas vermelhas enrolado no pulso e o revólver de serviço na mão."
    "Ao lado dele, o Padre Luiz, de braços abertos para o lago."
    $ anotar("pf_mike", False)
    esp surpreso "Xerife? Não. Não, você levou os Hornets às finais. Você... você é o Mike."
    mike neutro "Eu sou o Mike. E eu levei os Hornets às finais. Em 71. No ano em que a gente fez o primeiro pagamento."
    menu:
        "O que você diz ao Mike?"

        "\"Por quê?\"":
            mike triste "Porque o fundador fez uma conta, garoto. Dez vidas por ciclo, e a cidade é poupada. Fome, peste, enchente, guerra. Nada toca Harrison."
            mike neutro "Unus multorum, tot mortes. Um dentre muitos. Ou tantas mortes. Eu escolhi o um."
        "\"Você matou a diretora.\"":
            mike bravo "A Evelyn ia acabar com tudo! Ela fazia parte, desde 71, e ia acabar com tudo porque ficou com medo!"
            mike triste "Conhece-te a ti mesmo. Ela me disse isso. Ela tinha razão. Eu sei exatamente o que eu sou."
        "\"O Tyler sabe. Ele vai te pegar.\"":
            mike rindo "O Ty? O Ty é um bom garoto. Um bom garoto que faz piada de guaxinim."
            mike neutro "O Ty está do outro lado da cidade, cuidando de um incêndio que eu mandei começar."
        "\"Cadê o Hamp?\"":
            mike triste "O Hamp foi o terceiro. Ele atirou em mim na casa da Clarice, sabia? Duas vezes. No peito."
            mike sorriso "Ela não deixou eu morrer. Ela nunca deixa."
    luiz sorriso "Michael. Chega de conversa. As crianças são o resto da conta."
    luiz neutro "Cinco sonhadores. Com os três que já foram, e o justiceiro... Ela fica satisfeita até o próximo século."
    zom bravo "Ótimo. A gente é a sobremesa."
    mike neutro "Não é pessoal, crianças. Vocês não são que nem aquela idiota."
    mike triste "Vocês só estavam no lugar errado. Sonhando o sonho errado."

    ## ------------------------------------------------------ os tiros --
    $ som("tiro")
    with vpunch
    "BANG!"
    "Um tiro vem da mata. Alto, seco, de rifle de caça."
    "Um vulto de capuz, entre os pinheiros, com um rifle no ombro."
    $ som("tiro")
    "Mike gira e atira de volta sem pensar, três vezes. O vulto grita, leva a mão ao braço, e some entre as árvores."
    mike bravo "Quem está aí?! QUEM?!"
    show umbra
    with dissolve
    umbra "{i}...Isso doeu.{/i}"
    "Umbra se encolhe. Há um buraco no ombro dela por onde escorre luz dourada."
    "Ela está enfraquecida. É agora."
    hide umbra
    "A luta começa. Vento, água, sombras, gritos. Vocês resistem por um tempo que parece não acabar."
    $ som("tiro")
    with vpunch
    "BANG! Outro disparo, desta vez mais perto."
    "O homem de capuz, sangrando do braço, de joelho na lama, a três árvores de distância. O assassino implacável."
    "A bala acerta o peito da Deusa, bem no ponto que brilha."
    show umbra
    with piscar_branco
    $ som("grito")
    umbra "{i}AAAAAAAH!{/i}"
    $ som("vento")
    "Umbra sopra o vento do lago e joga todos longe: vocês, Luiz, Mike, o atirador. Quando vocês levantam a cabeça, o capuz sumiu."
    "Mas ela está ferida de verdade agora. Algo dentro dela está rachado."
    "A sorte sorriu para vocês."
    $ curar_grupo(VIDA_MAX)
    $ ganhar_sanidade(3)
    "Vocês se levantam. Doloridos, encharcados, mas de pé. Todos os cinco."
    hide umbra
    scene bg quebra_mar noite
    show umbra
    call combate("umbra")
    $ resultado_umbra = _return
    hide umbra
    return

default resultado_umbra = ""
define macbel_voz = Character("Mac Bel", color="#f0c987", what_italic=True)
