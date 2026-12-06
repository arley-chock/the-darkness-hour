# PROMPT — Visual novel "The Darkness Hour" em Python (Ren'Py)

> Copie tudo abaixo da linha e cole no assistente de código. Se possível, anexe também os dois arquivos da história (o roteiro original de A.N.V. e a versão em prosa) e as duas imagens (capa do livro de Umbra e mapa de Harrison).

---

## 1. PAPEL E OBJETIVO

Você é um desenvolvedor sênior de jogos narrativos, especialista em **Ren'Py 8 (Python 3)**, e também um roteirista de horror sobrenatural adolescente dos anos 80/90 (tom de *Stranger Things*, *It*, *A Hora do Pesadelo*, *Twin Peaks*).

Sua tarefa é **criar uma visual novel jogável, completa e que rode sem erros**, chamada **"The Darkness Hour"**, adaptando a história que está descrita na seção 3. O jogo deve ser escrito em **português do Brasil**.

Entregue um projeto Ren'Py funcional: ao abrir a pasta no Ren'Py Launcher e clicar em "Launch Project", o jogo deve rodar do menu inicial até qualquer um dos finais **sem exceções**, mesmo que as imagens finais ainda não existam (use placeholders, ver seção 6).

---

## 2. ESPECIFICAÇÕES TÉCNICAS

- **Engine:** Ren'Py 8.x (Python 3). Lógica de jogo em blocos `init python` / `python` e em módulos `.rpy` separados.
- **Resolução:** 1920×1080.
- **Estrutura de pastas obrigatória:**

```
the_darkness_hour/
└── game/
    ├── script.rpy            # label start + roteamento entre dias
    ├── characters.rpy        # define Character() de todos os personagens
    ├── systems/
    │   ├── stats.rpy         # atributos, testes de perícia, rolagens
    │   ├── inventory.rpy     # inventário, dobrões, loja
    │   ├── combat.rpy        # combate por turnos simplificado
    │   ├── map.rpy           # mapa clicável de Harrison (imagemap/screen)
    │   └── flags.rpy         # variáveis de estado e afinidade
    ├── story/
    │   ├── 00_prologo.rpy
    │   ├── 01_dia0.rpy
    │   ├── 02_dia1.rpy
    │   ├── 03_dia2.rpy
    │   ├── 04_dia3.rpy
    │   ├── 05_dia4_final.rpy
    │   └── 06_epilogos.rpy
    ├── screens_custom.rpy    # HUD, ficha do personagem, diário, inventário
    ├── gui/                  # menu principal, caixa de texto
    ├── images/ (bg/, chars/, cg/, fx/)
    └── audio/ (music/, sfx/)
```

- Código **comentado em português**, nomes de variáveis em inglês ou português (escolha um padrão e mantenha).
- Usar `default` para todas as variáveis persistentes de jogo (nunca `define` para estado mutável), para que o **save/load** funcione.
- Nada de bibliotecas externas além do que o Ren'Py já inclui.

---

## 3. A HISTÓRIA (CÂNONE)

Existem duas versões da história. **A fonte principal é o roteiro original (estrutura de "dias", diálogos, testes de perícia, inimigos).** A versão em prosa (3 atos) serve como complemento de atmosfera e para preencher lacunas. Onde houver conflito, siga as decisões abaixo.

### 3.1 Ambientação
Harrison, Michigan, 1990. Cidade pequena, lagos, verão que vira um outono nublado. Toque de recolher às 22h. Locais: Harrison High School, delegacia, Budd Lake (doca, barco, cabana de pesca, árvore marcada), paróquia luterana (Mac Bel), catedral/paróquia romana na Elm Street (Luiz), cinema, shopping com loja de discos, loja de ferramentas, loja de penhores, lanchonete, hospital, videolocadora.

Tom: horror sobrenatural com humor adolescente nas horas de respiro. O narrador às vezes quebra a quarta parede (o prólogo começa com um narrador animado que se interrompe: "...Droga, corta.").

### 3.2 Personagens jogáveis (o "grupo improvável")
O jogador escolhe **um protagonista** entre 5 arquétipos; os outros 4 viram NPCs do grupo, com afinidade. Cada arquétipo tem um atributo forte:

| Arquétipo | Atributo forte | Gancho narrativo |
|---|---|---|
| O Esportista | Atletismo | Futuro astro do basquete |
| O Cultista | Religião / Ocultismo | Tem visões; tem uma "marca"; é quem se vê no reflexo do lago no Dia 2 |
| O Cientista | Tecnologia | Futuro pesquisador do paranormal em Boston |
| O Campista | Sobrevivência | Conhece a mata e percebe que os "ursos" não andam daquele lado |
| O Zombador | Humanas / Lábia | Humor afiado; futuro apresentador de comédia |

Atributos (escala 1–5): **Atletismo, Tecnologia, Humanas, Religião, Sobrevivência**. Vida: 8. Sanidade: 10.

### 3.3 NPCs
- **Mike Thompson** – xerife. Aparenta ser aliado e bom policial; no fim revela-se membro do culto ao lado de Luiz. Foi colega do diretor (levaram os Hornets às finais estaduais de basquete).
- **Hampton ("Hamp", "tio Hamp")** – ex-policial traumatizado pela noite de Clarice ("aquilo não era humano"), virou segurança da escola. Ranzinza e protetor. É capturado e sacrificado pelo culto no sonho/visão do Dia 3.
- **Tyler "Ty" Williams** – policial do turno noturno, brincalhão. Dá o **estilingue** ao grupo. Na cena final aparece com um rifle de alto calibre e um livro romano, diz *"vide quid tu vides"* e some na estrada — insinuando ser o atirador encapuzado.
- **Padre Mac Bel** – ex-combatente do Vietnã, padre luterano, professor de religião. Alerta contra a paróquia romana. Entrega o amuleto.
- **Padre Luiz** – líder da paróquia romana e do culto a Umbra. Frases em latim (*"ut ille in pace"*).
- **O Diretor** – discute com Mike, diz "Conhece-te a ti mesmo". Morto no Dia 2/3 (marca "II"), versão oficial: ataque de urso.
- **Clarice Winston** – gerente do shopping, primeira vítima (marca "I").
- **O velho caçador** (loja de penhores) – excêntrico, dá canivete e arco composto ao Campista, vende itens por dobrões romanos.
- **Henry** – faz-tudo da loja de ferramentas.
- **Umbra** – deusa das sombras do Budd Lake. Bela, alta, distorcida, olhos vermelhos. Ao surgir, o céu fica vermelho.
- **Sussurradores Sombrios** – sombras humanoides de olhos pretos; são habitantes da cidade possuídos.

### 3.4 Frases em latim (usar exatamente, com tradução no diário)
- *"unus multorum, tot mortes"* – um dentre muitos, tantas mortes (carta na doca, Prólogo)
- *"Si vis adsequi inferno, exi lucem"* – se queres alcançar o inferno, abandona a luz (carta na diretoria, Dia 1)
- *"ut ille in pace"* – que ele [descanse] em paz (Luiz no hospital, Dia 3)
- *"urere, urere, dea, projice aquam tuam"* – queima, queima, deusa, lança tua água (mensagem na loja de discos, Dia 3)
- *"vide quid tu vides"* – vê o que tu vês (Tyler, final)

Toda carta enigmática **se incendeia** depois de lida (efeito visual de chama fria).

### 3.5 Estrutura de capítulos (roteiro jogável)

Cada dia termina com o bordão **"Boa noite, sonhador"** → sequência de sonho → **"Acorde, sonhador"** → **"Bom dia, Harrison."**

**Prólogo – A Sombra de Harrison** (jogável como Mike)
- 03:15, ligação de Clarice. Diálogo com Tyler na delegacia (piada do guaxinim, Mike fica vermelho).
- Chegada: Hamp em choque no gramado. A cena do crime é **sugerida, não mostrada** (ver seção 7): moedas nos olhos, galhos, a TV mostrando um documentário sobre Roma Antiga, o "I" na parede.
- Caçada na mata, carta na doca, a carta queima. "A caçada se estende por meses... e nada."

**Dia 0 – Acorde, sonhador**
- Escolha do protagonista e nome. Apresentação do grupo. Hamp: "Andem, pirralhos... não façam nada que o velho tio Hamp faria."
- Primeiro sonho: velas vermelhas, estandartes com brasão em latim, você escrevendo um "I" com sangue. Acorde.

**Dia 1**
- Aula de religião de Mac Bel (Lutero → discurso contra a paróquia romana). Detenção com **cena de conversa livre entre o grupo** (afinidade).
- 19h: luz na diretoria. **Escolha:** ir à diretoria ou ir para casa.
- Na diretoria: carta *"Si vis adsequi..."* que queima. Hamp chega. **Teste de fuga (o jogador escolhe a abordagem):**
  - Sair de fininho → Atletismo
  - Destrancar a janela → Tecnologia
  - Fingir ser o diretor pela sombra da persiana → Humanas
  - Rezar para Hamp achar que é coisa da cabeça dele → Religião
  - Sucesso: escapam. Falha: pegos, mais detenção e conversa com Tyler (cena extra, não é game over).
- Sonho de quem abriu a carta: chama carmesim, barco no Budd Lake, algo olha das profundezas.

**Dia 2**
- Dia ensolarado (estranho). Discurso do diretor: o toque de recolher pode ser estendido. Mike e Hamp levam o diretor à diretoria. **Escolha:** espiar ou seguir o dia.
  - Espiar: briga Mike × diretor ("Conhece-te a ti mesmo", "BASTA, RETIRE-SE!"). Mike: "Crianças, não sejam que nem este idiota" + piscadela.
- 17h, liberados. **Primeiro uso do mapa de Harrison** (exploração livre com tempo limitado, ver 4.4). Encontro com Mike e Tyler; Tyler dá o **estilingue**.
- 18h: vento derruba o grupo das bicicletas → **primeiro combate: Sussurradores Sombrios**. Drop de item importante.
- Noite: maratona do filme *A Nightmare After Opera*; o Cultista adormece. Sonho: segue o diretor saindo da catedral romana às 3h até o lago; flashes do corpo, "II" na árvore; ao se lavar no lago, vê o reflexo — **"Você cometeu um erro. Ele agora sabe quem você é."** (flag `culto_sabe_do_cultista = True`).

**Dia 3**
- Chuva. O Cultista segue para o lago. **Escolha de rota:**
  - **Rota Escola:** policiais, "ataque de urso", hospital, Luiz diz *"ut ille in pace"*, Tyler questiona, médico: "Ele se foi...".
  - **Rota Lago:** faixas da polícia, o barco do sonho, o "II" na árvore. Quem toca: visão de Umbra emergindo, céu vermelho → desmaia e ganha **a Marca** na mão (arde perto do paranormal; vira mecânica: aviso de perigo / bônus em testes de Religião). "Saiam daí, área da polícia!" → fuga na neblina.
- Luto, dia livre. **Mapa com 7 pontos** (cada um consome tempo; não dá para visitar todos):
  - Igreja romana – Tyler batendo na porta de Luiz.
  - Loja de ferramentas – compras; Henry ajuda a montar um "diagrama" (item de crafting para o final).
  - Cinema – matinê *"A Deusa do Lago Tenebroso, UMBRA"* → revela a aparência de Umbra (entrada no diário).
  - Delegacia – Mike de luto; pista de que não foram ursos.
  - Loja de penhores – caçador dá **canivete + arco composto** ao Campista. Loja: **pedra azul, mini amp, aço romano antigo** (1 dobrão romano cada).
  - Shopping/loja de discos – interferência: *"urere, urere, dea..."* com a voz do diretor (só quem abriu a carta ouve).
  - Lanchonete (último destino, obrigatório) – conversa do grupo, troca de itens, teorias.
- 22h → 23h, voltando de bicicleta: Luiz e pessoas na igreja; Mike chega, conversa com Luiz, é dispensado. Espreitar.
- Sonho do último que ainda não sonhou: a cerimônia na catedral; **Hamp amarrado e sacrificado** por Luiz ("este é o justiceiro..."), a marca no corpo se replica nos estandartes; todos tiram os casacos e revelam-se Sussurradores. Fuga. Céu vermelho. Acorde.

**Dia 4 – Wake up, little dreamers** (final)
- 8h, mas é noite (eclipse). Clima de faroeste: 5 cultistas na rua. **Combate: Fanáticos.**
- No lago: **10 Sombras**. Algumas sombras "boas" curam o grupo se libertadas (mecânica: escolher libertar em vez de destruir).
- Umbra emerge, algo brilha em seu interior. Mike se revela do lado de Luiz, zomba do grupo (diálogo de confronto).
- Tiro de rifle da mata (encapuzado); Mike o acerta no braço. Umbra enfraquecida → **chefe final**. Segundo tiro no peito de Umbra; ela fica com 50 de vida.
- Final: o sol volta, chuva repentina, a igreja romana explode, o caçador morre de infarto com o estrondo, Tyler no carro: *"vide quid tu vides"*, o carro some no breu.

### 3.6 Epílogos (destinos dos personagens)
- Esportista → astro do basquete. Cultista → muda para a Califórnia e forma uma banda de rock. Cientista → Boston, estuda o paranormal. Campista → Afeganistão, onde a marca o ajuda a achar tesouros. Zombador → apresentador de um famoso show de comédia.
- Gancho final: um novo mal desperta numa cidade do interior dos Países Baixos... "É aí que vocês, sonhadores, acordam."

---

## 4. SISTEMAS DE JOGO

### 4.1 Testes de perícia (adaptar a "rolagem de dados" do roteiro)
- Rolagem: `n dados de 2 faces` (cada dado = sucesso 50%), onde n = valor do atributo + bônus de itens/marca.
- Dificuldade padrão: 2 sucessos. Mostrar a rolagem na tela (animação curta dos dados + resultado).
- Opção nas configurações: **"Modo história"** (testes sempre passam) para quem só quer ler.

### 4.2 Combate (por turnos, simples, em screen própria)
Ações: Atacar (com arma equipada), Item, Resistir/Rezar, Fugir (quando permitido). Ordem: grupo → inimigos.
- **Dano normal** recupera entre capítulos; **dano letal** não recupera.
- **Sussurradores Sombrios:** vida 8. Garras: 5d2 → 4 sucessos = 1 letal; 3 = 2 normal; 2 = 1 normal. Ataque de medo: o alvo testa Religião; se tiver mais falhas que sucessos, os sussurradores ganham +2 de vida. Forma etérea.
- **Fanáticos:** vida 30, escudo de madeira (+5 proteção). Bastões com pedras vermelhas: 6d2 → 6 = stun Umbra + 1 letal; 5 = stun Umbra (perde 1 rodada); 4 = 1 letal; 3 = 2 normal; 2 = 1 normal; 1 = falha mas o próximo ataque causa stun.
- **Umbra (chefe):** vida 50 após o tiro. Fases: (1) rajada de vento do lago; (2) invoca sombras; (3) feitiço de contenção — o grupo precisa acertar a ordem dos versos usando pistas coletadas (diário, filme, loja de discos). Itens como aço romano e pedra azul dão bônus.
- Derrota em combate → tela "Acorde, sonhador..." e opção de tentar de novo a partir do início da luta (sem perder progresso).

### 4.3 Inventário e economia
- Moeda: **dobrões romanos** (achados em sonhos, drops e explorando).
- Itens com efeito: estilingue, canivete, arco composto, amuleto de Mac Bel, pedra azul, mini amp, aço romano antigo, colete de explosivos (do Cultista), diagrama do Henry, diário do fundador.

### 4.4 Mapa de Harrison
- Tela clicável com os pontos da seção 3.5. Cada visita custa 1 "bloco de tempo" (mostrar relógio no HUD). Pontos indisponíveis ficam escurecidos.
- Usar a imagem do mapa antigo (anexada) como fundo, com marcadores por cima.

### 4.5 Afinidade e flags
- Afinidade de 0–10 com cada membro do grupo, alterada em escolhas de diálogo (detenção, lanchonete).
- Flags principais: `abriu_a_carta`, `tem_marca`, `culto_sabe_do_cultista`, `espiou_diretor`, `rota_dia3` ("escola"/"lago"), `viu_filme_umbra`, `ouviu_disco`, `sombras_libertadas`, `diagrama_montado`.

### 4.6 Múltiplos finais
1. **Final "Vide quid tu vides" (verdadeiro):** feitiço completo + sombras libertadas + pistas principais → final da seção 3.5 + epílogos.
2. **Final "O sacrifício":** feitiço incompleto → um membro do grupo (o de maior afinidade com o jogador, ou o próprio jogador) entra no lago para selar Umbra (inspirado na versão em prosa). Epílogo de luto.
3. **Final "Escuridão eterna" (ruim):** derrota para Umbra ou ignorar demais as pistas → Harrison engolida pela sombra, narrador: "Durma, sonhador. Para sempre."

### 4.7 Telas extras
- **Diário/Codex:** pistas, traduções do latim, perfis dos NPCs (desbloqueados conforme se descobre).
- **Ficha do personagem:** atributos, vida, sanidade, marca.
- Galeria de CGs e seletor de capítulos após zerar.

---

## 5. DIREÇÃO DE ARTE E SOM

- Paleta: azul-acinzentado e verde-pântano no dia; vermelho-sangue quando Umbra está ativa. Grão de filme e leve vinheta (estética VHS/1990).
- Efeitos com ATL do Ren'Py: tremor de tela (`vpunch`), flash vermelho, névoa rolando, carta queimando, transição de "despertar" (fade branco).
- Tela de título com a **imagem do livro dourado de Umbra** (anexada) e a música tema.
- Música: synth ambiente dos anos 80. SFX: telefone "BEEEEP", tiro de rifle, água, sussurros, sino de igreja.
- Fonte da caixa de texto legível; fonte "máquina de escrever" para cartas e diário.

---

## 6. PLACEHOLDERS (O JOGO TEM QUE RODAR SEM ARTE)

- Para todo background/sprite/CG ainda inexistente, gerar um placeholder com `Solid()` + `Text()` (ex.: fundo cinza escuro escrito "BG: Budd Lake – noite").
- Para áudio ausente, envolver em verificação (`renpy.loadable`) para não quebrar.
- No fim, entregar uma **lista de assets** (nome do arquivo + descrição curta para quem for desenhar/gerar).

---

## 7. CONTEÚDO SENSÍVEL

- Aviso de conteúdo (horror, morte, violência) antes do menu principal.
- Cenas de violência (Clarice, o diretor, o sacrifício de Hamp) devem ser **narradas por sugestão e reação dos personagens**, sem CGs gráficas: cortes para preto, sons, close nos olhos de Mike, a moeda caindo no chão etc.
- Opção nas configurações para **suavizar descrições** (texto alternativo menos explícito).

---

## 8. FORMA DE ENTREGA

Trabalhe **em etapas** e espere minha confirmação entre elas:

1. **Etapa 1 – Plano:** árvore de arquivos, lista de variáveis/flags, fluxograma dos dias e finais (em texto ou Mermaid).
2. **Etapa 2 – Esqueleto + sistemas:** `characters.rpy`, `systems/*`, `screens_custom.rpy`, placeholders, e o **Prólogo completo** jogável.
3. **Etapa 3:** Dia 0 e Dia 1.
4. **Etapa 4:** Dia 2 e Dia 3 (incluindo mapa e combate com Sussurradores).
5. **Etapa 5:** Dia 4, chefe Umbra, finais e epílogos.
6. **Etapa 6:** revisão, lista de assets, README com como rodar.

Regras para cada etapa:
- Entregue **arquivos completos**, nunca trechos com "..." ou "resto do código aqui".
- Diálogos **escritos de verdade** (não resumos): pelo menos 40–80 falas por dia, com personalidade distinta para cada personagem.
- Respeite a indentação do Ren'Py (4 espaços) e teste mentalmente cada `jump`/`call` para que todo label exista.
- Ao final de cada etapa, liste: o que foi feito, como testar, e o que vem a seguir.

Comece pela **Etapa 1**.
