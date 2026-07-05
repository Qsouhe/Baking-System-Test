import customtkinter as ctk

APP_TITLE = "International Bank"
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 680
SIDEBAR_WIDTH = 220
PADDING = 24
CORNER_RADIUS = 16
CORNER_RADIUS_BTN = 12
CORNER_RADIUS_INPUT = 10

# Finpay-inspired palette
BG = "#F4F5F9"
SIDEBAR_BG = "#ECEEF6"
CARD_LIGHT = "#FFFFFF"
CARD_BORDER = "#E6E9F0"
ACCENT = "#2EC4B6"
ACCENT_HOVER = "#25A99D"
ACCENT_BLUE = "#3B82F6"
ACCENT_BLUE_HOVER = "#2563EB"
ACCENT_BLUE_LIGHT = "#EFF6FF"
WHITE = "#FFFFFF"
TEXT_PRIMARY = "#1A1D26"
TEXT_SECONDARY = "#6B7280"
TEXT_ON_ACCENT = "#FFFFFF"
ERROR = "#EF4444"
ENTRY_BORDER = "#E6E9F0"

BTN_HEIGHT = 48
BTN_HEIGHT_COMPACT = 44
ENTRY_HEIGHT = 44

FONT_DISPLAY = None
FONT_HEADING = None
FONT_SUBHEADING = None
FONT_BODY = None
FONT_BODY_BOLD = None
FONT_CAPTION = None
FONT_CAPTION_BOLD = None
FONT_BALANCE = None
FONT_BUTTON = None


def apply_theme():
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")


def init_fonts():
    global FONT_DISPLAY, FONT_HEADING, FONT_SUBHEADING, FONT_BODY
    global FONT_BODY_BOLD, FONT_CAPTION, FONT_CAPTION_BOLD, FONT_BALANCE, FONT_BUTTON

    FONT_DISPLAY = ctk.CTkFont(family="Segoe UI", size=32, weight="bold")
    FONT_HEADING = ctk.CTkFont(family="Segoe UI", size=22, weight="bold")
    FONT_SUBHEADING = ctk.CTkFont(family="Segoe UI Semibold", size=16)
    FONT_BODY = ctk.CTkFont(family="Segoe UI", size=14)
    FONT_BODY_BOLD = ctk.CTkFont(family="Segoe UI", size=14, weight="bold")
    FONT_CAPTION = ctk.CTkFont(family="Segoe UI", size=12)
    FONT_CAPTION_BOLD = ctk.CTkFont(family="Segoe UI Semibold", size=12)
    FONT_BALANCE = ctk.CTkFont(family="Segoe UI", size=44, weight="bold")
    FONT_BUTTON = ctk.CTkFont(family="Segoe UI", size=14, weight="bold")


def primary_button(master, **kwargs):
    defaults = {
        "fg_color": ACCENT,
        "hover_color": ACCENT_HOVER,
        "text_color": TEXT_ON_ACCENT,
        "corner_radius": CORNER_RADIUS_BTN,
        "border_width": 0,
        "height": BTN_HEIGHT,
        "font": FONT_BUTTON,
    }
    defaults.update(kwargs)
    return ctk.CTkButton(master, **defaults)


def secondary_button(master, **kwargs):
    defaults = {
        "fg_color": ACCENT_BLUE,
        "hover_color": ACCENT_BLUE_HOVER,
        "text_color": TEXT_ON_ACCENT,
        "corner_radius": CORNER_RADIUS_BTN,
        "border_width": 0,
        "height": BTN_HEIGHT,
        "font": FONT_BUTTON,
    }
    defaults.update(kwargs)
    return ctk.CTkButton(master, **defaults)


def outline_button(master, **kwargs):
    defaults = {
        "fg_color": CARD_LIGHT,
        "hover_color": BG,
        "text_color": TEXT_PRIMARY,
        "corner_radius": CORNER_RADIUS_BTN,
        "border_width": 1,
        "border_color": CARD_BORDER,
        "height": BTN_HEIGHT,
        "font": FONT_BUTTON,
    }
    defaults.update(kwargs)
    return ctk.CTkButton(master, **defaults)


def light_card(master, **kwargs):
    defaults = {
        "fg_color": CARD_LIGHT,
        "corner_radius": CORNER_RADIUS,
        "border_width": 1,
        "border_color": CARD_BORDER,
    }
    defaults.update(kwargs)
    return ctk.CTkFrame(master, **defaults)


def styled_entry(master, **kwargs):
    defaults = {
        "fg_color": WHITE,
        "border_color": ENTRY_BORDER,
        "text_color": TEXT_PRIMARY,
        "placeholder_text_color": TEXT_SECONDARY,
        "corner_radius": CORNER_RADIUS_INPUT,
        "height": ENTRY_HEIGHT,
        "border_width": 1,
        "font": FONT_BODY,
    }
    defaults.update(kwargs)
    return ctk.CTkEntry(master, **defaults)
