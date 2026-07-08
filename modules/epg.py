import gzip
import os
import shutil
import time
import requests
import xml.etree.ElementTree as ET
from datetime import datetime

from config import (
    EPG_URL,
    EPG_FILE,
    MATCH_KEYWORDS
)


def epg_actualizada():

    if not os.path.exists(EPG_FILE):
        return False

    return (time.time() - os.path.getmtime(EPG_FILE)) < 86400


def descargar_epg():

    if epg_actualizada():
        return EPG_FILE

    os.makedirs(os.path.dirname(EPG_FILE), exist_ok=True)

    temporal = EPG_FILE + ".gz"

    print("Descargando EPG...")

    r = requests.get(
        EPG_URL,
        stream=True,
        timeout=180
    )

    r.raise_for_status()

    with open(temporal, "wb") as f:
        for bloque in r.iter_content(1024 * 1024):
            if bloque:
                f.write(bloque)

    print("Descomprimiendo EPG...")

    with gzip.open(temporal, "rb") as origen:
        with open(EPG_FILE, "wb") as destino:
            shutil.copyfileobj(origen, destino)

    os.remove(temporal)

    return EPG_FILE


def detectar_partido(titulo):

    titulo = titulo.lower()

    for palabra in MATCH_KEYWORDS:
        if palabra.lower() in titulo:
            return True

    return False


def obtener_partidos():

    descargar_epg()

    partidos = []

    ahora = datetime.utcnow()

    for _, programa in ET.iterparse(EPG_FILE, events=("end",)):

        if programa.tag != "programme":
            continue

        titulo = programa.findtext("title", default="")

        if not detectar_partido(titulo):
            programa.clear()
            continue

        inicio = programa.attrib.get("start", "")

        try:
            fecha = datetime.strptime(
                inicio[:14],
                "%Y%m%d%H%M%S"
            )
        except Exception:
            programa.clear()
            continue

        if fecha < ahora:
            programa.clear()
            continue

        partidos.append({

            "titulo": titulo,

            "inicio": fecha,

            "canal": programa.attrib.get(
                "channel",
                ""
            ),

            "descripcion": programa.findtext(
                "desc",
                default=""
            )

        })

        programa.clear()

    partidos.sort(
        key=lambda p: p["inicio"]
    )

    return partidos