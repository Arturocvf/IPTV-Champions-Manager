import os
import threading
import customtkinter as ctk
from tkinter import Listbox, END, messagebox

from config import (
    APP_NAME,
    WINDOW_WIDTH,
    WINDOW_HEIGHT
)

from modules.downloader import descargar_lista
from modules.resources import resource_path
from modules.parser import parse_m3u
from modules.generator import filtrar_champions, guardar_m3u
from modules.vlc import abrir_lista, abrir_canal
from modules.favourites import (
    cargar_favoritos,
    alternar_favorito
)
from modules.epg import obtener_partidos


class MainWindow(ctk.CTk):

    def __init__(self):

        super().__init__()
        try:
            self.iconbitmap(resource_path("assets/icon.ico"))
        except Exception:
            pass
        self.title(APP_NAME)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        self.canales = []
        self.canales_visibles = []

        self.partido_villarreal = None
        self.proximo_partido = None
        self.otros_partidos = []

        self.crear_interfaz()

    # -------------------------------------------------

    def crear_interfaz(self):

        titulo = ctk.CTkLabel(
            self,
            text=APP_NAME,
            font=("Arial", 24, "bold")
        )

        titulo.pack(pady=10)

        self.buscar = ctk.CTkEntry(
            self,
            placeholder_text="Buscar canal..."
        )

        self.buscar.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.buscar.bind(
            "<KeyRelease>",
            self.buscar_canales
        )

        cuerpo = ctk.CTkFrame(self)

        cuerpo.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # ===========================
        # LISTA DE CANALES
        # ===========================

        self.lista = Listbox(
            cuerpo,
            width=60,
            height=28,
            activestyle="dotbox"
        )

        self.lista.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        self.lista.bind(
            "<<ListboxSelect>>",
            self.mostrar_info
        )

        self.lista.bind(
            "<Double-Button-1>",
            self.abrir_canal_seleccionado
        )

        self.lista.bind(
            "<Button-3>",
            self.cambiar_favorito
        )

        # ===========================
        # PANEL DERECHO
        # ===========================

        self.panel = ctk.CTkFrame(
            cuerpo,
            width=340
        )

        self.panel.pack(
            side="right",
            fill="y"
        )

        # ======================================
        # PARTIDOS DESTACADOS
        # ======================================

        ctk.CTkLabel(
            self.panel,
            text="⚽ PARTIDOS DESTACADOS",
            font=("Arial", 18, "bold")
        ).pack(pady=(10,5))

        self.partidos_box = ctk.CTkTextbox(
            self.panel,
            width=300,
            height=210
        )

        self.partidos_box.pack(
            padx=10,
            pady=(0,10),
            fill="x"
        )

        self.partidos_box.insert(
            "1.0",
            "Pulsa ACTUALIZAR para buscar partidos."
        )

        self.partidos_box.configure(
            state="disabled"
        )

        self.btn_ver_villarreal = ctk.CTkButton(
            self.panel,
            text="▶ Ver partido del Villarreal",
            command=self.ver_partido_villarreal,
            state="disabled"
        )

        self.btn_ver_villarreal.pack(
            padx=10,
            pady=(0,5),
            fill="x"
        )

        self.btn_ver_destacado = ctk.CTkButton(
            self.panel,
            text="▶ Ver siguiente partido",
            command=self.ver_partido_destacado,
            state="disabled"
        )

        self.btn_ver_destacado.pack(
            padx=10,
            pady=(0,15),
            fill="x"
        )

        # ======================================
        # INFORMACIÓN DEL CANAL
        # ======================================

        ctk.CTkLabel(
            self.panel,
            text="Información del canal",
            font=("Arial",18,"bold")
        ).pack(pady=(10,5))

        self.lbl_nombre = ctk.CTkLabel(
            self.panel,
            text="Canal:",
            justify="left",
            wraplength=300
        )

        self.lbl_nombre.pack(anchor="w", padx=10)

        self.lbl_grupo = ctk.CTkLabel(
            self.panel,
            text="Grupo:",
            justify="left",
            wraplength=300
        )

        self.lbl_grupo.pack(anchor="w", padx=10)

        self.lbl_tvgid = ctk.CTkLabel(
            self.panel,
            text="tvg-id:",
            justify="left",
            wraplength=300
        )

        self.lbl_tvgid.pack(anchor="w", padx=10)

        self.lbl_tvgname = ctk.CTkLabel(
            self.panel,
            text="tvg-name:",
            justify="left",
            wraplength=300
        )

        self.lbl_tvgname.pack(anchor="w", padx=10)

        self.lbl_url = ctk.CTkLabel(
            self.panel,
            text="URL:",
            justify="left",
            wraplength=300
        )

        self.lbl_url.pack(anchor="w", padx=10)

                # ======================================
        # BOTONES INFERIORES
        # ======================================

        botones = ctk.CTkFrame(self)
        botones.pack(
            fill="x",
            pady=5
        )

        btn_actualizar = ctk.CTkButton(
            botones,
            text="Actualizar",
            command=self.actualizar_lista
        )
        btn_actualizar.pack(
            side="left",
            padx=5
        )

        btn_partidos = ctk.CTkButton(
            botones,
            text="Actualizar Partidos",
            command=self.actualizar_partidos
        )
        btn_partidos.pack(
            side="left",
            padx=5
        )

        btn_lista = ctk.CTkButton(
            botones,
            text="Abrir Champions.m3u",
            command=self.abrir_lista_generada
        )
        btn_lista.pack(
            side="left",
            padx=5
        )

    # -------------------------------------------------


    def rellenar_lista(self, canales):

        favoritos = cargar_favoritos()

        self.lista.delete(0, END)
        self.canales_visibles = []

        canales = sorted(
            canales,
            key=lambda c: (
                c.name not in favoritos,
                c.name.lower()
            )
        )

        for canal in canales:

            nombre = canal.name

            if canal.name in favoritos:
                nombre = "* " + nombre

            self.lista.insert(
                END,
                nombre
            )

            self.canales_visibles.append(canal)
    # -------------------------------------------------

    def actualizar_lista(self):

        try:

            self.lista.delete(0, END)

            lineas = descargar_lista()

            canales = parse_m3u(lineas)

            self.canales = filtrar_champions(canales)

            guardar_m3u(self.canales)

            self.rellenar_lista(self.canales)

            #
            # Detectar partidos destacados
            #

            # self.actualizar_panel_partidos()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # -------------------------------------------------

    def buscar_canales(self, event=None):

        texto = self.buscar.get().lower()

        if texto == "":

            self.rellenar_lista(
                self.canales
            )

            return

        resultado = []

        for canal in self.canales:

            if (
                texto in canal.name.lower()
                or texto in canal.group.lower()
                or texto in canal.tvg_name.lower()
            ):

                resultado.append(canal)

        self.rellenar_lista(resultado)

    # -------------------------------------------------
    def mostrar_info(self, event=None):

        seleccion = self.lista.curselection()

        if not seleccion:
            self.limpiar_panel()
            return

        canal = self.canales_visibles[seleccion[0]]

        self.lbl_nombre.configure(
            text=f"Canal:\n{canal.name}"
        )

        self.lbl_grupo.configure(
            text=f"Grupo:\n{canal.group or '-'}"
        )

        self.lbl_tvgid.configure(
            text=f"tvg-id:\n{canal.tvg_id or '-'}"
        )

        self.lbl_tvgname.configure(
            text=f"tvg-name:\n{canal.tvg_name or '-'}"
        )

        self.lbl_url.configure(
            text=f"URL:\n{canal.url[:120]}"
        )

    # -------------------------------------------------

    def abrir_canal_seleccionado(self, event=None):

        seleccion = self.lista.curselection()

        if not seleccion:
            return

        canal = self.canales_visibles[seleccion[0]]

        try:

            abrir_canal(canal.url)

        except FileNotFoundError:

            messagebox.showerror(
                "Error",
                "No se ha encontrado VLC instalado."
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # -------------------------------------------------

    def cambiar_favorito(self, event=None):

        seleccion = self.lista.curselection()

        if not seleccion:
            return

        canal = self.canales_visibles[
            seleccion[0]
        ]

        alternar_favorito(canal.name)

        self.buscar_canales()

    # -------------------------------------------------
    # -------------------------------------------------

    def actualizar_partidos(self):

        self.partidos_box.configure(state="normal")
        self.partidos_box.delete("1.0", "end")

        self.partidos_box.insert(
            "1.0",
            "Analizando EPG...\n\nEsto puede tardar varios minutos..."
        )

        self.partidos_box.configure(state="disabled")

        import threading

        hilo = threading.Thread(
            target=self.actualizar_panel_partidos,
            daemon=True
        )

        hilo.start()
    def abrir_lista_generada(self):

        from modules.resources import resource_path

        ruta = resource_path("data/Champions.m3u")

        if not os.path.exists(ruta):

            messagebox.showwarning(
                "Aviso",
                "Primero debes actualizar la lista."
            )

            return

        try:

            abrir_lista(ruta)

        except FileNotFoundError:

            messagebox.showerror(
                "Error",
                "No se ha encontrado VLC instalado."
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # -------------------------------------------------    
    def actualizar_panel_partidos(self):

        self.partido_villarreal = None
        self.proximo_partido = None
        self.otros_partidos = []

        try:

            partidos = obtener_partidos()

        except Exception:

            self.partidos_box.configure(state="normal")
            self.partidos_box.delete("1.0", "end")
            self.partidos_box.insert(
                "1.0",
                "No se ha podido leer la EPG."
            )
            self.partidos_box.configure(state="disabled")
            return

        if not partidos:

            self.partidos_box.configure(state="normal")
            self.partidos_box.delete("1.0", "end")
            self.partidos_box.insert(
                "1.0",
                "No se han encontrado partidos."
            )
            self.partidos_box.configure(state="disabled")

            self.btn_ver_villarreal.configure(state="disabled")
            self.btn_ver_destacado.configure(state="disabled")

            return

        for partido in partidos:

            titulo = partido["titulo"].lower()

            if (
                "villarreal" in titulo
                or "villarreal cf" in titulo
            ):

                self.partido_villarreal = partido
                break

        if self.partido_villarreal:

            restantes = [
                p
                for p in partidos
                if p != self.partido_villarreal
            ]

        else:

            restantes = partidos

        if restantes:
            self.proximo_partido = restantes[0]

        if len(restantes) > 1:
            self.otros_partidos = restantes[1:6]

        self.mostrar_partidos()

    # -------------------------------------------------

    def mostrar_partidos(self):

        texto = ""

        #
        # Villarreal
        #

        if self.partido_villarreal:

            p = self.partido_villarreal

            texto += "🟢 PARTIDO DEL VILLARREAL\n\n"

            texto += p["titulo"] + "\n"

            texto += (
                p["inicio"].strftime("%d/%m %H:%M")
                + "\n"
            )

            texto += p["canal"] + "\n\n"

            self.btn_ver_villarreal.configure(
                state="normal"
            )

        else:

            texto += (
                "🟢 No hay partido del Villarreal "
                "detectado.\n\n"
            )

            self.btn_ver_villarreal.configure(
                state="disabled"
            )

        texto += "────────────────────\n\n"

        #
        # Próximo partido
        #

        if self.proximo_partido:

            p = self.proximo_partido

            texto += "🟡 PRÓXIMO PARTIDO\n\n"

            texto += p["titulo"] + "\n"

            texto += (
                p["inicio"].strftime("%d/%m %H:%M")
                + "\n"
            )

            texto += p["canal"] + "\n\n"

            self.btn_ver_destacado.configure(
                state="normal"
            )

        else:

            texto += (
                "No hay próximos partidos.\n\n"
            )

            self.btn_ver_destacado.configure(
                state="disabled"
            )

        #
        # Otros
        #

        if self.otros_partidos:

            texto += "────────────────────\n\n"

            texto += "🔵 OTROS PARTIDOS\n\n"

            for partido in self.otros_partidos:

                texto += (
                    partido["inicio"].strftime("%d/%m %H:%M")
                    + "  "
                    + partido["titulo"]
                    + "\n"
                )

        self.partidos_box.configure(
            state="normal"
        )

        self.partidos_box.delete(
            "1.0",
            "end"
        )

        self.partidos_box.insert(
            "1.0",
            texto
        )

        self.partidos_box.configure(
            state="disabled"
        )

    # -------------------------------------------------    
    # -------------------------------------------------

    def buscar_canal_por_epg(self, partido):

        if partido is None:
            return None

        canal_epg = partido.get(
            "canal",
            ""
        ).lower()

        #
        # 1. Buscar por tvg-id
        #

        for canal in self.canales:

            if canal.tvg_id.lower() == canal_epg:
                return canal

        #
        # 2. Buscar por tvg-name
        #

        for canal in self.canales:

            if canal.tvg_name.lower() == canal_epg:
                return canal

        #
        # 3. Buscar por nombre
        #

        for canal in self.canales:

            nombre = canal.name.lower()

            if (
                canal_epg in nombre
                or nombre in canal_epg
            ):
                return canal

        return None

    # -------------------------------------------------

    def abrir_partido(self, partido):

        canal = self.buscar_canal_por_epg(
            partido
        )

        if canal is None:

            messagebox.showwarning(
                "Canal no encontrado",
                "No se ha encontrado un canal IPTV asociado a este partido."
            )

            return

        try:

            abrir_canal(
                canal.url
            )

        except FileNotFoundError:

            messagebox.showerror(
                "Error",
                "No se ha encontrado VLC instalado."
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # -------------------------------------------------

    def ver_partido_villarreal(self):

        if self.partido_villarreal is None:

            messagebox.showinfo(
                "Información",
                "No hay ningún partido del Villarreal detectado."
            )

            return

        self.abrir_partido(
            self.partido_villarreal
        )

    # -------------------------------------------------

    def ver_partido_destacado(self):

        if self.proximo_partido is None:

            messagebox.showinfo(
                "Información",
                "No hay ningún partido destacado."
            )

            return

        self.abrir_partido(
            self.proximo_partido
        )

    # -------------------------------------------------    
    # -------------------------------------------------

    def refrescar_panel(self):

        """
        Refresca el panel de información del canal.
        """

        seleccion = self.lista.curselection()

        if not seleccion:
            self.limpiar_panel()
            return

        self.mostrar_info()

    # -------------------------------------------------

    def limpiar_panel(self):

        self.lbl_nombre.configure(
            text="Canal:"
        )

        self.lbl_grupo.configure(
            text="Grupo:"
        )

        self.lbl_tvgid.configure(
            text="tvg-id:"
        )

        self.lbl_tvgname.configure(
            text="tvg-name:"
        )

        self.lbl_url.configure(
            text="URL:"
        )

    # -------------------------------------------------

    def buscar_partidos_equipo(self, equipo):

        """
        Devuelve todos los partidos donde aparezca un equipo.
        Preparado para futuras versiones.
        """

        try:

            partidos = obtener_partidos()

        except Exception:

            return []

        equipo = equipo.lower()

        resultado = []

        for partido in partidos:

            if equipo in partido["titulo"].lower():

                resultado.append(partido)

        return resultado

    # -------------------------------------------------

    def buscar_partidos_competicion(self, competicion):

        """
        Devuelve todos los partidos de una competición.
        Preparado para futuras versiones.
        """

        try:

            partidos = obtener_partidos()

        except Exception:

            return []

        competicion = competicion.lower()

        resultado = []

        for partido in partidos:

            descripcion = partido.get(
                "descripcion",
                ""
            ).lower()

            titulo = partido["titulo"].lower()

            if (
                competicion in titulo
                or competicion in descripcion
            ):

                resultado.append(partido)

        return resultado

    # -------------------------------------------------

    def mostrar_estado(self, texto):

        """
        Método reservado para una futura barra de estado.
        """

        print(texto)

    # -------------------------------------------------

    def salir(self):

        self.destroy()

    # -------------------------------------------------