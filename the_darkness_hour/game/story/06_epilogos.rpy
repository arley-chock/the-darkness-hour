## 06_epilogos.rpy
## Os tres finais e os epilogos dos cinco sonhadores.

label final_decidir:
    if aceitou_escuridao or resultado_umbra == "derrota":
        jump final_escuridao
    if feitico_completo and sombras_libertadas >= 4 and total_pistas() >= 4:
        jump final_verdadeiro
    if not feitico_completo and total_pistas() <= 1:
        jump final_escuridao
    jump final_sacrificio


## ===================================================== 1. VERDADEIRO ===
label final_verdadeiro:
    $ registrar_final("Vide quid tu vides")
    scene bg quebra_mar noite
    camera at tom_umbra
    show umbra
    $ musica("sonho")
    "A coisa que brilhava dentro de Umbra se solta."
    "Não é um coração. É uma luz pequena e quente, que sobe devagar como uma lanterna de papel."
    "E, junto dela, sobem outras. Dezenas. Centenas. Todos os pagamentos de todos os ciclos, voltando para casa."
    umbra "{i}Vocês... nomearam a dívida.{/i}"
    umbra "{i}Uma dívida nomeada... pode ser paga.{/i}"
    hide umbra
    with lento
    $ som("agua")
    "Ela afunda. Não como quem foge. Como quem se deita."
    "O Padre Luiz corre para a água gritando, tentando segurá-la. A água se fecha sobre ele como uma mão."
    "O xerife Mike fica parado na margem, de joelhos, olhando o rosário partido na palma."
    mike triste "Eu só queria que nada tocasse Harrison."
    "Ele entra no lago andando. Ninguém consegue segurá-lo. A dívida é cobrada de quem a fez."
    $ limpar_palco()
    $ clima()
    camera
    scene bg margem dia
    with despertar
    $ musica("final")
    "E o sol volta."
    "O disco negro escorrega de cima dele e a luz cai sobre o Budd Lake como se alguém tivesse acendido o mundo."
    $ clima("chuva")
    $ ambiente("chuva")
    "E então, do nada, com o céu limpo, começa a chover. Uma chuva fina, morna, nebulosa."
    show cg guarda_chuva
    with lento
    "Vocês cinco ficam ali, encharcados, rindo e chorando ao mesmo tempo."
    hide cg
    with dissolve
    "A cidade, depois, vai dizer que foi uma peça da escola. Um trote de veteranos que saiu do controle. Um vazamento de gás no lago."
    "Até o final da tarde."
    $ clima()
    $ ambiente(None)
    scene bg capela tarde
    with tr_horizonte
    $ som("explosao")
    with vpunch
    "Quando a Capela Romana da Elm Street explode."
    "Uma bola de fogo, um estrondo que quebra janelas até a Main Street. Ninguém lá dentro. Só os estandartes, o livro de registro, a porta."
    "A velha Agatha, da loja de penhores ao lado, morre de infarto com o estrondo, sentada na cadeira de balanço, de cachimbo na boca."
    "Dizem que estava sorrindo."
    "A cidade acha que foi um atentado. Alguns acusam a paróquia luterana. A Reverenda Mac Bel é acordada por vizinhos nervosos batendo na porta e passa o resto do dia explicando à polícia estadual que estava dormindo."
    "Ela estava. Vocês sabem quem não estava."

    ## Tyler e o livro romano.
    $ onde("Saída da cidade", "18:40")
    scene bg estrada tarde
    with tr_horizonte
    $ musica("misterio")
    "No fim da tarde, vocês pedalam até a saída da cidade. Não combinaram. Simplesmente foram."
    "Parado no acostamento, com o porta-malas aberto, está o carro do Tyler. Ele carrega caixas da delegacia para dentro. O braço esquerdo está enfaixado."
    "No banco de trás: um rifle de alto calibre. E um livro antigo, de couro, com letras romanas douradas na capa."
    show cg livro_umbra
    with lento
    pause 1.2
    hide cg
    with dissolve
    tyler sorriso "Ora. A gangue da biblioteca."
    tyler neutro "Vocês foram muito bem. Melhor do que a maioria dos adultos que eu conheci nessa profissão."
    menu:
        "O que você pergunta?"

        "\"Era você na mata.\"":
            tyler sorriso "Eu não sei do que você está falando. Eu estava cuidando de um incêndio do outro lado da cidade."
            "Ele ajeita a faixa do braço sem nenhuma pressa."
        "\"Quem é você de verdade?\"":
            tyler neutro "Um policial do turno da noite. E mais um monte de coisa que não cabe numa ficha."
        "\"Para onde você vai?\"":
            tyler aflito "Para onde tiver outro lago. Sempre tem outro lago."
    tyler neutro "Uma última coisa, sonhadores."
    $ anotar("lat_vide")
    tyler sorriso "Vide quid tu vides."
    "Vê o que tu vês."
    $ limpar_palco()
    "Ele fecha o porta-malas, entra no carro e acelera até a placa da cidade."
    scene bg estrada noite
    with lento
    "E o carro se dissolve no breu, sem barulho de motor, como se nunca tivesse estado ali."
    jump epilogos


## ===================================================== 2. SACRIFICIO ===
label final_sacrificio:
    $ registrar_final("O sacrifício")
    scene bg quebra_mar noite
    camera at tom_umbra
    show umbra
    $ musica("tristeza")
    "Umbra está caída na água rasa, ferida, mas não vencida. A coisa dentro dela ainda brilha. O rito não foi fechado."
    umbra "{i}Vocês me machucaram. Ninguém me machucava há trezentos anos.{/i}"
    umbra "{i}Mas a conta ainda está aberta. Alguém tem que pagar.{/i}"
    hide umbra
    with dissolve
    "O diário do fundador está aberto na lama, na última página que sobrou:"
    call mostrar_carta("\"Se o rito falhar, que um entre na água\ncom o livro aberto, de livre vontade.\nUm dentre muitos, por todos.\"")
    hide screen carta
    with dissolve
    $ sacrificio_amigo = melhor_amigo()
    $ nome_sacrificio = nome_de(sacrificio_amigo)
    if afinidade[sacrificio_amigo] >= 7:
        amigo triste "Eu vou."
        "[nome_sacrificio] já está com o diário na mão antes que você entenda o que está acontecendo."
        amigo triste "Não discute comigo. Você me ouviu quando ninguém ouvia. Agora me deixa fazer isso."
        menu:
            "O que você faz?"

            "Deixar [nome_sacrificio] ir.":
                $ sacrificado = sacrificio_amigo
            "Arrancar o diário da mão dele e ir no lugar.":
                $ sacrificado = protagonista
    else:
        "Ninguém se mexe. Todos olham para o diário. E então todos olham para você."
        "Você entende. Você foi quem começou tudo isso."
        $ sacrificado = protagonista

    if sacrificado == protagonista:
        "Você pega o diário. Ele está frio e pesado como pedra molhada."
        "Os outros gritam o seu nome. Você não olha para trás, porque se olhar, não vai conseguir."
        "A água sobe pelos joelhos. Pela cintura. Pelo peito."
        "Você lê em voz alta. Os versos que você sabe, e os que não sabe você inventa."
        "Umbra hesita. Ela olha para você como quem olha para um presente que não pediu."
        "E então ela abre os braços. E você entra neles."
        scene preto
        with lento
        "Silêncio."
    else:
        "[nome_sacrificio] entra no lago com o diário aberto, lendo em voz alta. A voz não treme. Só no final."
        "Umbra hesita na sua fúria. O Padre Luiz grita, tentando impedir. Tarde demais."
        "A água se fecha sobre [nome_sacrificio] sem barulho nenhum."
        $ som("agua")
        "E Umbra afunda junto, uivando de raiva, puxada de volta para as profundezas."
        "Luiz e Mike fogem pela mata, amaldiçoando a cidade. Ninguém vai atrás deles."
        scene preto
        with lento
        "Um silêncio mortal se espalha pelo Budd Lake."

    camera
    $ musica("tristeza")
    scene bg margem dia
    with despertar
    "O eclipse passa. O sol volta. A cidade respira aliviada, sem saber do horror que foi evitado."
    show cg lembranca
    with lento
    if sacrificado == protagonista:
        "No funeral discreto, quatro jovens ficam na beira do lago até escurecer. Cada um deixa uma coisa na água."
        "Um taco de beisebol. Um walkman. Um canivete. Uma piada escrita num guardanapo, que ninguém tem coragem de ler em voz alta."
        "Harrison nunca soube o seu nome. Os quatro nunca esqueceram."
    else:
        "No funeral discreto, vocês ficam na beira do lago até escurecer. Cada um deixa uma coisa na água."
        "Você deixa o amuleto de Mac Bel. [nome_sacrificio] ia querer que alguém lá embaixo tivesse proteção contra os sonhos."
    hide cg
    with lento
    "Umbra está adormecida outra vez. Mas o diário diz \"por ciclo\". E todo ciclo, um dia, recomeça."
    "Vocês prometem manter a vigília."
    scene bg estrada tarde
    with tr_horizonte
    "Na saída da cidade, no fim da tarde, vocês ainda veem o carro do Tyler acelerando até a placa da cidade. O braço esquerdo enfaixado. Um livro romano no banco de trás."
    "Ele não para. Só levanta dois dedos do volante, num cumprimento."
    $ anotar("lat_vide", False)
    "E some no breu."
    jump epilogos


## ===================================================== 3. ESCURIDAO ====
label final_escuridao:
    $ registrar_final("Escuridão eterna")
    $ limpar_palco()
    $ clima()
    camera at tom_umbra
    scene bg quebra_mar noite
    show ceu_vermelho:
        alpha 0.6
    show umbra
    with lento
    $ musica("umbra")
    umbra "{i}Shhh. Está tudo bem agora.{/i}"
    umbra "{i}Vocês lutaram tanto. Estão tão cansados.{/i}"
    "O eclipse não passa."
    "O disco negro fica parado no céu e a borda de fogo vai se apagando, devagar, como brasa de cigarro."
    hide umbra
    scene bg rua_comercio noite
    with lento
    "A escuridão desce do lago pela Main Street. Entra pelas frestas. Apaga os postes, um por um."
    "As pessoas saem de casa sorrindo, de olhos pretos, e caminham para a água."
    scene bg escola noite
    with lento
    "A Harrison High. A lanchonete da Marina. O fliperama. O cinema."
    "Tudo vira sombra. Tudo vira sussurro."
    scene preto
    with lento
    "Harrison é engolida inteira, e ninguém de fora nunca percebe. No mapa do estado, ela continua lá. Só não atende mais o telefone."
    $ musica("sonho")
    pause 1.0
    show screen frase_central("Durma, sonhador. Para sempre.", "#e0584a")
    with lento
    pause 2.5
    hide screen frase_central
    with lento
    $ musica(None)
    camera
    if not autoteste:
        "{i}(Há outros finais. Talvez, se você nomear a dívida inteira e libertar quem ainda pode ser libertado...){/i}"
    return


## ===================================================== EPILOGOS ========
label epilogos:
    $ limpar_palco()
    $ clima()
    $ ambiente(None)
    camera
    $ hud_visivel = False
    $ musica("final")
    scene preto
    with lento
    show screen frase_central("Anos depois", "#fdf5cc")
    with lento
    pause 1.4
    hide screen frase_central
    with lento
    $ musica("final")

    if sacrificado != "esp":
        scene bg quadra noite
        with tr_horizonte
        "[S_esp] se torna um astro do basquete. Michigan State, depois o profissional. Em toda entrevista, perguntam do número 23 tatuado no pulso."
        "Nunca explica que não é o número da camisa. É a data daquela semana."
    if sacrificado != "cul":
        scene bg anfiteatro noite
        with tr_horizonte
        "[S_cul] se muda para a Califórnia e forma uma banda de rock. O primeiro disco se chama {i}Illa{/i}."
        "Toca sempre de olhos fechados. Diz que, de olhos abertos, ainda vê o lago."
    if sacrificado != "cie":
        scene bg faculdade dia
        with tr_horizonte
        "[S_cie] vai para Boston e dedica a vida a estudar o paranormal. Os colegas riem do laboratório de \"ressonância de fenômenos anômalos\"."
        "Param de rir quando o gravador dela registra uma frequência de onze segundos num lago do Maine."
    if sacrificado != "cam":
        scene bg riacho dia
        with tr_horizonte
        "[S_cam] segue uma vida tranquila, até ser convocada para servir no Afeganistão."
        if quem_tem_marca == "cam":
            "Lá, a Marca na palma arde de um jeito diferente. Guia até cavernas, até cofres esquecidos, até tesouros enterrados que ninguém mais encontra."
        else:
            "Lá, ela tem um faro estranho para o que está enterrado. Cavernas, cofres esquecidos, tesouros que ninguém mais encontra. Ela diz que aprendeu no Budd Lake."
    if sacrificado != "zom":
        scene bg estudio noite
        with tr_horizonte
        "[S_zom] vira apresentador de um famoso programa de comédia na TV, sábado à noite."
        "Toda temporada tem um esquete sobre um xerife que fica vermelho com piada de guaxinim. Ninguém entende. Quatro pessoas no mundo choram de rir."

    scene bg lanchonete noite
    with lento
    show cg caderno
    with lento
    if final_obtido == "Vide quid tu vides":
        "Até hoje, vocês se encontram. Uma vez por ano, na mesa do canto da Lanchonete da Marina."
        "Para lembrar. Para trocar recortes de jornal sobre lagos estranhos. E para estar prontos."
    else:
        "Até hoje, os que ficaram se encontram. Uma vez por ano, na mesa do canto da Lanchonete da Marina, com uma cadeira vazia."
        "Para lembrar. Para vigiar. E para estar prontos."
    hide cg
    with lento

    ## O gancho final.
    scene bg ponte noite
    with lento
    $ musica("sombras")
    $ ambiente("noite")
    "Porque o mal não acaba. Ele só muda de endereço."
    "Muito longe dali, numa cidadezinha do interior dos Países Baixos, alguém caminha sozinho pelas ruas de pedra, à noite, ao lado de um canal escuro."
    "A água está morna demais para a estação."
    "E, lá no fundo, algo abre os olhos."
    show olho_vermelho as olho1:
        xalign 0.47 yalign 0.6 zoom 1.0
    show olho_vermelho as olho2:
        xalign 0.53 yalign 0.6 zoom 1.0
    with lento
    pause 1.0
    scene preto
    with lento
    $ ambiente(None)
    apresentador "Pois bem."
    apresentador "É aí que vocês, sonhadores..."
    show screen frase_central("...acordam.", "#fac371")
    with lento
    pause 2.5
    hide screen frase_central
    with lento
    $ musica(None)
    show screen creditos
    with lento
    pause 6.0
    hide screen creditos
    with lento
    return

screen creditos():
    zorder 80
    add Solid("#05070d")
    vbox:
        xalign 0.5
        yalign 0.45
        spacing 22
        text "THE DARKNESS HOUR" style "painel_titulo" size 72 color "#fdf5cc" xalign 0.5
        text ("Final: " + final_obtido) style "painel_texto" color "#fac371" xalign 0.5
        null height 20
        text "História original: A.N.V." style "painel_sub" xalign 0.5
        text "Arte em pixel, interface e parte do áudio: Everyday Life — DadddyDarko" style "painel_sub" xalign 0.5
        text "Feito com Ren'Py" style "painel_sub" xalign 0.5
        null height 20
        text "Obrigado por sonhar com a gente." style "maquina" xalign 0.5

default sacrificio_amigo = ""
default nome_sacrificio = ""
