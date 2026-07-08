import requests

from config import IPTV_URL


def descargar_lista():

    print("Descargando lista IPTV...")

    respuesta = requests.get(
        IPTV_URL,
        timeout=60,
        headers={
            "User-Agent": "IPTV-Champions-Manager/1.0"
        }
    )

    respuesta.raise_for_status()

    return respuesta.text.splitlines()