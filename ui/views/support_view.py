import customtkinter as ctk

from ui.components.page_header import PageHeader
from ui.theme import (
    FONT_BODY,
    FONT_BODY_BOLD,
    FONT_HEADING,
    PADDING,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    light_card,
)


class SupportView(ctk.CTkFrame):
    FAQ = (
        ("¿Cómo retiro dinero?", "Ve a Retirar en el menú lateral, ingresa el monto y confirma la operación."),
        ("¿Cómo deposito dinero?", "Ve a Depositar, ingresa el monto y confirma. El saldo se actualiza al instante."),
        ("¿Cómo consulto mi saldo?", "Usa la sección Saldo o el Resumen para ver tu balance disponible."),
        ("¿Cómo cierro sesión?", "Haz clic en Cerrar sesión al final del menú lateral."),
    )

    def __init__(self, master, app, client):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        PageHeader(
            self,
            title="Soporte",
            subtitle="Preguntas frecuentes sobre el uso del sistema.",
        ).grid(row=0, column=0, sticky="ew", pady=(0, 24))

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.grid(row=1, column=0, sticky="nsew")
        scroll.grid_columnconfigure(0, weight=1)

        for idx, (question, answer) in enumerate(self.FAQ):
            card = light_card(scroll)
            card.grid(row=idx, column=0, sticky="ew", pady=(0, 8))
            card.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                card,
                text=question,
                font=FONT_HEADING,
                text_color=TEXT_PRIMARY,
            ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 6), sticky="w")

            ctk.CTkLabel(
                card,
                text=answer,
                font=FONT_BODY,
                text_color=TEXT_SECONDARY,
                wraplength=520,
                justify="left",
            ).grid(row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")

        contact = light_card(scroll)
        contact.grid(row=len(self.FAQ), column=0, sticky="ew", pady=(8, 0))
        ctk.CTkLabel(
            contact,
            text="¿Necesitas más ayuda?",
            font=FONT_BODY_BOLD,
            text_color=TEXT_PRIMARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 4), sticky="w")
        ctk.CTkLabel(
            contact,
            text="Contacta a soporte en soporte@internationalbank.com",
            font=FONT_BODY,
            text_color=TEXT_SECONDARY,
        ).grid(row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")
