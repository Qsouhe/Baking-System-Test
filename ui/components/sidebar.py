import customtkinter as ctk

from ui.icon_loader import load_icon
from ui.theme import (
    ACCENT_BLUE,
    ACCENT_BLUE_LIGHT,
    APP_TITLE,
    BTN_HEIGHT_COMPACT,
    FONT_CAPTION,
    FONT_SUBHEADING,
    PADDING,
    SIDEBAR_BG,
    SIDEBAR_WIDTH,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)


class SidebarNav(ctk.CTkFrame):
    NAV_ITEMS = (
        ("layout-dashboard", "Resumen", "show_overview"),
        ("arrow-left-right", "Operaciones", "show_operations"),
        ("wallet", "Mi cuenta", "show_account_card"),
        ("user", "Perfil", "show_profile_movements"),
        ("help-circle", "Soporte", "show_support"),
    )

    def __init__(self, master, app):
        super().__init__(
            master,
            width=SIDEBAR_WIDTH,
            corner_radius=0,
            fg_color=SIDEBAR_BG,
            border_width=0,
        )
        self.app = app
        self.grid_propagate(False)
        self.grid_rowconfigure(len(self.NAV_ITEMS) + 2, weight=1)

        self._nav_buttons: dict[str, ctk.CTkButton] = {}
        self._active_key = "layout-dashboard"
        self._client_name_label = None

        self._build_brand()
        self._build_nav()
        self._build_footer()

    def _build_brand(self):
        brand = ctk.CTkFrame(self, fg_color="transparent")
        brand.grid(row=0, column=0, sticky="ew", padx=PADDING, pady=(PADDING, 20))
        brand.grid_columnconfigure(1, weight=1)

        logo = load_icon("landmark", size=28, color=ACCENT_BLUE)
        ctk.CTkLabel(brand, text="", image=logo).grid(row=0, column=0, rowspan=2, padx=(0, 10))

        ctk.CTkLabel(
            brand,
            text=APP_TITLE,
            font=FONT_SUBHEADING,
            text_color=TEXT_PRIMARY,
            anchor="w",
        ).grid(row=0, column=1, sticky="w")

        self._client_name_label = ctk.CTkLabel(
            brand,
            text="",
            font=FONT_CAPTION,
            text_color=TEXT_SECONDARY,
            anchor="w",
        )
        self._client_name_label.grid(row=1, column=1, sticky="w", pady=(2, 0))

    def _build_nav(self):
        nav_frame = ctk.CTkFrame(self, fg_color="transparent")
        nav_frame.grid(row=1, column=0, sticky="ew", padx=12)
        nav_frame.grid_columnconfigure(0, weight=1)

        for idx, (icon_name, label, method_name) in enumerate(self.NAV_ITEMS):
            btn = self._create_nav_item(nav_frame, icon_name, label, method_name, idx)
            self._nav_buttons[icon_name] = btn

    def _create_nav_item(self, parent, icon_name, label, method_name, row):
        btn = ctk.CTkButton(
            parent,
            text=f"  {label}",
            anchor="w",
            height=BTN_HEIGHT_COMPACT,
            corner_radius=10,
            fg_color="transparent",
            hover_color=ACCENT_BLUE_LIGHT,
            text_color=TEXT_SECONDARY,
            font=FONT_SUBHEADING,
            image=load_icon(icon_name, size=18, color=TEXT_SECONDARY),
            compound="left",
            command=lambda m=method_name: getattr(self.app, m)(),
        )
        btn.grid(row=row, column=0, sticky="ew", pady=3)
        return btn

    def _build_footer(self):
        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.grid(row=len(self.NAV_ITEMS) + 2, column=0, sticky="sew", padx=12, pady=PADDING)
        footer.grid_columnconfigure(0, weight=1)

        ctk.CTkButton(
            footer,
            text="  Cerrar sesión",
            anchor="w",
            height=BTN_HEIGHT_COMPACT,
            corner_radius=10,
            fg_color="transparent",
            hover_color=ACCENT_BLUE_LIGHT,
            text_color=TEXT_SECONDARY,
            font=FONT_SUBHEADING,
            image=load_icon("log-out", size=18, color=TEXT_SECONDARY),
            compound="left",
            command=self.app.logout,
        ).grid(row=0, column=0, sticky="ew")

    def update_client_name(self, name: str):
        if self._client_name_label:
            self._client_name_label.configure(text=name)

    def set_active(self, key: str):
        self._active_key = key
        for icon_name, btn in self._nav_buttons.items():
            is_active = icon_name == key
            if is_active:
                btn.configure(
                    fg_color=ACCENT_BLUE_LIGHT,
                    text_color=ACCENT_BLUE,
                    hover_color=ACCENT_BLUE_LIGHT,
                    image=load_icon(icon_name, size=18, color=ACCENT_BLUE),
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=TEXT_SECONDARY,
                    hover_color=ACCENT_BLUE_LIGHT,
                    image=load_icon(icon_name, size=18, color=TEXT_SECONDARY),
                )
