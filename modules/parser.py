from dataclasses import dataclass


@dataclass
class Channel:
    name: str
    url: str
    group: str = ""
    tvg_id: str = ""
    tvg_name: str = ""
    logo: str = ""


def extraer(cadena, atributo):

    buscar = atributo + '="'

    if buscar not in cadena:
        return ""

    return cadena.split(buscar)[1].split('"')[0]


def parse_m3u(lines):

    canales = []

    info = None

    for linea in lines:

        linea = linea.strip()

        if not linea:
            continue

        if linea.startswith("#EXTINF"):
            info = linea
            continue

        if info and not linea.startswith("#"):

            nombre = info.split(",")[-1].strip()

            canales.append(
                Channel(
                    name=nombre,
                    url=linea,
                    group=extraer(info, "group-title"),
                    tvg_id=extraer(info, "tvg-id"),
                    tvg_name=extraer(info, "tvg-name"),
                    logo=extraer(info, "tvg-logo")
                )
            )

            info = None

    return canales