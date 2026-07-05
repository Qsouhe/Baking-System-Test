import customtkinter as ctk

from ui.icon_loader import load_icon
from ui.theme import (
    ACCENT,
    ACCENT_BLUE,
    ACCENT_BLUE_LIGHT,
    ERROR,
    FONT_BODY,
    FONT_BUTTON,
    FONT_HEADING,
    PADDING,
    TEXT_ON_ACCENT,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    light_card,
    outline_button,
    primary_button,
)

KIND_STYLES = {
    "info": ("help-circle", ACCENT_BLUE, ACCENT_BLUE_LIGHT),
    "success": ("check", ACCENT, "#E8FBF8"),
    "error": ("x-circle", ERROR, "#FEECEC"),
    "question": ("help-circle", ACCENT_BLUE, ACCENT_BLUE_LIGHT),
}

MODAL_BACKDROP = "#1A1D26"


class _ModalShell:
    def __init__(self, parent, width: int = 440):
        self.parent = parent
        self.root = parent.winfo_toplevel()
        self.result = None
        self.width = width
        self._closed = False

        self.window = ctk.CTkToplevel(self.root)
        self.window.withdraw()
        self.window.overrideredirect(True)
        self.window.attributes("-topmost", True)
        self.window.configure(fg_color=MODAL_BACKDROP)

        self.backdrop = ctk.CTkFrame(self.window, fg_color=MODAL_BACKDROP, corner_radius=0)
        self.backdrop.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.card = light_card(self.window, width=width)
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        self.card.grid_columnconfigure(0, weight=1)

        self.root.bind("<Configure>", self._sync_position, add="+")
        self._sync_position()

    def _sync_position(self, _event=None):
        if self._closed or not self.window.winfo_exists():
            return
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        x = self.root.winfo_rootx()
        y = self.root.winfo_rooty()
        if w <= 1 or h <= 1:
            w, h = 1024, 680
        self.window.geometry(f"{w}x{h}+{x}+{y}")

    def _build_header(self, row: int, title: str, kind: str) -> int:
        icon_name, icon_color, icon_bg = KIND_STYLES.get(kind, KIND_STYLES["info"])

        header = ctk.CTkFrame(self.card, fg_color="transparent")
        header.grid(row=row, column=0, sticky="ew", padx=PADDING, pady=(PADDING, 8))
        header.grid_columnconfigure(1, weight=1)

        icon_wrap = ctk.CTkFrame(header, width=44, height=44, corner_radius=22, fg_color=icon_bg)
        icon_wrap.grid(row=0, column=0, padx=(0, 12))
        icon_wrap.grid_propagate(False)
        ctk.CTkLabel(
            icon_wrap,
            text="",
            image=load_icon(icon_name, size=22, color=icon_color),
        ).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            header,
            text=title,
            font=FONT_HEADING,
            text_color=TEXT_PRIMARY,
            anchor="w",
        ).grid(row=0, column=1, sticky="w")

        return row + 1

    def close(self):
        self._closed = True
        if self.window.winfo_exists():
            try:
                self.window.grab_release()
            except Exception:
                pass
            self.window.destroy()

    def show(self):
        self.window.update_idletasks()
        self._sync_position()
        self.window.deiconify()
        self.window.grab_set()
        self.window.focus_force()

    def wait(self):
        self.show()
        self.window.wait_window()
        return self.result


def show_alert(parent, title: str, message: str, kind: str = "info"):
    shell = _ModalShell(parent, width=420)
    row = shell._build_header(0, title, kind)

    ctk.CTkLabel(
        shell.card,
        text=message,
        font=FONT_BODY,
        text_color=TEXT_SECONDARY,
        wraplength=360,
        justify="left",
        anchor="w",
    ).grid(row=row, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")

    row += 1
    primary_button(
        shell.card,
        text="Entendido",
        command=lambda: (setattr(shell, "result", True), shell.close()),
    ).grid(row=row, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")

    shell.wait()


def show_confirm(
    parent,
    title: str,
    message: str,
    *,
    confirm_text: str = "Confirmar",
    cancel_text: str = "Cancelar",
    kind: str = "question",
    danger: bool = False,
) -> bool:
    shell = _ModalShell(parent, width=440)
    row = shell._build_header(0, title, "error" if danger else kind)

    ctk.CTkLabel(
        shell.card,
        text=message,
        font=FONT_BODY,
        text_color=TEXT_SECONDARY,
        wraplength=380,
        justify="left",
        anchor="w",
    ).grid(row=row, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")

    row += 1
    buttons = ctk.CTkFrame(shell.card, fg_color="transparent")
    buttons.grid(row=row, column=0, padx=PADDING, pady=(0, PADDING), sticky="ew")
    buttons.grid_columnconfigure((0, 1), weight=1)

    def _cancel():
        shell.result = False
        shell.close()

    def _confirm():
        shell.result = True
        shell.close()

    outline_button(buttons, text=cancel_text, command=_cancel).grid(
        row=0, column=0, padx=(0, 8), sticky="ew"
    )

    if danger:
        ctk.CTkButton(
            buttons,
            text=confirm_text,
            height=48,
            corner_radius=12,
            font=FONT_BUTTON,
            fg_color=ERROR,
            hover_color="#DC2626",
            text_color=TEXT_ON_ACCENT,
            command=_confirm,
        ).grid(row=0, column=1, padx=(8, 0), sticky="ew")
    else:
        primary_button(buttons, text=confirm_text, command=_confirm).grid(
            row=0, column=1, padx=(8, 0), sticky="ew"
        )

    return bool(shell.wait())
