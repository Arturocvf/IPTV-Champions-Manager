import os
import subprocess

from config import VLC_PATHS


def buscar_vlc():

    for ruta in VLC_PATHS:
        if os.path.exists(ruta):
            return ruta

    raise FileNotFoundError


def abrir_lista(ruta_lista):

    vlc = buscar_vlc()

    subprocess.Popen([
        vlc,
        ruta_lista
    ])


def abrir_canal(url):

    vlc = buscar_vlc()

    subprocess.Popen([
        vlc,
        url
    ])