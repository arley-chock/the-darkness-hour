# Lista de assets — The Darkness Hour

Todo asset abaixo **já tem uma versão no jogo** (pacote Everyday Life, síntese procedural ou placeholder). Para trocar por arte própria, basta salvar o arquivo com o nome indicado: o jogo usa o seu arquivo automaticamente, sem mexer em código.

Resolução do jogo: 1920×1080. Arte em pixel pode ser 640×360 (é ampliada 3× sem suavizar).

## Cenários

Cada cenário tem 3 horários. Nome: `game/images/bg/<nome>_<dia|tarde|noite>.png` (1920×1080).

| Nome | Descrição | Arquivo atual do pacote |
|---|---|---|
| `delegacia` | Delegacia de Harrison | `police_reception` |
| `capela` | Capela Romana da Elm Street (fachada) | `chapel_exterior` |
| `nave` | Capela Romana (nave) | `wedding_hall` |
| `praca` | Praca central de Harrison | `town_square` |
| `arquivo` | Arquivo municipal | `archive_room` |
| `quarto` | Quarto do protagonista | `bedroom` |
| `sala` | Sala de estar | `living_room` |
| `casa_frente` | Casa dos Winston (gramado) | `detached_house_front` |
| `casa_winston` | Casa dos Winston (interior) | `old_coastal_house` |
| `rua` | Rua residencial | `residential_lane` |
| `jardim` | Jardim dos fundos | `back_garden` |
| `escola` | Harrison High (portao) | `front_gate` |
| `corredor` | Harrison High (corredor) | `hallway` |
| `sala_aula` | Harrison High (sala de aula) | `classroom` |
| `saguao` | Harrison High (saguao) | `entrance_lobby` |
| `diretoria` | Harrison High (diretoria) | `small_office` |
| `escadaria` | Harrison High (escadaria) | `stairwell` |
| `auditorio` | Harrison High (auditorio) | `auditorium` |
| `ginasio` | Harrison High (ginasio) | `gymnasium` |
| `pista` | Harrison High (pista) | `athletics_track` |
| `laboratorio` | Harrison High (laboratorio) | `science_lab` |
| `biblioteca` | Harrison High (biblioteca) | `library` |
| `terraco` | Harrison High (terraco) | `rooftop` |
| `rua_comercio` | Rua do comercio | `shopping_street` |
| `parque` | Parque | `park` |
| `margem` | Margem do Budd Lake | `riverbank` |
| `mirante` | Mirante sobre Harrison | `hilltop` |
| `praia` | Praia do Budd Lake | `beach` |
| `lanchonete` | Lanchonete da Marina | `seaside_diner` |
| `loja_discos` | Loja de discos do shopping | `record_shop` |
| `ferragens` | Loja de ferramentas | `hardware_shop` |
| `videolocadora` | Videolocadora | `electronics_shop` |
| `shopping` | Shopping de Harrison | `indoor_mall_atrium` |
| `penhores` | Loja de penhores | `antique_shop` |
| `loja_fechada` | Loja de penhores (fechada) | `closed_storefront` |
| `bicicletario` | Bicicletario | `bicycle_parking` |
| `estrada` | Estrada de saida da cidade | `coastal_road` |
| `hospital_corredor` | Hospital (corredor) | `hospital_corridor` |
| `hospital_quarto` | Hospital (quarto) | `hospital_room` |
| `cinema_saguao` | Cinema (saguao) | `cinema_lobby` |
| `cinema_sala` | Cinema (sala) | `cinema_auditorium` |
| `fliperama` | Fliperama | `arcade` |
| `quadra` | Quadra de basquete | `indoor_court` |
| `estudio` | Estudio | `radio_studio` |
| `anfiteatro` | Palco | `outdoor_amphitheater` |
| `faculdade` | Universidade em Boston | `lecture_hall` |
| `doca` | Doca do Budd Lake | `pier` |
| `marina` | Barcos no Budd Lake | `marina` |
| `quebra_mar` | Budd Lake (pedras) | `breakwater` |
| `cabana` | Cabana de pesca | `boathouse_interior` |
| `mata` | Mata do Budd Lake | `forest_trail` |
| `clareira` | Clareira da arvore marcada | `woodland_clearing` |
| `enseada` | Enseada do Budd Lake | `rocky_cove` |
| `pinheiros` | Trilha dos pinheiros | `coastal_pine_walk` |
| `ponte` | Interior dos Paises Baixos | `rural_footbridge` |
| `riacho` | Vale distante | `mountain_stream` |
| `beco` | Beco de servico | `service_alley` |
| `porao` | Porao da capela | `storage_basement` |

## Personagens (sprites)

Nome: `game/images/chars/<id>_<expressão>.png`, recorte de corpo inteiro com fundo transparente (cerca de 576×960). Expressões: `neutro`, `sorriso`, `aflito`, `rindo`, `triste`, `bravo`, `surpreso`, `vergonha`. Sem arquivo próprio, o jogo usa o personagem do pacote indicado, já com luz de dia/entardecer/noite.

| id | Personagem | Personagem do pacote |
|---|---|---|
| `esp` | Dean, o Esportista | `golden_athlete` |
| `cul` | Vince, o Cultista | `tattooed_resident` |
| `cie` | Nora, a Cientista | `cardigan_student` |
| `cam` | Robin, a Campista | `sporty_student` |
| `zom` | Eddie, o Zombador | `creative_student` |
| `mike` | Xerife Mike Thompson | `office_worker` |
| `hamp` | Hampton (tio Hamp) | `coastal_resident` |
| `tyler` | Tyler Williams | `jacket_student` |
| `macbel` | Reverenda Mac Bel | `shopkeeper` |
| `luiz` | Padre Luiz | `older_man` |
| `diretora` | Diretora Evelyn Hart | `teacher` |
| `agatha` | Agatha, a velha caçadora | `older_woman` |
| `henry` | Henry (Henrietta Cole) | `cafe_worker` |

Sombras, Sussurradores, Fanáticos e Umbra são silhuetas geradas em código a partir dos moradores do pacote (`systems/efeitos.rpy`). Para arte própria de Umbra, substitua a imagem `umbra_base`.

## Ilustrações (CG)

Nome: `game/images/cg/<nome>.png` (1920×1080).

| Nome | Uso | Arquivo atual |
|---|---|---|
| `carta` | CG: carta lacrada | `cafe_letter` |
| `caderno` | CG: caderno em branco | `bedroom_journal` |
| `guarda_chuva` | CG: guarda-chuva esquecido | `school_umbrella` |
| `partida` | CG: partida | `station_departure` |
| `lembranca` | CG: lembranca na praia | `beach_keepsake` |
| `desejo` | CG: desejo | `shrine_wish` |
| `mapa_antigo` | Mapa antigo de Harrison (imagem do autor) | `images/cg/mapa_antigo.jpg` |
| capa | Livro dourado de Umbra, menu principal (imagem do autor) | `gui/capa_umbra.jpg` |

## Músicas

Nome: `game/audio/music/<apelido>.ogg`. Sem arquivo próprio, toca o padrão.

| Apelido | Padrão atual |
|---|---|
| `tema` | síntese procedural: `audio/music/titulo.wav` |
| `sombras` | síntese procedural: `audio/music/sombras.wav` |
| `sonho` | síntese procedural: `audio/music/sonho.wav` |
| `combate` | síntese procedural: `audio/music/combate.wav` |
| `umbra` | síntese procedural: `audio/music/umbra.wav` |
| `misterio` | pacote: `a_question_at_dusk` |
| `noite` | pacote: `blue_hour` |
| `escola` | pacote: `after_class` |
| `lanchonete` | pacote: `corner_table` |
| `passeio` | pacote: `harbor_walk` |
| `tristeza` | pacote: `words_left_unsent` |
| `final` | pacote: `tomorrow_by_the_sea` |
| `comedia` | pacote: `wrong_umbrella` |
| `manha` | pacote: `quiet_morning` |
| `calma` | pacote: `open_windows` |
| `luzes` | pacote: `lantern_evening` |
| `ternura` | pacote: `almost_said_it` |

## Efeitos sonoros

Nome: `game/audio/sfx/<apelido>.ogg`. Os gerados por síntese (`tools/gerar_audio.py`) são: telefone, tiro, sino, sussurros, coração, impacto, chama, vento, moedas, estática, explosão, água, grito, sucesso, falha. Os demais vêm do pacote (portas, passos, páginas, campainha de bicicleta, interface).

## Fonte de máquina de escrever

Coloque `game/fonts/maquina.ttf` para cartas e diário. Sem ela, usa a fonte padrão do Ren'Py.

