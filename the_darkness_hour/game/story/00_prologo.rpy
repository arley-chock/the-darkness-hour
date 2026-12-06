## 00_prologo.rpy
## Prologo — A Sombra de Harrison. Jogavel como o xerife Mike Thompson.

label prologo:
    $ capitulo = "prologo"
    $ dia_titulo = "Prólogo"
    $ hud_visivel = False

    ## O narrador "de programa de TV" que se interrompe.
    scene bg praia dia
    with lento
    $ musica("calma")
    apresentador "Bem-vindos! Estamos em Harrison, uma pacata cidade no estado de Michigan. O ano é 1990!"
    scene bg margem dia
    with tr_onda
    apresentador "É verão! Os lagos lotam de gente, o sorvete derrete na mão, as bicicletas cruzam a Main Street..."
    scene bg escola dia
    with tr_onda
    apresentador "E grandes coisas estão para acontecer. Principalmente com vocês, é claro: chegou o ano letivo da Harrison High!"
    apresentador "O que esperar do ensino médio numa cidade pacata? Turmas legais, gente gentil, um clima meio nublado, né..."
    scene bg praca tarde
    with tr_onda
    apresentador "...gente morta!"
    $ musica(None, 0.3)
    apresentador "Gente... morta?"
    apresentador "Tem algo errado aqui. Pois bem, sejam todos bem-vindos aooooo..."
    $ som("estatica")
    scene preto
    with vpunch
    apresentador "...Droga. Corta."
    pause 1.0

    call capitulo("Prólogo", "A Sombra de Harrison")

    ## ------------------------------------------------------- delegacia ---
    $ onde("Delegacia de Harrison", "03:15")
    $ ambiente("noite")
    scene bg rua noite
    with lento
    "Passos ecoam na noite. A cidade dorme."
    "O cinema da Main Street ainda pisca o letreiro para ninguém. O McDonald's novo, aberto em junho, já baixou as portas."
    scene bg delegacia noite
    with tr_lanterna
    $ musica("noite")
    "Na delegacia, o ventilador de teto empurra o calor de um lado para o outro."
    "Às 03:15 em ponto, o telefone toca."
    $ som("telefone")
    with vpunch
    voz "{i}BEEEEP.{/i} Alô... Mike? Tem alguém na minha casa."
    mike surpreso "Quem é? Quem está falando?"
    clarice "É a Clarice. Clarice Winston. Mike, por favor, tem alguém andando lá embaixo. Eu ouvi a porta. Eu ouvi... alguém rindo."
    "Clarice Winston. Gerente do shopping desde que o pai morreu. Sensata, carismática. Ganhou uma vez a queda de braço do bar do Hampton contra dois caminhoneiros."
    "Não é o tipo de mulher que liga de madrugada por causa de um gato."
    mike aflito "Fique no quarto e tranque a porta, Clarice. Estou a caminho."
    $ som("interruptor")
    mike neutro "{i}(Levei a Clarice para casa há uns dias. Ela tinha bebido e estava discutindo com o Jimmy no bar.){/i}"
    mike neutro "{i}(O Jimmy é paciente demais para ser policial. Frio, detalhista. O melhor colega que eu tive nesses anos todos.){/i}"
    tyler sorriso "O chefe vai aonde a essa hora?"
    "Tyler \"Ty\" Williams. Segundo no comando do turno da noite. Harrison tem trinta policiais na folha; dez estão de ronda, dois lá no Budd Lake, e o Tyler está aqui, com os pés em cima da mesa."
    mike neutro "Casa dos Winston. A Clarice ligou desesperada. Chama o Hampton pelo rádio e manda ele para lá."

    menu:
        "Como você sai?"

        "Pegar a espingarda calibre 12 no armário.":
            $ prologo_doze = True
            mike neutro "Vou levar a doze."
            tyler rindo "Isso, leva a doze no banco de trás. Mesmo que seja um guaxinim, ha!"
            mike bravo "Não brinca, Ty. Pode ser coisa séria."

        "Sair só com o revólver de serviço.":
            $ prologo_doze = False
            mike neutro "Deve ser um bêbado errando de casa. O revólver basta."
            tyler rindo "Leva pelo menos a doze. Vai que é um guaxinim dos grandes, ha!"
            mike bravo "Não brinca, Ty. Pode ser coisa séria."

    tyler sorriso "Tá bom, chefe. Qualquer urgência, me liga, tô por aqui."
    tyler rindo "E cuidado para ela não ter bebido demais e acabar te dando uns amassos."
    mike vergonha "..."
    "Mike fica vermelho até as orelhas, pega o chapéu e sai sem responder."
    $ anotar("pf_tyler", False)
    $ anotar("pf_mike", False)

    ## ------------------------------------------------- casa dos Winston ---
    $ onde("Casa dos Winston", "03:31")
    scene bg rua noite
    with tr_horizonte
    $ musica("sombras")
    "A viatura corta a rua dos lagos com as luzes giratórias apagadas. Todas as casas estão escuras."
    "Todas menos uma."
    scene bg casa_frente noite
    with lento
    "A porta da frente dos Winston está escancarada. A luz do hall faz um retângulo amarelo no gramado."
    "E no meio do gramado, sentado na grama molhada de orvalho, está Hampton."
    mike surpreso "Hamp?! O que aconteceu?!"
    hamp aflito "Eu... eu atirei naquilo, Mike. Eu atirei naquiloooo..."
    "Hampton chora de olhos abertos, sem piscar. Quinze anos de farda e Mike nunca viu o colega daquele jeito. Nem no acidente da ponte, nem no incêndio da serraria."
    hamp triste "Não era humano, Mike. Aquilo não é humano."

    menu:
        "O que você faz?"

        "Ajoelhar ao lado do Hamp e segurar o ombro dele.":
            mike triste "Ei. Ei, olha pra mim. Eu tô aqui. Você tá vivo."
            hamp aflito "Ele riu. Eu acertei duas no peito e ele... riu. E a risada vinha de todo lugar, Mike. Das paredes."
            mike aflito "Fica aqui. Não sai daqui."

        "Sacar a arma e entrar na casa imediatamente.":
            mike bravo "Fica aqui, Hamp. Eu vou entrar."
            hamp aflito "Não... não entra. Mike. Por favor, não entra aí."

    $ limpar_palco()
    $ som("porta_abre")
    scene bg casa_winston noite
    with corte_preto
    "Mike entra."
    "O cheiro chega antes de tudo: ferro, terra molhada, e alguma coisa doce, de vela derretida."
    if persistent.suavizar:
        "O que ele vê ali dentro não cabe em relatório nenhum. Mike desvia os olhos. Depois se obriga a olhar de novo, porque é o trabalho dele."
        "Clarice Winston está no quarto do andar de cima. Não está viva. Alguém se deu ao trabalho de arrumá-la como num altar."
    else:
        "Há marcas pela casa toda. No tapete da sala. Na louça da cozinha. Rastros escuros subindo a escada, devagar, como se alguém tivesse carregado algo pesado sem pressa nenhuma."
        "O que sobrou de Clarice Winston está no quarto do andar de cima. Mike vê apenas o suficiente: galhos de árvore entrelaçados como uma moldura, cordas, e o resto ele se recusa a guardar na memória."
    $ som("moedas")
    "Duas moedas antigas cobrem os olhos dela. Uma delas escorrega e rola pelo assoalho até parar no sapato de Mike."
    "Ele não se abaixa para pegar."
    $ som("estatica")
    "No canto, a televisão está ligada. Chiado, e depois uma voz de documentário: {i}\"...e assim Roma pagava aos seus deuses com aquilo que tinha de mais precioso...\"{/i}"
    "Não é a programação da madrugada. A TV nem está ligada na tomada."
    show sangue
    with piscar_vermelho
    hide sangue
    "Na parede acima da cama, alguém riscou um número romano, fundo, com algo afiado:"
    show screen frase_central("I", "#c8372d")
    with vpunch
    pause 1.2
    hide screen frase_central
    "Mike entende na hora. Isso não é um fim."
    "É uma contagem."
    $ anotar("p_clarice")
    $ anotar("pf_clarice", False)
    $ anotar("pf_hamp", False)

    ## ---------------------------------------------------------- caçada ---
    $ onde("Budd Lake", "04:40")
    scene bg mata noite
    with tr_lanterna
    $ ambiente("lago")
    "Chamam todos os policiais de folga. Chamam os cães. A área do Budd Lake é cercada antes do amanhecer."
    "O rastro de sangue entra na mata e desce para a água."
    "Os moradores aparecem com espingardas de caça e lanternas. De dois policiais na beira do lago, viram dez. De dez, viram cinquenta. Uma procissão de luzes atrás de quem fez aquilo."
    "Ninguém fala. Só se ouve os cães, que ganem e se recusam a seguir para perto da água."
    scene bg doca noite
    with tr_onda
    "Na ponta da doca, presa sob uma pedra, há uma carta."
    "O papel está seco. A tinta, não."
    call mostrar_carta("unus multorum, tot mortes.")
    mike aflito "\"Unus multorum...\""
    "Sangue fresco. Recente. Mike sente o papel esquentar entre os dedos e..."
    call queimar_carta("unus multorum, tot mortes.")
    mike surpreso "Que diabo...?!"
    "A carta se incendeia sozinha na mão dele. Uma chama azulada, fria. Não queima a pele. Não deixa fumaça."
    "Só cinzas que não esquentam nunca."
    mike neutro "{i}(Algum tipo de mecanismo? Fósforo branco? Uma brincadeira de mau gosto?){/i}"
    mike aflito "{i}(Unus multorum, tot mortes. Um dentre muitos... tantas mortes.){/i}"
    $ anotar("lat_unus")

    scene preto
    with lento
    $ musica("sombras")
    "A caçada se estende por semanas. Depois por meses."
    "Batem em todas as portas. Dragam o lago. Vasculham cada cabana de pesca."
    "E..."
    pause 1.0
    "...nada."
    $ anotar("p_cacada")
    $ ambiente(None)
    $ musica(None)
    return
