## characters.rpy
## Todos os personagens. Os cinco do grupo tem nome dinamico (o jogador pode
## renomear o seu) e sprite automatico pelo "palco" (ver systems/efeitos.rpy).
##
## Expressoes disponiveis em qualquer fala:
##   neutro, sorriso, aflito, rindo, triste, bravo, surpreso, vergonha
## Exemplo:  mike bravo "Nao brinca."

## ------------------------------------------------------------ o grupo ----
define esp = Character("nome_esp", dynamic=True, image="esp", color="#f3c26b",
                       callback=palco_callback("esp"))
define cul = Character("nome_cul", dynamic=True, image="cul", color="#c9a3ff",
                       callback=palco_callback("cul"))
define cie = Character("nome_cie", dynamic=True, image="cie", color="#8fd3e8",
                       callback=palco_callback("cie"))
define cam = Character("nome_cam", dynamic=True, image="cam", color="#e39a6a",
                       callback=palco_callback("cam"))
define zom = Character("nome_zom", dynamic=True, image="zom", color="#a8c7ff",
                       callback=palco_callback("zom"))

## --------------------------------------------------------------- NPCs ----
define mike = Character("Xerife Mike", image="mike", color="#7fb0e0",
                        callback=palco_callback("mike"))
define hamp = Character("Hamp", image="hamp", color="#b9c2cf",
                        callback=palco_callback("hamp"))
define tyler = Character("Tyler", image="tyler", color="#7fd6c2",
                         callback=palco_callback("tyler"))
define macbel = Character("Reverenda Mac Bel", image="macbel", color="#f0c987",
                          callback=palco_callback("macbel"))
define luiz = Character("Padre Luiz", image="luiz", color="#e07a6a",
                        callback=palco_callback("luiz"))
define diretora = Character("Diretora Hart", image="diretora", color="#d9a58a",
                            callback=palco_callback("diretora"))
define agatha = Character("Agatha", image="agatha", color="#c9a0d8",
                          callback=palco_callback("agatha"))
define henry = Character("Henry", image="henry", color="#e0a070",
                         callback=palco_callback("henry"))

## Vozes sem sprite.
define clarice = Character("Clarice", color="#e8b0b0", what_italic=True)
define voz = Character("???", color="#9aa6bd", what_italic=True)
define medico = Character("Médico", color="#b9c2cf")
define coordenador = Character("Coordenador", color="#b9c2cf")
define fanatico = Character("Fanático", color="#e07a6a")
define umbra = Character("Umbra", color="#ff4a4a", what_color="#ffd0d0")
define sombra = Character("Sombra", color="#8fa7ff", what_italic=True)

## O narrador "de programa de TV" que quebra a quarta parede.
define apresentador = Character("Narrador", color="#fac371")

## Texto de pensamento/sonho.
define sonho = Character(None, what_italic=True, what_color="#ffc9c9")

## ---------------------------------------------- falantes dinamicos ------
## `eu` fala como o protagonista escolhido; os demais apontam para quem a
## historia definiu (quem abriu a carta, quem tem a Marca, o melhor amigo...).
init -5 python:

    class FalanteDinamico(object):
        """Encaminha a fala para o Character do id devolvido por `fonte`."""

        def __init__(self, fonte):
            self.fonte = fonte

        def personagem(self):
            pid = self.fonte()
            return getattr(store, pid if pid in GRUPO else "esp")

        def __call__(self, what, *args, **kwargs):
            return self.personagem()(what, *args, **kwargs)

        def predict(self, what):
            return self.personagem().predict(what)

        def __getattr__(self, nome):
            if nome.startswith("__"):
                raise AttributeError(nome)
            return getattr(self.personagem(), nome)

    def _n_esimo(n):
        return lambda: companheiros()[n]

define eu = FalanteDinamico(lambda: store.protagonista)
define amigo = FalanteDinamico(lambda: melhor_amigo())
define da_carta = FalanteDinamico(lambda: store.quem_abriu_carta or "cie")
define da_marca = FalanteDinamico(lambda: store.quem_tem_marca or "cam")
define colega1 = FalanteDinamico(_n_esimo(0))
define colega2 = FalanteDinamico(_n_esimo(1))
define colega3 = FalanteDinamico(_n_esimo(2))
define colega4 = FalanteDinamico(_n_esimo(3))
