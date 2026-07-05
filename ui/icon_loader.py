from pathlib import Path

import customtkinter as ctk
import fitz
from PIL import Image

ICONS_DIR = Path(__file__).resolve().parent.parent / "assets" / "icons"
_cache: dict[tuple[str, int, str], ctk.CTkImage] = {}


def _tint_svg(svg_text: str, color: str) -> bytes:
    tinted = (
        svg_text.replace("currentColor", color)
        .replace('stroke="currentColor"', f'stroke="{color}"')
    )
    return tinted.encode("utf-8")


def load_icon(name: str, size: int = 20, color: str = "#1A1D26") -> ctk.CTkImage:
    key = (name, size, color)
    if key in _cache:
        return _cache[key]

    svg_path = ICONS_DIR / f"{name}.svg"
    if not svg_path.exists():
        raise FileNotFoundError(f"Icon not found: {svg_path}")

    svg_bytes = _tint_svg(svg_path.read_text(encoding="utf-8"), color)
    doc = fitz.open(stream=svg_bytes, filetype="svg")
    scale = size / 24
    pix = doc[0].get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=True)
    doc.close()

    pil_image = Image.frombytes("RGBA", (pix.width, pix.height), pix.samples)
    ctk_image = ctk.CTkImage(
        light_image=pil_image,
        dark_image=pil_image,
        size=(size, size),
    )
    _cache[key] = ctk_image
    return ctk_image
