## 01_dia0.rpy
## Dia 0 — Acorde, sonhador. Escolha do protagonista e o grupo improvavel.

label dia0:
    $ capitulo = "dia0"
    $ dia_titulo = "Dia 0"

    scene preto
    "Cinco meses depois."
    if not veio_da_selecao:
        call escolher_protagonista

    call capitulo("Dia 0", "Acorde, sonhador")
    $ onde("Harrison High", "07:40")
    camera at tom_nublado
    scene bg escola dia
    with lento
    $ musica("escola")
    $ clima("folhas")
    "O ano letivo começa na Harrison High, e Harrison não é mais a mesma."
    "Toque de recolher às 22h. Os jovens já quase não saem à noite. Ficam na videolocadora, no fliperama, no shopping. Em lugar com gente."
    "O verão foi embora de uma vez. Os dias nublados escurecem cedo, e o Budd Lake, que antes lotava, agora fica vazio até no sábado."
    "E na frente da escola, de uniforme cinza de segurança, está o homem que foi o primeiro a entrar na casa dos Winston."
    hamp bravo "Andem, pirralhos! Não tenho o dia todo. Corram para as suas salas."
    hamp neutro "Curtam como nunca. E lembrem-se..."
    hamp sorriso "...não façam nada que o velho tio Hamp faria."
    "Hampton não conseguiu mais ser policial depois daquela noite. Devolveu o distintivo, ou quase: dizem que ainda guarda um no bolso. Agora vigia o portão da escola."
    "Ninguém sabe se ele protege os alunos de alguma coisa lá fora... ou se só não consegue ficar longe de casa à noite."

    $ limpar_palco()
    scene bg corredor dia
    with tr_portas
    "Os boatos andam mais rápido que os alunos pelos corredores."
    "Que a escola ficou assombrada depois do assassinato. Que tem sombras nos corredores à noite. Que o zelador ouviu vozes sussurrando no ginásio vazio. Que objetos caem das mesas sozinhos."
    "Faz cinco meses que é assim."
    "E vocês cinco, veteranos do último ano, que não tinham nada em comum, acabam sentados na mesma fileira da sala 12."
    "A sala da detenção. No primeiro dia de aula."

    ## ---------------------------------------------- apresentacao do grupo ---
    scene bg sala_aula dia
    with tr_mosaico
    show frente carteira dia onlayer master zorder 5
    "Vamos lá. Apresentem-se."
    esp sorriso "[nome_esp] Rourke. Ala dos Hornets, número 23. Estou aqui porque enterrei a bola na cesta durante a missa de abertura."
    esp rindo "Em minha defesa: a cesta estava ali."
    cul neutro "[nome_cul]. Só [nome_cul]."
    cul aflito "Eu li em voz alta uma coisa de um livro da biblioteca no meio da aula de história. As luzes apagaram. O professor acha que fui eu."
    cul neutro "...Não fui eu. Eu acho."
    cie neutro "[nome_cie] Lindqvist. Eu desmontei o sistema de som do auditório."
    cie bravo "Ele estava captando uma frequência que não devia captar. Alguém tinha que descobrir o porquê."
    cam sorriso "[nome_cam] Hale. Fiquei acampada no telhado do ginásio durante o fim de semana."
    cam neutro "Queria ver se as luzes que aparecem no lago à noite eram mesmo de barco. Não eram."
    zom rindo "[nome_zom] Marsh. Eu fiz uma imitação do diretor de disciplina no alto-falante da escola."
    zom sorriso "Ela foi tão boa que o próprio diretor de disciplina me deu detenção. Considero isso um elogio profissional."
    $ anotar("pf_grupo", False)

    $ nome_jog = nome_de(protagonista)
    "E uma dessas cinco pessoas é você, [nome_jog]."

    "Cinco pessoas que não sentariam juntas no refeitório nem sob ameaça."
    "Você olha para o lado. Quem chama mais a sua atenção?"

    menu:
        "Puxar papo com [nome_esp], o esportista." if protagonista != "esp":
            $ afin("esp", 1)
            esp sorriso "Ei. Você viu o jogo do fim de semana? Não? Ótimo, foi horrível."
            esp neutro "O treinador cancelou os treinos noturnos. Por causa do toque de recolher. Dá pra acreditar?"

        "Perguntar a [nome_cul] que livro era aquele." if protagonista != "cul":
            $ afin("cul", 1)
            cul surpreso "Ninguém nunca pergunta do livro."
            cul neutro "Era velho. Sem título. Tinha um desenho de uma mulher com asas saindo de um lago."
            cul aflito "Quando eu li a primeira linha, senti cheiro de água parada. Na sala de aula."

        "Perguntar a [nome_cie] que frequência era aquela." if protagonista != "cie":
            $ afin("cie", 1)
            cie surpreso "Você quer mesmo saber? Tá bom."
            cie neutro "Uma portadora baixa, quase infrassom. Ela aparece entre meia-noite e as quatro. E fica mais forte quanto mais perto do lago."
            cie bravo "Não é rádio de ninguém. Eu chequei."

        "Perguntar a [nome_cam] sobre as luzes do lago." if protagonista != "cam":
            $ afin("cam", 1)
            cam neutro "Barco faz barulho de motor. Lanterna balança. Aquilo não fazia nem um nem outro."
            cam aflito "Ficavam paradas debaixo d'água. Vermelhas. E piscavam devagar, como quem respira."

        "Rir da piada de [nome_zom]." if protagonista != "zom":
            $ afin("zom", 1)
            zom rindo "Finalmente, um público que entende de arte!"
            zom sorriso "Volte sempre. Próximo show: \"O xerife procura a própria sombra\". Ingressos esgotados."

    zom neutro "Então... ninguém vai falar do elefante na sala?"
    esp neutro "Que elefante?"
    zom aflito "A Clarice Winston. O \"I\" na parede. A gente tá numa cidade de três mil pessoas com um assassino que ninguém pegou, e a escola acha que o problema é o [nome_esp] jogando basquete na missa."
    cie neutro "Meu pai é legista assistente do condado. Ele não fala do caso. Mas ele não dorme mais."
    cam aflito "Os cães não quiseram chegar perto da água. Meu tio estava na caçada. Disse que nunca viu cachorro de caça chorar."
    cul neutro "Talvez não tenha sido uma pessoa."
    esp bravo "Ah, para, [nome_cul]."
    cul bravo "Você perguntou."
    hamp bravo "SILÊNCIO aí atrás!"
    "Hampton estava na porta. Não se sabe há quanto tempo."
    hamp neutro "Detenção é para pensar no que fizeram. Não para fazer roda de fantasma."
    hamp aflito "...E não falem daquela casa. Não dentro da minha escola."
    "Ele vai embora. Mas, antes, fica um segundo a mais olhando para a janela, para o lado do lago."

    ## ------------------------------------------------------ casa, noite ---
    hide frente
    $ limpar_palco()
    $ onde("Casa", "21:40")
    scene bg quarto noite
    with tr_lanterna
    $ musica("noite")
    $ ambiente("noite")
    "Em casa, o toque de recolher começa com a sirene da delegacia às dez em ponto."
    "Você apaga a luz. Lá fora, o vento empurra as folhas contra a janela."

    call boa_noite("E aí você, sonhador... sonha.")

    ## --------------------------------------------------- primeiro sonho ---
    $ marcar_sonho(protagonista)
    scene bg nave noite
    with lento
    sonho "Nem nos seus piores pesadelos você se imaginaria aqui."
    sonho "Sentado num lugar escuro. Bancos de madeira. Cheiro de cera e de lago."
    sonho "Velas vermelhas queimam com uma chama vermelha. Estandartes de madeira hasteiam um brasão bordado em latim que você não sabe ler... mas que, de algum jeito, você entende."
    scene bg mata noite
    with piscar_vermelho
    sonho "E num relance súbito você está lá fora, espreitando entre as folhagens. Observando uma janela acesa."
    scene bg casa_winston noite
    with piscar_vermelho
    sonho "E num flash você está DENTRO do quarto."
    sonho "Sua mão se mexe sozinha na parede. O dedo molhado de alguma coisa escura e morna."
    show screen frase_central("I", "#c8372d")
    with vpunch
    pause 0.8
    hide screen frase_central
    sonho "Você está escrevendo um número romano."
    sonho "Por que você está do lado de DENTRO?"
    $ anotar("p_sonho_i")

    call acorde("Acorde.")
    scene bg quarto dia
    with despertar
    "Você acorda com o lençol encharcado e a mão direita dormente."
    "Por um segundo, jura que tem alguma coisa escura debaixo das unhas."
    "É só tinta de caneta. Deve ser."
    call bom_dia("Bom dia, Harrison.")
    return

default nome_jog = ""
