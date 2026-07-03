import requests
from config import IPTV_URL

def descargar_lista():
    print("Descargando lista IPTV...")

    respuesta = requests.get(IPTV_URL, timeout=30)
    respuesta.raise_for_status()

    return respuesta.text.splitlines()
