import customtkinter as ctk

from ui.components.modal import _ModalShell
from ui.theme import (
    ERROR,
    FONT_BODY,
    FONT_CAPTION,
    FONT_SUBHEADING,
    PADDING,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    outline_button,
    primary_button,
    styled_entry,
)


class AmountDialog:
    def __init__(self, parent, title: str, on_confirm):
        self.on_confirm = on_confirm
        self.shell = _ModalShell(parent, width=440)
        row = self.shell._build_header(0, title, "info")

        ctk.CTkLabel(
            self.shell.card,
            text="Ingresa el monto (entero positivo)",
            font=FONT_BODY,
            text_color=TEXT_SECONDARY,
            anchor="w",
        ).grid(row=row, column=0, padx=PADDING, pady=(0, 12), sticky="ew")

        row += 1
        ctk.CTkLabel(
            self.shell.card,
            text="Monto",
            font=FONT_SUBHEADING,
            text_color=TEXT_PRIMARY,
            anchor="w",
        ).grid(row=row, column=0, padx=PADDING, pady=(0, 6), sticky="ew")

        row += 1
        self.amount_entry = styled_entry(self.shell.card, placeholder_text="Ej: 500")
        self.amount_entry.grid(row=row, column=0, padx=PADDING, sticky="ew")

        row += 1
        self.error_label = ctk.CTkLabel(
            self.shell.card, text="", font=FONT_CAPTION, text_color=ERROR
        )
        self.error_label.grid(row=row, column=0, padx=PADDING, pady=8, sticky="w")

        row += 1
        buttons = ctk.CTkFrame(self.shell.card, fg_color="transparent")
        buttons.grid(row=row, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")
        buttons.grid_columnconfigure((0, 1), weight=1)

        outline_button(buttons, text="Cancelar", command=self.shell.close).grid(
            row=0, column=0, padx=(0, 8), sticky="ew"
        )
        primary_button(buttons, text="Confirmar", command=self._confirm).grid(
            row=0, column=1, padx=(8, 0), sticky="ew"
        )

        self.shell.show()
        self.shell.window.after(100, self.amount_entry.focus)
        self.shell.wait()

    def _confirm(self):
        text = self.amount_entry.get().strip()
        try:
            amount = int(text)
            if amount <= 0:
                raise ValueError
        except ValueError:
            self.error_label.configure(text="Ingresa un monto válido (entero positivo).")
            return

        self.on_confirm(amount)
        self.shell.close()
