"""
Configuración general de IPTV Champions Manager
"""

import os

# =====================================================
# CARPETAS
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

os.makedirs(DATA_DIR, exist_ok=True)

# =====================================================
# IPTV
# =====================================================

# Lista IPTV principal
IPTV_URL = "https://iptv-org.github.io/iptv/categories/sports.m3u"

# =====================================================
# ARCHIVOS
# =====================================================

OUTPUT_FILE = os.path.join(DATA_DIR, "Champions.m3u")
FAVOURITES_FILE = os.path.join(DATA_DIR, "favourites.json")
EPG_FILE = os.path.join(DATA_DIR, "epg.xml")

# =====================================================
# EPG
# =====================================================

EPG_URL = "https://epgshare01.online/epgshare01/epg_ripper_ALL_SOURCES1.xml.gz"

# =====================================================
# CANALES PRIORITARIOS
# =====================================================

CHAMPIONS_CHANNELS = [
    "TNT Sports",
    "Movistar Liga de Campeones",
    "Canal+",
    "Canal+ Foot",
    "Sky Sport",
    "Sport TV",
    "Ziggo Sport",
    "Digi Sport",
    "Arena Sport",
    "beIN Sports",
    "SuperSport"
]

# =====================================================
# EQUIPOS FAVORITOS
# =====================================================

FAVOURITE_TEAMS = [
    "Villarreal",
    "Villarreal CF"
]

# =====================================================
# COMPETICIONES FAVORITAS
# =====================================================

FAVOURITE_COMPETITIONS = [
    "UEFA Champions League",
    "Champions League",
    "UEFA Europa League",
    "Europa League",
    "Conference League",
    "LaLiga",
    "Copa del Rey",
    "Supercopa de España"
]

# =====================================================
# PALABRAS CLAVE PARA DETECTAR PARTIDOS
# =====================================================

MATCH_KEYWORDS = [

    # Competiciones
    "champions",
    "uefa",
    "ucl",
    "europa league",
    "conference league",
    "laliga",
    "liga",
    "copa del rey",
    "supercopa",

    # Villarreal
    "villarreal",
    "villarreal cf",

    # España
    "real madrid",
    "barcelona",
    "atletico",
    "atlético",
    "valencia",
    "sevilla",
    "betis",
    "athletic",
    "real sociedad",
    "girona",
    "celta",
    "mallorca",
    "osasuna",
    "espanyol",
    "getafe",
    "rayo",
    "alaves",
    "alavés",
    "las palmas",

    # Europa
    "liverpool",
    "arsenal",
    "chelsea",
    "tottenham",
    "manchester city",
    "manchester united",
    "newcastle",

    "psg",
    "paris",

    "bayern",
    "dortmund",
    "leverkusen",
    "leipzig",

    "inter",
    "milan",
    "juventus",
    "napoli",
    "roma",
    "lazio",
    "atalanta",

    "benfica",
    "porto",
    "sporting",

    "ajax",
    "feyenoord",
    "psv",

    "galatasaray",
    "fenerbahce",
    "celtic",
    "rangers"
]

# =====================================================
# VLC
# =====================================================

VLC_PATHS = [
    r"C:\Program Files\VideoLAN\VLC\vlc.exe",
    r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe"
]

# =====================================================
# APLICACIÓN
# =====================================================

APP_NAME = "IPTV Champions Manager"
APP_VERSION = "1.0"

WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 720