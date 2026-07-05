import customtkinter as ctk

from ui.components.page_header import PageHeader
from ui.theme import (
    ERROR,
    FONT_CAPTION,
    FONT_SUBHEADING,
    PADDING,
    TEXT_PRIMARY,
    light_card,
    outline_button,
    primary_button,
    styled_entry,
)


class LoginView(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        PageHeader(
            self,
            title="Acceder",
            subtitle="Ingresa tus credenciales para continuar.",
        ).grid(row=0, column=0, sticky="ew", pady=(0, 24))

        card = light_card(self)
        card.grid(row=1, column=0, sticky="n", pady=(0, 20))
        card.grid_columnconfigure(0, weight=1)

        form = ctk.CTkFrame(card, fg_color="transparent")
        form.grid(row=0, column=0, padx=PADDING, pady=PADDING, sticky="ew")
        form.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            form, text="Nombre", font=FONT_SUBHEADING, text_color=TEXT_PRIMARY
        ).grid(row=0, column=0, pady=(0, 6), sticky="w")
        self.name_entry = styled_entry(form, placeholder_text="Tu nombre", width=400)
        self.name_entry.grid(row=1, column=0, pady=(0, 20), sticky="ew")

        ctk.CTkLabel(
            form, text="Número de cuenta", font=FONT_SUBHEADING, text_color=TEXT_PRIMARY
        ).grid(row=2, column=0, pady=(0, 6), sticky="w")
        self.account_entry = styled_entry(form, placeholder_text="Ej: 12345", width=400)
        self.account_entry.grid(row=3, column=0, pady=(0, 8), sticky="ew")

        self.error_label = ctk.CTkLabel(form, text="", font=FONT_CAPTION, text_color=ERROR)
        self.error_label.grid(row=4, column=0, pady=(0, 8), sticky="w")

        buttons = ctk.CTkFrame(form, fg_color="transparent")
        buttons.grid(row=5, column=0, sticky="ew")
        buttons.grid_columnconfigure((0, 1), weight=1)

        outline_button(buttons, text="Volver", command=app.show_home).grid(
            row=0, column=0, padx=(0, 8), sticky="ew"
        )
        primary_button(buttons, text="Ingresar", command=self._login).grid(
            row=0, column=1, padx=(8, 0), sticky="ew"
        )

    def _login(self):
        name = self.name_entry.get().strip()
        account_text = self.account_entry.get().strip()

        if not name or not account_text:
            self.error_label.configure(text="Completa todos los campos.")
            return

        try:
            account_number = int(account_text)
        except ValueError:
            self.error_label.configure(text="El número de cuenta debe ser un entero válido.")
            return

        client = self.app.bank.authentication(name, account_number)
        if client:
            self.error_label.configure(text="")
            self.app.enter_session(client)
        else:
            self.error_label.configure(text="Autenticación fallida. Cuenta no encontrada.")
