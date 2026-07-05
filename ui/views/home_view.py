import customtkinter as ctk

from ui.components.page_header import PageHeader
from ui.theme import (
    FONT_BODY_BOLD,
    FONT_CAPTION,
    PADDING,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    light_card,
    outline_button,
    primary_button,
    secondary_button,
)


class HomeView(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        PageHeader(
            self,
            title="Inicio",
            subtitle=f"Bienvenido a {app.bank.name}. ¿Qué deseas hacer hoy?",
        ).grid(row=0, column=0, sticky="ew", pady=(0, 24))

        hero = light_card(self)
        hero.grid(row=1, column=0, sticky="ew", pady=(0, PADDING))
        hero.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            hero,
            text="Accesos rápidos",
            font=FONT_BODY_BOLD,
            text_color=TEXT_PRIMARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 4), sticky="w")

        ctk.CTkLabel(
            hero,
            text="Gestiona tu cuenta de forma simple y segura",
            font=FONT_CAPTION,
            text_color=TEXT_SECONDARY,
        ).grid(row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")

        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.grid(row=2, column=0, sticky="n")
        buttons_frame.grid_columnconfigure(0, weight=1)

        primary_button(
            buttons_frame,
            text="Abrir cuenta nueva",
            width=340,
            command=app.show_create_account,
        ).grid(row=0, column=0, pady=8)

        secondary_button(
            buttons_frame,
            text="Acceder a cuenta",
            width=340,
            command=app.show_login,
        ).grid(row=1, column=0, pady=8)

        outline_button(
            buttons_frame,
            text="Salir de la aplicación",
            width=340,
            command=app.confirm_exit,
        ).grid(row=2, column=0, pady=8)
