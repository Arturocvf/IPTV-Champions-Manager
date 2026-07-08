"""
IPTV Champions Manager
Versión 1.0
"""

import customtkinter as ctk

from config import APP_NAME
from gui.main_window import MainWindow


def configurar_aplicacion():
    """
    Configuración global de la interfaz.
    """

    ctk.set_appearance_mode("System")      # System / Dark / Light
    ctk.set_default_color_theme("blue")


def main():

    configurar_aplicacion()

    app = MainWindow()

    app.title(APP_NAME)

    app.mainloop()


if __name__ == "__main__":
    main()