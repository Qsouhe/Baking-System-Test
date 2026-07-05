import customtkinter as ctk

from ui.icon_loader import load_icon
from ui.theme import (
    ACCENT,
    ACCENT_BLUE,
    FONT_BODY,
    FONT_CAPTION,
    FONT_HEADING,
    FONT_SUBHEADING,
    WHITE,
)


class VirtualCardWidget(ctk.CTkFrame):
    def __init__(self, master, app, client, height: int = 200):
        super().__init__(master, fg_color="transparent")
        self.app = app
        self.client = client
        self._number_visible = False
        self._account_number = str(client.account["account_number"])

        self.grid_columnconfigure(0, weight=1)

        self.card = ctk.CTkFrame(self, fg_color=ACCENT_BLUE, corner_radius=22, height=height)
        self.card.grid(row=0, column=0, sticky="ew")
        self.card.grid_propagate(False)
        self.card.grid_columnconfigure(0, weight=1)

        self._build_decorations()
        self._build_content()

        toggle_row = ctk.CTkFrame(self, fg_color="transparent")
        toggle_row.grid(row=1, column=0, sticky="ew", pady=(10, 0))
        toggle_row.grid_columnconfigure(0, weight=1)

        self.toggle_btn = ctk.CTkButton(
            toggle_row,
            text="  Mostrar número",
            height=36,
            corner_radius=10,
            fg_color="transparent",
            hover_color="#EFF6FF",
            text_color=ACCENT_BLUE,
            font=FONT_CAPTION,
            image=load_icon("eye", size=16, color=ACCENT_BLUE),
            compound="left",
            anchor="w",
            command=self._toggle_number,
        )
        self.toggle_btn.grid(row=0, column=0, sticky="w")

    def _build_decorations(self):
        ctk.CTkFrame(
            self.card, fg_color=ACCENT, height=5, corner_radius=0
        ).place(relx=0, rely=0, relwidth=1)

        ctk.CTkFrame(
            self.card,
            width=140,
            height=140,
            corner_radius=70,
            fg_color="#2563EB",
        ).place(relx=0.55, rely=-0.35)

        ctk.CTkFrame(
            self.card,
            width=90,
            height=90,
            corner_radius=45,
            fg_color="#2EC4B6",
        ).place(relx=0.72, rely=0.45)

        ctk.CTkFrame(
            self.card,
            width=50,
            height=50,
            corner_radius=25,
            fg_color="#1D4ED8",
        ).place(relx=-0.05, rely=0.55)

    def _build_content(self):
        top = ctk.CTkFrame(self.card, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew", padx=22, pady=(22, 0))
        top.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            top,
            text=self.app.bank.name,
            font=FONT_SUBHEADING,
            text_color=WHITE,
        ).grid(row=0, column=0, sticky="w")

        badge = ctk.CTkFrame(top, fg_color=ACCENT, corner_radius=8, height=22)
        badge.grid(row=0, column=1, sticky="e")
        ctk.CTkLabel(
            badge,
            text="VIRTUAL",
            font=FONT_CAPTION,
            text_color="#1A1D26",
        ).pack(padx=10, pady=2)

        chip_row = ctk.CTkFrame(self.card, fg_color="transparent")
        chip_row.grid(row=1, column=0, sticky="w", padx=22, pady=(16, 8))

        chip = ctk.CTkFrame(chip_row, width=44, height=34, corner_radius=6, fg_color="#D4AF37")
        chip.pack(side="left")
        chip.pack_propagate(False)
        ctk.CTkFrame(chip, width=28, height=20, corner_radius=4, fg_color="#E8C547").place(
            relx=0.5, rely=0.5, anchor="center"
        )

        ctk.CTkLabel(
            chip_row,
            text="DEBIT",
            font=FONT_CAPTION,
            text_color="#BFDBFE",
        ).pack(side="left", padx=(12, 0))

        self.number_label = ctk.CTkLabel(
            self.card,
            text=self._masked_number(),
            font=FONT_HEADING,
            text_color=WHITE,
        )
        self.number_label.grid(row=2, column=0, padx=22, pady=(0, 8), sticky="w")

        bottom = ctk.CTkFrame(self.card, fg_color="transparent")
        bottom.grid(row=3, column=0, sticky="ew", padx=22, pady=(0, 22))
        bottom.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            bottom,
            text="TITULAR",
            font=FONT_CAPTION,
            text_color="#BFDBFE",
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            bottom,
            text="VÁLIDA HASTA",
            font=FONT_CAPTION,
            text_color="#BFDBFE",
        ).grid(row=0, column=1, sticky="e")

        ctk.CTkLabel(
            bottom,
            text=self.client.account["name"].upper(),
            font=FONT_BODY,
            text_color=WHITE,
        ).grid(row=1, column=0, sticky="w", pady=(4, 0))

        ctk.CTkLabel(
            bottom,
            text="12/28",
            font=FONT_BODY,
            text_color=WHITE,
        ).grid(row=1, column=1, sticky="e", pady=(4, 0))

    def _masked_number(self) -> str:
        last4 = self._account_number[-4:].rjust(4, "0")
        return f"**** **** **** {last4}"

    def _full_number(self) -> str:
        num = self._account_number.zfill(16)
        return " ".join(num[i : i + 4] for i in range(0, 16, 4))

    def _toggle_number(self):
        self._number_visible = not self._number_visible
        if self._number_visible:
            self.number_label.configure(text=self._full_number())
            self.toggle_btn.configure(
                text="  Ocultar número",
                image=load_icon("eye-off", size=16, color=ACCENT_BLUE),
            )
        else:
            self.number_label.configure(text=self._masked_number())
            self.toggle_btn.configure(
                text="  Mostrar número",
                image=load_icon("eye", size=16, color=ACCENT_BLUE),
            )
