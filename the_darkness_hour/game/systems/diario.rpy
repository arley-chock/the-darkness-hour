## diario.rpy
## Diario / Codex: pistas, traducoes do latim e perfis, liberados conforme a
## historia avanca.   $ anotar("lat_unus")

init -12 python:

    CATEGORIAS = [("pistas", "Pistas"), ("latim", "Latim"), ("perfis", "Perfis")]

    ## id -> (categoria, titulo, texto)
    DIARIO = {
        ## ----------------------------------------------------------- latim
        "lat_unus": ("latim", "Unus multorum, tot mortes",
            "\"Um dentre muitos, tantas mortes.\"\n\nCarta achada na doca do Budd Lake na noite em que Clarice Winston morreu. O sangue ainda estava fresco. Queimou na mão do xerife Mike, numa chama que não esquentava."),
        "lat_sivis": ("latim", "Si vis adsequi inferno, exi lucem",
            "\"Se queres alcançar o inferno, abandona a luz.\"\n\nCarta branca sobre a mesa da diretoria, às sete da noite, com a luz acesa numa sala que deveria estar vazia. Também queimou."),
        "lat_nosce": ("latim", "Conhece-te a ti mesmo",
            "Nosce te ipsum.\n\nA diretora Hart disse isso ao xerife Mike antes de expulsá-lo da sala. Não soou como conselho. Soou como alguém que sabe de alguma coisa."),
        "lat_pace": ("latim", "Ut ille in pace",
            "\"Que ele descanse em paz.\"\n\nO Padre Luiz disse isso no corredor do hospital ANTES de o médico sair do quarto. Tyler perguntou o que queria dizer. O padre sorriu."),
        "lat_urere": ("latim", "Urere, urere, dea, projice aquam tuam",
            "\"Queima, queima, deusa, lança tua água.\"\n\nInterferência nos alto-falantes da loja de discos. A voz no meio do chiado era a da diretora Hart... que já estava morta."),
        "lat_illa": ("latim", "Ut illa in pace",
            "\"Que ela descanse em paz.\"\n\nNo filme da matinê, é com estas palavras que a heroína fecha o rito. \"Illa\", ela. Não \"ille\"."),
        "lat_vide": ("latim", "Vide quid tu vides",
            "\"Vê o que tu vês.\"\n\nTyler Williams, com um rifle e um livro romano no banco de trás, antes de sumir na estrada."),

        ## ---------------------------------------------------------- pistas
        "p_clarice": ("pistas", "I — A noite de Clarice",
            "Verão de 1990, 03:15. Clarice Winston liga para a delegacia: tem alguém na casa dela.\n\nMoedas sobre os olhos. Galhos. Uma TV ligada num documentário sobre Roma Antiga que não estava na programação. E um \"I\" na parede.\n\nHampton chegou primeiro. Atirou em alguma coisa. \"Não era humano, Mike.\""),
        "p_cacada": ("pistas", "A caçada",
            "Polícia, cães e moradores armados seguiram o rastro até o Budd Lake. Meses de busca.\n\nNada. Só a carta na doca."),
        "p_sonho_i": ("pistas", "O sonho das velas vermelhas",
            "Um lugar escuro, velas vermelhas, estandartes de madeira com um brasão em latim. Depois, folhagens. Depois, um quarto... e a mão de quem sonha escrevendo um \"I\" com sangue.\n\nPor que eu sonharia isso do lado de DENTRO?"),
        "p_macbel": ("pistas", "O aviso da Reverenda",
            "A aula era sobre Lutero. Virou um sermão contra a Capela Romana da Elm Street: \"Aquilo não é igreja. É uma porta. E alguém está batendo.\""),
        "p_diretoria": ("pistas", "A luz na diretoria",
            "A diretora sai às 17h. Às 19h havia uma figura na janela e a luz acesa. Quando chegamos ao corredor, a luz apagou. Na sala, ninguém. Só a carta."),
        "p_sonho_barco": ("pistas", "O sonho do barco",
            "Quem abre a carta sonha: a chama carmesim, uma noite no Budd Lake, sombras de pé na margem. Quem sonha está sentado num barco. E, do fundo do lago, algo olha de volta."),
        "p_briga": ("pistas", "Mike contra a diretora",
            "Ela anunciou que o toque de recolher podia acabar. Mike a levou para a diretoria e a conversa virou briga: livros no chão, troféus derrubados.\n\n\"Não vou deixar essas crianças correrem risco com um maníaco à solta.\" Estranho: ele parecia mais com medo DELA do que do maníaco."),
        "p_sussurradores": ("pistas", "Sussurradores Sombrios",
            "Sombras compridas, de forma humana, olhos pretos. Não são sólidas: golpe comum atravessa metade delas. Sussurram com a voz de quem a gente ama.\n\nE têm o tamanho, o jeito de andar, até a postura de gente conhecida da cidade."),
        "p_pagina": ("pistas", "A página rasgada",
            "Caiu de dentro de uma sombra quando ela se desfez. Papel velho, tinta marrom:\n\n\"...e só depois de abandonada a luz é que o fogo responde.\"\n\nParece instrução. De quê?"),
        "p_sonho_ii": ("pistas", "II — O sonho do lago",
            "Três da manhã. A diretora sai pela porta dos fundos da Capela Romana e desce até o Budd Lake. Quem sonha vai atrás. Ela se vira: \"Olá. Por aqui a essas horas?\"\n\nDepois: a árvore, o \"II\"... e um reflexo na água com o rosto de quem sonha.\n\n\"Você cometeu um erro. Ele agora sabe quem você é.\""),
        "p_ursos": ("pistas", "Não foram ursos",
            "Versão oficial: a diretora Hart foi atacada por um urso perto do lago.\n\nOs ursos de Harrison são vistos do OUTRO lado, depois da serraria. Daquele lado do lago nunca houve um."),
        "p_marca": ("pistas", "A Marca",
            "Quem tocou o \"II\" na árvore viu o lago se abrir: uma mulher belíssima, alta demais, e o céu ficando vermelho. Acordou com um sinal na palma da mão.\n\nArde perto do que não é deste mundo. Dói... mas avisa."),
        "p_amuleto": ("pistas", "O amuleto de Mac Bel",
            "Um círculo cortado por uma linha sinuosa. \"Trouxe do Vietnã. Uma enfermeira aprende cedo que nem todo ferimento é no corpo. Usem. Protege a cabeça dos sonhos.\""),
        "p_mapa_antigo": ("pistas", "O mapa antigo",
            "Gravura do século passado, do baú da paróquia luterana. A cidade é meia dúzia de ruas. No morro da Elm Street não há capela nenhuma: só uma cruz riscada e uma palavra, PORTA.\n\nOs fundadores sabiam."),
        "p_capela": ("pistas", "Tyler na porta da capela",
            "Tyler esmurrava a porta do Padre Luiz, sem farda. \"Só quero conversar, velho!\" Ninguém abriu. Quando nos viu, virou o Tyler de sempre, piada pronta.\n\nMas a mão dele estava tremendo."),
        "p_porao": ("pistas", "O porão da capela",
            "Estandartes vermelhos enrolados, velas, um livro de registro. Três linhas preenchidas:\n\nI — a que guarda as chaves do mercado.\nII — a que guarda as chaves da escola.\nIII — o justiceiro.\n\nE mais sete linhas em branco."),
        "p_filme": ("pistas", "A Deusa do Lago Tenebroso",
            "Matinê especial, filme B. Uma deusa das sombras dorme num lago; uma cidade a alimenta para ser poupada. Bela, alta, distorcida, olhos vermelhos... igual à visão.\n\nNo fim, a heroína fecha o rito com as ÚLTIMAS palavras: \"ut illa in pace\"."),
        "p_disco": ("pistas", "A interferência",
            "Todos os alto-falantes da loja de discos chiaram ao mesmo tempo. No meio do ruído, a voz da diretora: \"urere, urere, dea, projice aquam tuam\". E, mais baixo, contando: \"o terceiro... o terceiro...\""),
        "p_diagrama": ("pistas", "O diagrama da Henry",
            "A Henry não acredita em fantasma. Acredita em ressonância. \"Se uma frase faz o lago vibrar, outra coisa pode segurar a frase no ar.\" Ela rabiscou um ressonador de sucata. Pode salvar um verso errado."),
        "p_delegacia": ("pistas", "O luto do xerife",
            "Mike e Evelyn Hart estudaram juntos. Turma de 71: os dois levaram os Hornets às finais estaduais. \"Talvez... aquilo não fossem ursos.\"\n\nEle disse isso olhando para a própria mão."),
        "p_hamp": ("pistas", "III — O justiceiro",
            "No sonho, a nave da capela cheia. Hamp amarrado. O Padre Luiz o apresenta: \"Este é o justiceiro. Estava na noite de Clarice e na noite da diretora.\"\n\nA marca desenhada nele se repete, sozinha, em todos os estandartes. E quando os fiéis tiram os casacos... são sombras. São os vizinhos."),
        "p_diario": ("pistas", "O diário do fundador",
            "Harrison fez um pacto. Num inverno de fome, os fundadores acordaram a coisa do lago e pagaram em vidas para serem poupados. Dez vidas por ciclo. Quando os pagamentos pararam, ela começou a acordar sozinha.\n\nO rito de contenção tem quatro versos. \"Primeiro nomeia-se a dívida.\" O resto da página foi arrancado."),

        ## ---------------------------------------------------------- perfis
        "pf_mike": ("perfis", "Xerife Mike Thompson",
            "Michael \"Mike\" Thompson. Bom policial, todo mundo diz. Armador dos Hornets em 71. Fica vermelho quando o Tyler faz piada.\n\nFoi na mão dele que a primeira carta queimou."),
        "pf_hamp": ("perfis", "Hampton, o \"tio Hamp\"",
            "Quinze anos de polícia. Depois da noite de Clarice, devolveu a arma e virou segurança da Harrison High. Ranzinza, protetor.\n\n\"Não façam nada que o velho tio Hamp faria.\""),
        "pf_tyler": ("perfis", "Tyler \"Ty\" Williams",
            "Segundo no comando do turno da noite. Brincalhão, piada de guaxinim, estilingue da sorte no bolso.\n\nAnda fazendo perguntas demais na porta da Capela Romana."),
        "pf_macbel": ("perfis", "Reverenda Mac Bel",
            "Margaret \"Mac\" Bel. Enfermeira de combate no Vietnã, hoje pastora da paróquia luterana e professora de religião. Sobretudo comprido, voz de quem já deu ordem debaixo de fogo.\n\nNão confia na Capela Romana."),
        "pf_luiz": ("perfis", "Padre Luiz",
            "Líder da Capela Romana da Elm Street. Chegou há menos de um ano. Fala manso, cita latim, quase não sai.\n\nTem uma marca na perna, dizem."),
        "pf_diretora": ("perfis", "Diretora Evelyn Hart",
            "Diretora da Harrison High. Capitã do time feminino dos Hornets em 71. Queria acabar com o toque de recolher.\n\nMarca \"II\"."),
        "pf_clarice": ("perfis", "Clarice Winston",
            "Gerente do shopping, cargo herdado do pai. Sensata, carismática, campeã de queda de braço do bar do Hampton.\n\nMarca \"I\"."),
        "pf_agatha": ("perfis", "Agatha, a velha caçadora",
            "Dona da loja de penhores ao lado da capela. Caçou alce a vida inteira. Excêntrica é pouco. Só aceita dobrão romano.\n\n\"Atire para matar.\""),
        "pf_henry": ("perfis", "Henry",
            "Henrietta \"Henry\" Cole, faz-tudo da loja de ferramentas. Conserta qualquer coisa com parafuso e explica tudo com física."),
        "pf_umbra": ("perfis", "Umbra",
            "A deusa das sombras do Budd Lake. Bela, alta, distorcida, olhos vermelhos. Quando ela sobe, o céu fica vermelho.\n\nNão se mata. Contém-se."),
        "pf_grupo": ("perfis", "O grupo improvável",
            "Cinco veteranos do último ano que não tinham nada em comum além da detenção: o esportista, o cultista, a cientista, a campista e o zombador.\n\nAgora têm um segredo."),
    }

    def anotar(eid, avisar=True):
        """Libera uma entrada no diario (uma vez so)."""
        if eid in DIARIO and eid not in store.diario:
            store.diario.append(eid)
            store.diario_novos.append(eid)
            if avisar:
                som("caneta")
                renpy.notify("Diário atualizado: " + DIARIO[eid][1])

    def entradas(categoria):
        return [e for e in store.diario if DIARIO[e][0] == categoria]


default diario = []
default diario_novos = []
