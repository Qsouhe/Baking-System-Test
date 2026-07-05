import customtkinter as ctk

from ui.components.amount_dialog import AmountDialog
from ui.components.modal import show_alert
from ui.components.page_header import PageHeader
from ui.icon_loader import load_icon
from ui.theme import (
    FONT_BODY,
    FONT_HEADING,
    PADDING,
    TEXT_ON_ACCENT,
    TEXT_SECONDARY,
    light_card,
    primary_button,
    secondary_button,
)


class OperationsView(ctk.CTkFrame):
    def __init__(self, master, app, client):
        super().__init__(master, fg_color="transparent")
        self.app = app
        self.client = client

        self.grid_columnconfigure((0, 1), weight=1)

        PageHeader(
            self,
            title="Operaciones",
            subtitle="Retira o deposita fondos en tu cuenta.",
        ).grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 24))

        withdraw_card = light_card(self)
        withdraw_card.grid(row=1, column=0, padx=(0, 8), sticky="nsew")
        withdraw_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            withdraw_card,
            text="Retirar fondos",
            font=FONT_HEADING,
            text_color=TEXT_SECONDARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 8), sticky="w")

        ctk.CTkLabel(
            withdraw_card,
            text=f"Saldo disponible: ${client.get_balance():,}",
            font=FONT_BODY,
            text_color=TEXT_SECONDARY,
        ).grid(row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")

        primary_button(
            withdraw_card,
            text="  Iniciar retiro",
            image=load_icon("arrow-down-left", size=18, color=TEXT_ON_ACCENT),
            compound="left",
            command=self._open_withdraw,
        ).grid(row=2, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")

        deposit_card = light_card(self)
        deposit_card.grid(row=1, column=1, padx=(8, 0), sticky="nsew")
        deposit_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            deposit_card,
            text="Depositar fondos",
            font=FONT_HEADING,
            text_color=TEXT_SECONDARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 8), sticky="w")

        ctk.CTkLabel(
            deposit_card,
            text="Agrega dinero a tu cuenta al instante.",
            font=FONT_BODY,
            text_color=TEXT_SECONDARY,
        ).grid(row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")

        secondary_button(
            deposit_card,
            text="  Iniciar depósito",
            image=load_icon("arrow-up-right", size=18, color=TEXT_ON_ACCENT),
            compound="left",
            command=self._open_deposit,
        ).grid(row=2, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")

        self.status_label = ctk.CTkLabel(
            self, text="", font=FONT_BODY, text_color=TEXT_SECONDARY
        )
        self.status_label.grid(row=2, column=0, columnspan=2, pady=(16, 0), sticky="w")

    def _open_withdraw(self):
        AmountDialog(self, "Retirar fondos", self._process_withdraw)

    def _open_deposit(self):
        AmountDialog(self, "Depositar fondos", self._process_deposit)

    def _process_withdraw(self, amount):
        success, message = self.client.withdraw(amount)
        self.app.add_movement("Retiro", amount, message, success)
        self.status_label.configure(text=message)
        show_alert(
            self,
            "Retiro" if success else "Error",
            message,
            kind="success" if success else "error",
        )

    def _process_deposit(self, amount):
        success, message = self.client.deposit(amount)
        self.app.add_movement("Depósito", amount, message, success)
        self.status_label.configure(text=message)
        show_alert(self, "Depósito", message, kind="success")
