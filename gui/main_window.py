import customtkinter as ctk

from modules.downloader import descargar_lista
from modules.parser import parse_m3u
from modules.generator import filtrar_champions, guardar_m3u


class MainWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("IPTV Champions Manager")
        self.geometry("900x650")

        self.canales = []

        self.titulo = ctk.CTkLabel(
            self,
            text="IPTV Champions Manager",
            font=("Arial",24,"bold")
        )

        self.titulo.pack(pady=15)

        self.buscar = ctk.CTkEntry(
            self,
            placeholder_text="Buscar canal..."
        )

        self.buscar.pack(fill="x", padx=20)

        self.buscar.bind("<KeyRelease>", self.buscar_canales)

        self.lista = ctk.CTkTextbox(
            self,
            width=820,
            height=450
        )

        self.lista.pack(pady=15)

        self.actualizar = ctk.CTkButton(
            self,
            text="Actualizar",
            command=self.actualizar_lista
        )

        self.actualizar.pack()

    def actualizar_lista(self):

        self.lista.delete("1.0","end")

        lineas = descargar_lista()

        canales = parse_m3u(lineas)

        self.canales = filtrar_champions(canales)

        guardar_m3u(self.canales)

        for canal in self.canales:

            self.lista.insert(
                "end",
                canal.name+"\n"
            )

    def buscar_canales(self,event):

        texto = self.buscar.get().lower()

        self.lista.delete("1.0","end")

        for canal in self.canales:

            if texto in canal.name.lower():

                self.lista.insert(
                    "end",
                    canal.name+"\n"
                )