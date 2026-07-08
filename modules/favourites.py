import json
import os

from config import FAVOURITES_FILE


def cargar_favoritos():

    if not os.path.exists(FAVOURITES_FILE):
        return []

    try:
        with open(FAVOURITES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def guardar_favoritos(favoritos):

    with open(FAVOURITES_FILE, "w", encoding="utf-8") as f:
        json.dump(
            sorted(favoritos),
            f,
            indent=4,
            ensure_ascii=False
        )


def es_favorito(nombre):

    return nombre in cargar_favoritos()


def alternar_favorito(nombre):

    favoritos = cargar_favoritos()

    if nombre in favoritos:
        favoritos.remove(nombre)
    else:
        favoritos.append(nombre)

    guardar_favoritos(favoritos)