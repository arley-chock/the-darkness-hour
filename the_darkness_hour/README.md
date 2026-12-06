# The Darkness Hour

Visual novel de horror sobrenatural em Ren'Py 8, em português do Brasil.
Harrison, Michigan, 1990: cinco adolescentes da detenção, uma carta em latim
que pega fogo sozinha e a coisa que dorme no fundo do Budd Lake.

História original: A.N.V. · Arte em pixel, interface e parte do áudio:
*Everyday Life — Free Pixel Art Visual Novel Assets*, de DadddyDarko.

---

## Como jogar

**No navegador:** https://the-darkness-hour-web.vercel.app (primeira carga
de ~95 MB; depois fica em cache).

**Jeito rápido no PC:** dê dois cliques em `jogar.bat` (na pasta `gemes`).

**Pelo Ren'Py Launcher:**
1. Abra `gemes/renpy-8.6.0-sdk/renpy.exe`.
2. Em *Preferences → Projects Directory*, escolha a pasta `gemes`.
3. Selecione **the_darkness_hour** na lista e clique em **Launch Project**.

Uma partida completa leva cerca de 1h30 a 2h.

## O que tem no jogo

- **Prólogo + Dias 0 a 4**, cerca de 980 blocos de diálogo, 28 menus de escolha.
- **5 protagonistas** (Esportista, Cultista, Cientista, Campista, Zombador), cada um com atributo forte; os outros 4 viram o grupo, com afinidade de 0 a 10.
- **Testes de perícia** com moedas romanas (dados de 2 faces), mostrados na tela. Bônus de itens, da Marca e de amigos com afinidade alta.
- **Combate por turnos**: Sussurradores Sombrios, o Sacristão (opcional), os Fanáticos, as Dez Sombras (que podem ser *libertadas* em vez de destruídas) e Umbra, com o **feitiço de contenção** em quatro versos.
- **Mapa de Harrison** clicável com blocos de tempo (Dia 2: 5 pontos; Dia 3: 7 pontos).
- **Inventário e loja** (dobrões romanos), **Diário/Codex** com pistas, traduções do latim e perfis, **Ficha** do personagem.
- **3 finais**: *Vide quid tu vides* (verdadeiro), *O sacrifício* e *Escuridão eterna*, mais epílogos por personagem.
- Galeria e seletor de capítulos liberados ao terminar uma vez.
- Preferências extras: **Modo história** (testes sempre passam), **Suavizar descrições**, **Efeito VHS**.
- Aviso de conteúdo antes do menu. A violência é sempre sugerida, nunca mostrada.

### Como chegar ao final verdadeiro

Complete o feitiço na ordem certa, liberte pelo menos 4 sombras e reúna pelo
menos 4 das pistas principais (briga na diretoria, filme no cinema, disco no
shopping, diagrama da Henry, a carta ou a página, delegacia, porão da capela).
Feitiço incompleto leva ao sacrifício; derrota aceita, ou quase nenhuma pista,
leva à escuridão.

## Liberdades tomadas com a história

Mantive a espinha dorsal do roteiro original (dias, cartas em latim, sonhos,
mapa, inimigos, a revelação de Mike, o atirador encapuzado e o
*vide quid tu vides*) e usei a versão em prosa para atmosfera e para o final
do sacrifício. Principais mudanças:

- O grupo **compartilha os sonhos**: quem sonha vê pelos olhos de outro. Isso
  amarra a regra do roteiro ("quem abriu a carta sonha", "o único que ainda
  não sonhou") e cria o mistério de por que o Cultista aparece no reflexo.
- O diretor virou a **Diretora Evelyn Hart**, capitã dos Hornets em 71 e
  ex-integrante do culto que tentou sair. Mac Bel virou a **Reverenda
  Margaret Bel**, ex-enfermeira de combate; Henry é **Henrietta**; o velho
  caçador é a **velha Agatha**. Os sprites do pacote definiram parte disso.
- O pacto ganhou regra: **dez vidas por ciclo**, registradas num livro no
  porão da capela (I, II, III...). O feitiço de contenção usa as quatro frases
  em latim do roteiro, na ordem em que a cidade as sofreu.
- O colete de explosivos virou um **colete de rojões do 4 de Julho**.

## Estrutura

```
the_darkness_hour/
├── game/
│   ├── script.rpy            início, aviso, roteamento, seletor de capítulos
│   ├── characters.rpy        personagens (falantes dinâmicos do grupo)
│   ├── tema.rpy              visual da interface (tema Midnight do pacote)
│   ├── screens_custom.rpy    HUD, ficha, mochila, diário, escolha, galeria
│   ├── systems/
│   │   ├── efeitos.rpy       cenários, sprites com luz, clima, tons, áudio, palco
│   │   ├── flags.rpy         estado, afinidade, flags
│   │   ├── stats.rpy         atributos, vida, sanidade, testes de perícia
│   │   ├── inventory.rpy     itens, dobrões, loja
│   │   ├── combat.rpy        combate e feitiço de contenção
│   │   ├── map.rpy           mapa de Harrison
│   │   └── diario.rpy        entradas do diário/codex
│   ├── story/                00_prologo … 06_epilogos
│   ├── dev_autoteste.rpy     teste automático (só ativo com TDH_AUTOTESTE=1)
│   ├── images/  gui/  audio/
├── tools/                    scripts de geração (só Python padrão)
├── ASSETS.md                 lista de assets e como substituí-los
└── README.md
```

## Assets e licença

As pastas `game/images/el`, `game/gui/el` e `game/audio/el` são **cópias do
pacote Everyday Life**. A licença do pacote permite usá-lo e vendê-lo dentro
de jogos prontos, mas **proíbe publicar os arquivos soltos** num repositório
público. Por isso essas pastas estão no `.gitignore`. Para reconstruí-las a
partir da sua cópia do pacote:

```
python tools/importar_assets.py "CAMINHO/PARA/Everyday_Life"
```

Sem essas pastas o jogo continua rodando, com placeholders.

Os demais assets foram gerados por código e podem ser refeitos a qualquer momento:

| Script | Gera |
|---|---|
| `tools/gerar_audio.py` | músicas de terror (tema, sombras, sonho, combate, Umbra) e efeitos (telefone, tiro, sino, sussurros...) |
| `tools/gerar_fx.py` | vinheta, grão de filme, olhos de Umbra, moedas dos testes, ícones dos itens que o pacote não tem |
| `tools/gerar_gui_faltante.py` | imagens de barra, slider e botão que o gerador de GUI do Ren'Py 8.6 não cria |

Para trocar qualquer arte ou música por uma própria, veja `ASSETS.md`.

## Versão web (Vercel)

A build web é gerada pelo próprio Ren'Py (o suporte web já está instalado no
SDK) e publicada como site estático. Para atualizar o site depois de mudar o
jogo, na pasta `gemes`:

```
renpy-8.6.0-sdk\lib\py3-windows-x86_64\python.exe renpy-8.6.0-sdk\renpy.py renpy-8.6.0-sdk\launcher web_build the_darkness_hour --destination the-darkness-hour-web
del the-darkness-hour-web\index.html.symbols
cd the-darkness-hour-web
npx vercel@latest deploy --prod
```

O `options.rpy` já tira das builds o código-fonte `.rpy`, `tools/`, a
documentação e o arquivo de teste. Mantenha a build abaixo de 100 MB (limite
de upload do plano gratuito).

## Teste automático

Joga o jogo inteiro sozinho, com escolhas, testes, mapas e lutas, e grava o
final em `autoteste_resultado.txt`:

```
set TDH_AUTOTESTE=1
set TDH_PROTAGONISTA=cam            (opcional: esp, cul, cie, cam, zom)
set TDH_ESTRATEGIA=boa              (opcional: joga para o final verdadeiro)
set TDH_CAPITULO=cap_dia3           (opcional: começa num capítulo)
renpy-8.6.0-sdk\renpy.exe the_darkness_hour
```
