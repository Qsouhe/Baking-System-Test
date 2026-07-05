import customtkinter as ctk

from ui.theme import FONT_BODY, FONT_DISPLAY, TEXT_PRIMARY, TEXT_SECONDARY


class PageHeader(ctk.CTkFrame):
    def __init__(self, master, title: str, subtitle: str = ""):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self,
            text=title,
            font=FONT_DISPLAY,
            text_color=TEXT_PRIMARY,
            anchor="w",
        ).grid(row=0, column=0, sticky="w")

        if subtitle:
            ctk.CTkLabel(
                self,
                text=subtitle,
                font=FONT_BODY,
                text_color=TEXT_SECONDARY,
                anchor="w",
            ).grid(row=1, column=0, sticky="w", pady=(6, 0))
