import customtkinter as ctk


class ChannelButton(ctk.CTkButton):

    def __init__(self, master, channel, command):

        self.channel = channel

        super().__init__(
            master,
            text=channel.name,
            anchor="w",
            height=34,
            command=lambda: command(channel)
        )

    def seleccionar(self):

        self.configure(fg_color=("gray75", "gray25"))

    def deseleccionar(self):

        self.configure(fg_color="transparent")