import customtkinter as ctk

from core.client import Client
from ui.components.modal import show_alert
from ui.components.page_header import PageHeader
from ui.theme import (
    ERROR,
    FONT_CAPTION,
    FONT_SUBHEADING,
    PADDING,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    light_card,
    outline_button,
    primary_button,
    styled_entry,
)


class CreateAccountView(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        PageHeader(
            self,
            title="Abrir cuenta",
            subtitle="Completa la información para crear tu cuenta bancaria.",
        ).grid(row=0, column=0, sticky="ew", pady=(0, 24))

        card = light_card(self)
        card.grid(row=1, column=0, sticky="n", pady=(0, 20))
        card.grid_columnconfigure(0, weight=1)

        form = ctk.CTkFrame(card, fg_color="transparent")
        form.grid(row=0, column=0, padx=PADDING, pady=PADDING, sticky="ew")
        form.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            form, text="Nombre completo", font=FONT_SUBHEADING, text_color=TEXT_PRIMARY
        ).grid(row=0, column=0, pady=(0, 6), sticky="w")
        self.name_entry = styled_entry(form, placeholder_text="Tu nombre completo", width=400)
        self.name_entry.grid(row=1, column=0, pady=(0, 20), sticky="ew")

        ctk.CTkLabel(
            form, text="Depósito inicial", font=FONT_SUBHEADING, text_color=TEXT_PRIMARY
        ).grid(row=2, column=0, pady=(0, 6), sticky="w")
        self.deposit_entry = styled_entry(form, placeholder_text="Monto en números enteros", width=400)
        self.deposit_entry.grid(row=3, column=0, pady=(0, 8), sticky="ew")

        ctk.CTkLabel(
            form,
            text="El número de cuenta se generará automáticamente.",
            font=FONT_CAPTION,
            text_color=TEXT_SECONDARY,
        ).grid(row=4, column=0, pady=(0, 8), sticky="w")

        self.error_label = ctk.CTkLabel(form, text="", font=FONT_CAPTION, text_color=ERROR)
        self.error_label.grid(row=5, column=0, pady=(0, 8), sticky="w")

        buttons = ctk.CTkFrame(form, fg_color="transparent")
        buttons.grid(row=6, column=0, sticky="ew")
        buttons.grid_columnconfigure((0, 1), weight=1)

        outline_button(buttons, text="Volver", command=app.show_home).grid(
            row=0, column=0, padx=(0, 8), sticky="ew"
        )
        primary_button(buttons, text="Crear cuenta", command=self._create_account).grid(
            row=0, column=1, padx=(8, 0), sticky="ew"
        )

    def _create_account(self):
        name = self.name_entry.get().strip()
        deposit_text = self.deposit_entry.get().strip()

        if not name:
            self.error_label.configure(text="El nombre es obligatorio.")
            return

        try:
            deposit = int(deposit_text)
            if deposit < 0:
                raise ValueError
        except ValueError:
            self.error_label.configure(text="Ingresa un depósito inicial válido (entero positivo).")
            return

        self.error_label.configure(text="")
        client = Client(name, deposit)
        self.app.bank.update_db(client)

        show_alert(
            self,
            "Cuenta creada",
            (
                f"Cuenta creada exitosamente.\n\n"
                f"Nombre: {client.account['name']}\n"
                f"Número de cuenta: {client.account['account_number']}\n\n"
                f"Guarda tu número de cuenta para acceder más tarde."
            ),
            kind="success",
        )
        self.app.show_home()
