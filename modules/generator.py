from config import OUTPUT_FILE, CHAMPIONS_CHANNELS


def filtrar_champions(canales):

    resultado = []

    for canal in canales:

        nombre = canal.name.lower()

        for patron in CHAMPIONS_CHANNELS:

            if patron.lower() in nombre:
                resultado.append(canal)
                break

    return sorted(resultado, key=lambda c: c.name.lower())


def guardar_m3u(canales):

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        f.write("#EXTM3U\n")

        for canal in canales:

            f.write(
                f'#EXTINF:-1 tvg-id="{canal.tvg_id}" '
                f'tvg-name="{canal.tvg_name}" '
                f'group-title="{canal.group}",{canal.name}\n'
            )

            f.write(canal.url + "\n")