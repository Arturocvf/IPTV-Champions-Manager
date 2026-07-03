from config import CHAMPIONS_CHANNELS, OUTPUT_FILE
from modules.parser import Channel


def filtrar_champions(channels: list[Channel]) -> list[Channel]:
    """Devuelve únicamente los canales relacionados con la Champions."""

    resultado = []

    for channel in channels:

        texto = (
            channel.name + " " +
            channel.group + " " +
            channel.tvg_name
        ).lower()

        if any(nombre.lower() in texto for nombre in CHAMPIONS_CHANNELS):
            resultado.append(channel)

    return resultado


def guardar_m3u(channels: list[Channel]):

    with open(OUTPUT_FILE, "w", encoding="utf-8") as archivo:

        archivo.write("#EXTM3U\n")

        for canal in channels:

            archivo.write(
                f'#EXTINF:-1 group-title="{canal.group}",{canal.name}\n'
            )

            archivo.write(canal.url + "\n")