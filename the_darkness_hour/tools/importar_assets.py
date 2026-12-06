#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Importa para dentro do jogo apenas os assets usados do pacote
"Everyday Life - Complete Collection" (DadddyDarko).

Por que um script? A licenca do pacote proibe publicar os arquivos soltos em
repositorio publico. Entao as pastas de destino ficam fora do git (.gitignore)
e qualquer pessoa com a propria copia do pacote reconstroi tudo com:

    python tools/importar_assets.py "CAMINHO/PARA/Everyday_Life"

Usa somente a biblioteca padrao do Python 3.
"""

import csv
import os
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROJETO = os.path.dirname(AQUI)
JOGO = os.path.join(PROJETO, "game")
PADRAO = os.path.join(os.path.dirname(PROJETO),
                      "EverydayLife_Complete_Collection_v2.3", "Everyday_Life")

TEMPOS = ("day", "sunset", "night")

# (area, slug) dos cenarios usados pelo jogo. Cada um vem em dia/por do sol/noite.
CENARIOS = [
    ("community", "police_reception"), ("community", "chapel_exterior"),
    ("community", "wedding_hall"), ("community", "town_square"),
    ("community", "public_library"), ("community", "neighborhood_meeting_room"),
    ("home", "bedroom"), ("home", "living_room"), ("home", "detached_house_front"),
    ("home", "residential_lane"), ("home", "back_garden"),
    ("school", "front_gate"), ("school", "hallway"), ("school", "classroom"),
    ("school", "entrance_lobby"), ("school", "staff_room"), ("school", "stairwell"),
    ("school", "auditorium"), ("school", "gymnasium"), ("school", "athletics_track"),
    ("school", "science_lab"), ("school", "library"), ("school", "rooftop"),
    ("school", "student_council_room"),
    ("town", "shopping_street"), ("town", "park"), ("town", "small_office"),
    ("outdoors", "riverbank"), ("outdoors", "hilltop"), ("outdoors", "beach"),
    ("food", "seaside_diner"),
    ("shops", "record_shop"), ("shops", "hardware_shop"), ("shops", "electronics_shop"),
    ("shops", "indoor_mall_atrium"), ("shops", "secondhand_shop"),
    ("transit", "bicycle_parking"), ("transit", "coastal_road"),
    ("health", "hospital_corridor"), ("health", "hospital_room"),
    ("leisure", "cinema_lobby"), ("leisure", "cinema_auditorium"), ("leisure", "arcade"),
    ("leisure", "indoor_court"), ("leisure", "karaoke_room"),
    ("leisure", "outdoor_amphitheater"),
    ("college", "lecture_hall"),
    ("work", "radio_studio"),
    ("waterfront", "pier"), ("waterfront", "marina"), ("waterfront", "breakwater"),
    ("waterfront", "boathouse_interior"),
    ("nature", "forest_trail"), ("nature", "woodland_clearing"), ("nature", "rocky_cove"),
    ("nature", "coastal_pine_walk"), ("nature", "rural_footbridge"),
    ("nature", "mountain_stream"),
    ("mystery", "antique_shop"), ("mystery", "old_coastal_house"),
    ("mystery", "service_alley"), ("mystery", "storage_basement"),
    ("mystery", "archive_room"), ("mystery", "closed_storefront"),
]

# Personagens do pacote usados pelo elenco (id do pacote).
PERSONAGENS = [
    "golden_athlete", "tattooed_resident", "cardigan_student", "sporty_student",
    "creative_student", "office_worker", "coastal_resident", "jacket_student",
    "shopkeeper", "older_man", "teacher", "older_woman", "cafe_worker", "florist",
]
# Quem tambem recebe a roupa de chuva (Dia 3).
COM_CAPA = ["golden_athlete", "tattooed_resident", "cardigan_student",
            "sporty_student", "creative_student", "jacket_student", "older_man",
            "office_worker"]

CLIMA = {"light_rain": 48, "heavy_rain": 48, "drifting_fog": 96, "falling_leaves": 96}

TRANSICOES = ["diamond_iris", "mosaic_tiles", "lantern_glow", "shoreline_sweep",
              "train_doors", "postcard_diagonal", "crosswalk", "sunset_horizon"]

CGS = ["cafe_letter", "school_umbrella", "station_departure", "beach_keepsake",
       "bedroom_journal", "shrine_wish"]

FRENTES = ["classroom_desk", "cafe_table", "park_railing", "curtains"]

# id do pacote -> categoria (pasta) dos icones de item.
ITENS = {
    "el_prop_chef_knife": "home_kitchen", "el_prop_portable_radio": "technology",
    "el_prop_sealed_letter": "paper_memories", "el_prop_open_letter": "paper_memories",
    "el_prop_diary": "paper_memories", "el_prop_event_ticket": "paper_memories",
    "el_prop_folded_map": "paper_memories", "el_prop_newspaper": "paper_memories",
    "el_prop_film_strip": "paper_memories", "el_prop_clipboard": "paper_memories",
    "el_prop_sandwich": "food_drinks", "el_prop_chocolate_bar": "food_drinks",
    "el_prop_milk_carton": "food_drinks", "el_prop_takeaway_coffee": "food_drinks",
    "el_prop_necklace": "personal", "el_prop_ring": "personal",
    "el_prop_candle": "gifts_festival", "el_prop_music_box": "gifts_festival",
    "el_prop_hiking_backpack": "travel_coast", "el_prop_compass": "travel_coast",
    "el_prop_binoculars": "travel_coast", "el_prop_sea_glass": "travel_coast",
    "el_prop_driftwood": "travel_coast",
    "el_prop_antique_key": "mystery", "el_prop_lockpick_set": "mystery",
    "el_prop_magnifying_glass": "mystery", "el_prop_flashlight": "mystery",
    "el_prop_lantern": "mystery", "el_prop_evidence_bag": "mystery",
    "el_prop_torn_photo": "mystery", "el_prop_burned_note": "mystery",
    "el_prop_cassette_tape": "mystery", "el_prop_reel_tape": "mystery",
    "el_prop_crumpled_paper": "mystery", "el_prop_mysterious_box": "mystery",
    "el_prop_metal_badge": "mystery", "el_prop_wax_seal_stamp": "mystery",
    "el_prop_coins": "work_community", "el_prop_first_aid_kit": "work_community",
    "el_prop_bandage": "work_community",
}

copiados = 0
faltando = []


def copiar(origem, destino):
    """Copia um arquivo criando as pastas; registra o que nao existir."""
    global copiados
    if not os.path.isfile(origem):
        faltando.append(origem)
        return
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    shutil.copyfile(origem, destino)
    copiados += 1


def copiar_pasta(origem, destino, sufixo=(".png", ".ogg")):
    if not os.path.isdir(origem):
        faltando.append(origem)
        return
    for nome in sorted(os.listdir(origem)):
        if nome.lower().endswith(sufixo):
            copiar(os.path.join(origem, nome), os.path.join(destino, nome))


def main():
    pacote = sys.argv[1] if len(sys.argv) > 1 else PADRAO
    if not os.path.isdir(os.path.join(pacote, "01_Backgrounds")):
        print("Pacote nao encontrado em:", pacote)
        print("Uso: python tools/importar_assets.py CAMINHO/PARA/Everyday_Life")
        return 2
    raiz = os.path.dirname(pacote)          # os CSVs usam caminhos "Everyday_Life/..."
    img = os.path.join(JOGO, "images", "el")
    gui = os.path.join(JOGO, "gui", "el")
    aud = os.path.join(JOGO, "audio", "el")

    # --- Cenarios (arte nativa 640x360; o jogo amplia 3x sem suavizar) ---
    for area, slug in CENARIOS:
        for t in TEMPOS:
            nome = "el_%s_%s_%s.png" % (area, slug, t)
            copiar(os.path.join(pacote, "01_Backgrounds", "Backgrounds", "native", area, nome),
                   os.path.join(img, "bg", "%s_%s.png" % (slug, t)))

    # --- Personagens (192x320 nativo), roupa original e de chuva, em pe ---
    catalogo = os.path.join(pacote, "02_Characters", "Character_Catalogue.csv")
    with open(catalogo, encoding="utf-8-sig", newline="") as f:
        for linha in csv.DictReader(f):
            pid = linha["character"]
            if pid not in PERSONAGENS or linha["pose"] != "standing":
                continue
            roupa = linha["outfit"]
            if roupa == "original":
                prefixo = ""
            elif roupa == "rainwear" and pid in COM_CAPA:
                prefixo = "chuva_"
            else:
                continue
            destino = os.path.join(img, "chars", pid, "%s%s_%s.png" % (
                prefixo, linha["expression"], linha["lighting"]))
            copiar(os.path.join(raiz, linha["native"].replace("/", os.sep)), destino)

    # --- Clima animado ---
    for efeito, quadros in CLIMA.items():
        for i in range(quadros):
            copiar(os.path.join(pacote, "04_Scene", "Animated_Weather", "PNG", "native", efeito,
                                "el_weather_%s_%03d.png" % (efeito, i)),
                   os.path.join(img, "clima", efeito, "%03d.png" % i))

    # --- Mascaras de transicao (1080p) ---
    for nome in TRANSICOES:
        copiar(os.path.join(pacote, "04_Scene", "Scene_Transitions", "game", "everyday_transitions",
                            "masks", "el_transition_%s_1080p.png" % nome),
               os.path.join(img, "trans", "%s.png" % nome))

    # --- Mapa da cidade e marcadores ---
    for t in TEMPOS:
        copiar(os.path.join(pacote, "04_Scene", "Town_Map", "Images", "el_town_map_%s.png" % t),
               os.path.join(img, "mapa", "mapa_%s.png" % t))
    for estado in ("idle", "hover", "selected"):
        copiar(os.path.join(pacote, "04_Scene", "Town_Map", "Images",
                            "el_town_marker_%s_1080p.png" % estado),
               os.path.join(img, "mapa", "marcador_%s.png" % estado))

    # --- Ilustracoes de momento (CG) e molduras de primeiro plano ---
    for nome in CGS:
        copiar(os.path.join(pacote, "04_Scene", "Story_Moments", "Images", "el_cg_%s.png" % nome),
               os.path.join(img, "cg", "%s.png" % nome))
    for nome in FRENTES:
        for t in TEMPOS:
            copiar(os.path.join(pacote, "04_Scene", "Foreground_Overlays", "native",
                                "el_fg_%s_%s.png" % (nome, t)),
                   os.path.join(img, "frente", "%s_%s.png" % (nome, t)))

    # --- Icones e artes de inspecao dos itens ---
    for pid, categoria in ITENS.items():
        curto = pid.replace("el_prop_", "")
        base = os.path.join(pacote, "04_Scene", "Story_Props", "PNG")
        copiar(os.path.join(base, "icon", "1080p", categoria, pid + ".png"),
               os.path.join(img, "itens", curto + "_icone.png"))
        copiar(os.path.join(base, "inspection", "1080p", categoria, pid + ".png"),
               os.path.join(img, "itens", curto + ".png"))

    # --- Interface (tema Midnight, 1080p) ---
    copiar_pasta(os.path.join(pacote, "03_UI", "Dialogue_UI", "PNG", "1080p", "midnight"),
                 os.path.join(gui, "ui"))
    copiar_pasta(os.path.join(pacote, "03_UI", "Phone_and_Journal", "PNG", "1080p", "midnight"),
                 os.path.join(gui, "pj"))
    copiar_pasta(os.path.join(pacote, "03_UI", "Relationship_and_Route_UI", "PNG", "1080p", "midnight"),
                 os.path.join(gui, "rel"))

    # --- Audio ---
    copiar_pasta(os.path.join(pacote, "05_Audio", "Music_OGG", "OGG", "Loop"),
                 os.path.join(aud, "music"))
    for sub, dest in (("Ambience", "amb"), ("Everyday", "sfx"), ("Interface", "ui")):
        copiar_pasta(os.path.join(pacote, "05_Audio", "Sound_Effects", "OGG", sub),
                     os.path.join(aud, dest))

    print("Arquivos copiados:", copiados)
    if faltando:
        print("NAO ENCONTRADOS (%d):" % len(faltando))
        for caminho in faltando[:40]:
            print("  -", caminho)
    return 0


if __name__ == "__main__":
    sys.exit(main())
