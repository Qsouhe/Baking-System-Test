import customtkinter as ctk

from ui.components.modal import show_alert
from ui.components.page_header import PageHeader
from ui.components.virtual_card import VirtualCardWidget
from ui.icon_loader import load_icon
from ui.theme import (
    FONT_BALANCE,
    FONT_CAPTION,
    FONT_CAPTION_BOLD,
    FONT_HEADING,
    PADDING,
    TEXT_ON_ACCENT,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    light_card,
    outline_button,
    primary_button,
)


class AccountCardView(ctk.CTkFrame):
    def __init__(self, master, app, client):
        super().__init__(master, fg_color="transparent")
        self.app = app
        self.client = client

        self.grid_columnconfigure((0, 1), weight=1)

        PageHeader(
            self,
            title="Mi cuenta",
            subtitle="Consulta tu saldo y tarjeta virtual.",
        ).grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 24))

        balance_card = light_card(self)
        balance_card.grid(row=1, column=0, padx=(0, 8), sticky="nsew")
        balance_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            balance_card,
            text="SALDO DISPONIBLE",
            font=FONT_CAPTION_BOLD,
            text_color=TEXT_SECONDARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 8), sticky="w")

        self.balance_label = ctk.CTkLabel(
            balance_card,
            text=f"${client.get_balance():,}",
            font=FONT_BALANCE,
            text_color=TEXT_PRIMARY,
        )
        self.balance_label.grid(row=1, column=0, padx=PADDING, pady=(0, 8), sticky="w")

        ctk.CTkLabel(
            balance_card,
            text=f"Cuenta #{client.account['account_number']}",
            font=FONT_CAPTION,
            text_color=TEXT_SECONDARY,
        ).grid(row=2, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")

        outline_button(
            balance_card,
            text="  Ver detalle",
            image=load_icon("wallet", size=18, color=TEXT_PRIMARY),
            compound="left",
            command=self._show_balance,
        ).grid(row=3, column=0, padx=PADDING, pady=(0, 8), sticky="ew")

        primary_button(
            balance_card,
            text="  Actualizar saldo",
            image=load_icon("refresh-cw", size=18, color=TEXT_ON_ACCENT),
            compound="left",
            command=self._refresh_balance,
        ).grid(row=4, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")

        card_outer = light_card(self)
        card_outer.grid(row=1, column=1, padx=(8, 0), sticky="nsew")
        card_outer.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            card_outer,
            text="Tarjeta virtual",
            font=FONT_HEADING,
            text_color=TEXT_PRIMARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 12), sticky="w")

        VirtualCardWidget(card_outer, app, client, height=220).grid(
            row=1, column=0, padx=PADDING, pady=(0, 8), sticky="ew"
        )

        ctk.CTkLabel(
            card_outer,
            text="Tarjeta virtual de demostración. No es una tarjeta física real.",
            font=FONT_CAPTION,
            text_color=TEXT_SECONDARY,
        ).grid(row=2, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")

    def _refresh_balance(self):
        self.balance_label.configure(text=f"${self.client.get_balance():,}")

    def _show_balance(self):
        balance = self.client.get_balance()
        self.balance_label.configure(text=f"${balance:,}")
        show_alert(
            self,
            "Saldo",
            f"Tu saldo actual es: ${balance:,}",
            kind="info",
        )
