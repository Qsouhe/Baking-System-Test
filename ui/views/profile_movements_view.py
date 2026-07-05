import customtkinter as ctk

from ui.components.page_header import PageHeader
from ui.theme import (
    ACCENT,
    ACCENT_BLUE,
    ERROR,
    FONT_BODY,
    FONT_BODY_BOLD,
    FONT_CAPTION,
    PADDING,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    light_card,
)


class ProfileMovementsView(ctk.CTkFrame):
    def __init__(self, master, app, client):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        PageHeader(
            self,
            title="Perfil y movimientos",
            subtitle="Tu información personal e historial de la sesión.",
        ).grid(row=0, column=0, sticky="ew", pady=(0, 24))

        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(row=1, column=0, sticky="nsew")
        content.grid_columnconfigure((0, 1), weight=1)
        content.grid_rowconfigure(0, weight=1)

        profile_card = light_card(content)
        profile_card.grid(row=0, column=0, padx=(0, 8), sticky="nsew")
        profile_card.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            profile_card,
            text="Datos de cuenta",
            font=FONT_BODY_BOLD,
            text_color=TEXT_PRIMARY,
        ).grid(row=0, column=0, columnspan=2, padx=PADDING, pady=(PADDING, 12), sticky="w")

        fields = (
            ("Titular", client.account["name"]),
            ("Número de cuenta", str(client.account["account_number"])),
            ("Saldo actual", f"${client.get_balance():,}"),
            ("Banco", app.bank.name),
        )

        for row, (label, value) in enumerate(fields, start=1):
            ctk.CTkLabel(
                profile_card,
                text=label,
                font=FONT_CAPTION,
                text_color=TEXT_SECONDARY,
            ).grid(row=row, column=0, padx=PADDING, pady=10, sticky="w")

            ctk.CTkLabel(
                profile_card,
                text=value,
                font=FONT_BODY_BOLD,
                text_color=TEXT_PRIMARY,
            ).grid(row=row, column=1, padx=PADDING, pady=10, sticky="w")

        movements_card = light_card(content)
        movements_card.grid(row=0, column=1, padx=(8, 0), sticky="nsew")
        movements_card.grid_columnconfigure(0, weight=1)
        movements_card.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            movements_card,
            text="Movimientos recientes",
            font=FONT_BODY_BOLD,
            text_color=TEXT_PRIMARY,
        ).grid(row=0, column=0, padx=PADDING, pady=(PADDING, 8), sticky="w")

        scroll = ctk.CTkScrollableFrame(movements_card, fg_color="transparent", height=280)
        scroll.grid(row=1, column=0, padx=PADDING, pady=(0, PADDING), sticky="nsew")
        scroll.grid_columnconfigure(0, weight=1)

        movements = app.session_movements
        if not movements:
            ctk.CTkLabel(
                scroll,
                text="No hay movimientos en esta sesión.",
                font=FONT_BODY,
                text_color=TEXT_SECONDARY,
            ).grid(row=0, column=0, pady=8, sticky="w")
        else:
            for idx, movement in enumerate(movements):
                item = ctk.CTkFrame(scroll, fg_color="transparent")
                item.grid(row=idx, column=0, sticky="ew", pady=(0, 10))
                item.grid_columnconfigure(0, weight=1)

                color = ACCENT if movement["success"] else ERROR
                type_color = ACCENT_BLUE if movement["type"] == "Depósito" else color

                ctk.CTkLabel(
                    item,
                    text=movement["type"],
                    font=FONT_BODY_BOLD,
                    text_color=type_color,
                ).grid(row=0, column=0, sticky="w")

                ctk.CTkLabel(
                    item,
                    text=f"${movement['amount']:,} · Saldo ${movement['balance']:,}",
                    font=FONT_CAPTION,
                    text_color=TEXT_SECONDARY,
                ).grid(row=1, column=0, sticky="w")

                ctk.CTkLabel(
                    item,
                    text=movement["message"],
                    font=FONT_BODY,
                    text_color=TEXT_PRIMARY,
                    wraplength=260,
                    justify="left",
                ).grid(row=2, column=0, sticky="w")
