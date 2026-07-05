import customtkinter as ctk

from ui.components.page_header import PageHeader
from ui.components.virtual_card import VirtualCardWidget
from ui.icon_loader import load_icon
from ui.theme import (
    ACCENT,
    ACCENT_BLUE,
    FONT_BALANCE,
    FONT_BODY,
    FONT_BODY_BOLD,
    FONT_CAPTION,
    FONT_CAPTION_BOLD,
    FONT_HEADING,
    PADDING,
    TEXT_ON_ACCENT,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    light_card,
    primary_button,
)


class OverviewView(ctk.CTkFrame):
    def __init__(self, master, app, client):
        super().__init__(master, fg_color="transparent")
        self.app = app
        self.client = client

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        PageHeader(
            self,
            title="Resumen",
            subtitle=f"Hola {client.account['name']}, aquí tienes un panorama de tu cuenta.",
        ).grid(row=0, column=0, sticky="ew", pady=(0, 20))

        stats = ctk.CTkFrame(self, fg_color="transparent")
        stats.grid(row=1, column=0, sticky="ew", pady=(0, 16))
        stats.grid_columnconfigure((0, 1, 2), weight=1)

        self._stat_card(stats, 0, "Saldo disponible", f"${client.get_balance():,}", ACCENT_BLUE)
        self._stat_card(stats, 1, "Movimientos", str(len(app.session_movements)), ACCENT)
        self._stat_card(stats, 2, "Tipo de cuenta", "Ahorros", TEXT_PRIMARY)

        main = ctk.CTkFrame(self, fg_color="transparent")
        main.grid(row=2, column=0, sticky="nsew")
        main.grid_columnconfigure((0, 1), weight=1)
        main.grid_rowconfigure(0, weight=1)

        balance_card = light_card(main)
        balance_card.grid(row=0, column=0, padx=(0, 8), sticky="nsew")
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
        ).grid(row=2, column=0, padx=PADDING, pady=(0, 8), sticky="w")

        ctk.CTkLabel(
            balance_card,
            text=f"Banco: {app.bank.name}",
            font=FONT_CAPTION,
            text_color=TEXT_SECONDARY,
        ).grid(row=3, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")

        primary_button(
            balance_card,
            text="  Actualizar saldo",
            image=load_icon("refresh-cw", size=18, color=TEXT_ON_ACCENT),
            compound="left",
            command=self._refresh_balance,
        ).grid(row=4, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")

        card_panel = light_card(main)
        card_panel.grid(row=0, column=1, padx=(8, 0), sticky="nsew")
        card_panel.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            card_panel,
            text="Tu tarjeta virtual",
            font=FONT_HEADING,
            text_color=TEXT_PRIMARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 12), sticky="w")

        VirtualCardWidget(card_panel, app, client, height=200).grid(
            row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew"
        )

        activity_card = light_card(self)
        activity_card.grid(row=3, column=0, sticky="ew", pady=(16, 0))
        activity_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            activity_card,
            text="Actividad reciente",
            font=FONT_HEADING,
            text_color=TEXT_PRIMARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 8), sticky="w")

        recent = app.session_movements[:3]
        if not recent:
            ctk.CTkLabel(
                activity_card,
                text="Aún no hay operaciones en esta sesión. Usa Operaciones para retirar o depositar.",
                font=FONT_BODY,
                text_color=TEXT_SECONDARY,
                wraplength=700,
                justify="left",
            ).grid(row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="w")
        else:
            for idx, mov in enumerate(recent):
                ctk.CTkLabel(
                    activity_card,
                    text=f"• {mov['type']}: ${mov['amount']:,} — {mov['message']}",
                    font=FONT_BODY,
                    text_color=TEXT_SECONDARY,
                    wraplength=700,
                    justify="left",
                ).grid(row=idx + 1, column=0, padx=PADDING, pady=4, sticky="w")

    def _stat_card(self, parent, col, label, value, value_color):
        card = light_card(parent)
        card.grid(row=0, column=col, padx=(0 if col == 0 else 8, 0), sticky="nsew")
        ctk.CTkLabel(card, text=label, font=FONT_CAPTION, text_color=TEXT_SECONDARY).pack(
            anchor="w", padx=PADDING, pady=(PADDING, 4)
        )
        ctk.CTkLabel(
            card, text=value, font=FONT_BODY_BOLD, text_color=value_color
        ).pack(anchor="w", padx=PADDING, pady=(0, PADDING))

    def _refresh_balance(self):
        self.balance_label.configure(text=f"${self.client.get_balance():,}")
