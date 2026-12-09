#!/usr/bin/env python3
"""Generate vimb colors from the active Omarchy theme.

Vimb reads its UI colors from CSS settings in ~/.config/vimb/config. This
script rebuilds those values (and the page user stylesheet) from the current
theme's colors.toml, so vimb follows every theme instead of hardcoding one.

It is invoked from the config with:

    shellex /home/gus/.config/vimb/theme.py

That runs on every vimb start and every new tab. After changing themes, open
a new tab (Ctrl+T, Enter) or restart vimb to refresh the chrome.
"""

import os
import string
import tomllib
from pathlib import Path

HOME = Path.home()
CONFIG_DIR = HOME / ".config" / "vimb"
THEME_DIR = Path(
    os.environ.get("VIMB_THEME_DIR")
    or os.environ.get("OMARCHY_THEME_DIR")
    or HOME / ".local/state/omarchy/current/theme"
)

FALLBACK = {
    "accent": "#7daea3",
    "selection": "#504945",
    "muted": "#928374",
    "background": "#282828",
    "dark_background": "#1e1e1e",
    "darker_background": "#161616",
    "lighter_background": "#3c3836",
    "foreground": "#d4be98",
    "red": "#ea6962",
}


def read_colors():
    candidates = [
        THEME_DIR / "colors.toml",
        HOME / ".config/omarchy/current/theme/colors.toml",
    ]
    for path in candidates:
        try:
            with path.open("rb") as fh:
                data = tomllib.load(fh)
            if isinstance(data, dict) and data.get("background"):
                return data
        except (OSError, tomllib.TOMLDecodeError):
            continue
    return {}


def theme_name():
    for path in (
        THEME_DIR.parent / "theme.name",
        HOME / ".local/state/omarchy/current/theme.name",
    ):
        try:
            name = path.read_text(encoding="utf-8").strip()
            if name:
                return name
        except OSError:
            pass
    return "unknown"


def color(value, fallback):
    if isinstance(value, str) and value.startswith("#") and len(value) in (4, 7, 9):
        return value
    return fallback


def rgb(hex_color):
    value = hex_color.lstrip("#")
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def rgba(hex_color, alpha):
    r, g, b = rgb(hex_color)
    return f"rgba({r},{g},{b},{alpha})"


def readable_on(hex_color):
    """Near-black or near-white text that stays readable on hex_color."""
    r, g, b = rgb(hex_color)
    luminance = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
    return "#101010" if luminance > 0.5 else "#f4f4f4"


COLORS = {**FALLBACK, **read_colors()}

bg = color(COLORS.get("darker_background"), FALLBACK["darker_background"])
window = color(COLORS.get("dark_background"), FALLBACK["dark_background"])
surface = color(COLORS.get("background"), FALLBACK["background"])
elevated = color(COLORS.get("lighter_background"), FALLBACK["lighter_background"])
border = color(COLORS.get("selection"), FALLBACK["selection"])
text = color(COLORS.get("foreground"), FALLBACK["foreground"])
dim = color(COLORS.get("muted"), FALLBACK["muted"])
accent = color(COLORS.get("accent"), FALLBACK["accent"])
red = color(COLORS.get("red"), FALLBACK["red"])
on_accent = readable_on(accent)

values = {
    "bg": bg,
    "window": window,
    "surface": surface,
    "elevated": elevated,
    "border": border,
    "text": text,
    "dim": dim,
    "accent": accent,
    "red": red,
    "on_accent": on_accent,
    "text_rgb": ",".join(str(v) for v in rgb(text)),
    "accent_rgb": ",".join(str(v) for v in rgb(accent)),
    "red_rgb": ",".join(str(v) for v in rgb(red)),
}

CHROME = string.Template(
    'color:$text;background-color:$bg;font:10pt "Adwaita Sans";padding:2px 12px;'
    "min-height:22px;border-top:1px solid $border;}"
    "window{background-color:$window;}"
    "window>box{background-color:$window;}"
    "notebook{background-color:$window;border:none;}"
    "notebook>stack{background-color:$window;}"
    "notebook>header{background-color:$bg;border-bottom:1px solid $border;"
    "padding:7px 10px 6px 10px;min-height:24px;}"
    "notebook>header>tabs>tab{background-color:transparent;color:$dim;"
    'border-radius:7px;padding:3px 12px;margin:0 3px 0 0;font:10pt "Adwaita Sans";'
    "min-height:22px;}"
    "notebook>header>tabs>tab:hover{background-color:rgba($text_rgb,0.07);color:$text;}"
    "notebook>header>tabs>tab:checked{background-color:$elevated;color:$text;"
    "box-shadow:inset 0 -2px $accent;}"
    "notebook>header>tabs>tab:checked:hover{background-color:$elevated;}"
    "webview{background-color:$window;}"
    "#statusbar>label{padding:0 5px;background-color:transparent;}"
    '#statusbar>label:first-child{color:$accent;font:bold 9pt "Adwaita Sans";}'
    "#completion>row{padding:6px 10px;margin:2px 4px;border-radius:7px;min-height:20px;}"
    "#completion{margin:0 0 6px 0;background-color:$window;"
    "border:1px solid $border;border-radius:12px;"
    "box-shadow:0 10px 34px rgba(0,0,0,0.45);}"
    "popover>contents{background-color:$window;color:$text;border:1px solid $border;"
    "border-radius:10px;box-shadow:0 16px 44px rgba(0,0,0,0.5);}"
    "popover.menu>contents{padding:5px;}"
    "modelbutton{color:$text;border-radius:7px;padding:5px 10px;}"
    "modelbutton:hover{background-color:$elevated;}"
    "tooltip{background-color:$surface;color:$text;border:1px solid $border;"
    "border-radius:6px;padding:4px 8px;}"
    "headerbar{background-color:$bg;color:$text;box-shadow:none;"
    "border-bottom:1px solid $border;}"
    "window.dialog{background-color:$window;color:$text;}"
    "entry{background-color:$surface;color:$text;border:1px solid $border;"
    "border-radius:8px;}"
    "button{background-color:$elevated;color:$text;border:1px solid $border;"
    "border-radius:8px;}"
    "button:hover{background-color:$surface;}"
    "scrollbar{background-color:transparent;}"
    "scrollbar>slider{background-color:$border;border-radius:8px;"
    "min-width:8px;min-height:8px;}"
    "scrollbar>slider:hover{background-color:$accent;}"
    "#input.hinting{opacity:0;}"
    "#prompt-scroll{background-color:transparent;border:none;"
    "box-shadow:0 8px 30px rgba(0,0,0,0.45);}"
    ".vimb-css-end{"
).substitute(values)

# Zen mode: hide the tab strip so the page gets the whole window.
ZEN = (CONFIG_DIR / ".zen").exists()
ZEN_CSS = (
    "notebook>header{min-height:0;padding:0;margin:0;border:none;opacity:0;}"
    "notebook>header>tabs{min-height:0;padding:0;margin:0;border:none;}"
    "notebook>header>tabs>tab{min-height:0;padding:0;margin:0;border:none;"
    "font-size:0px;box-shadow:none;background-color:transparent;opacity:0;}"
)
if ZEN:
    CHROME = CHROME.replace(".vimb-css-end{", ZEN_CSS + ".vimb-css-end{")

INPUT = string.Template(
    "background-color:$surface;color:$text;border:1px solid $border;"
    "border-radius:16px;padding:8px 14px;margin:0;"
    'font:10.5pt "Adwaita Sans";box-shadow:0 8px 30px rgba(0,0,0,0.45);'
    "caret-color:$accent;"
).substitute(values)

INPUT_ERROR = string.Template(
    "background-color:$window;color:$red;border-color:$red;"
).substitute(values)

STATUS_SSL = string.Template(
    "background-color:$bg;color:$accent;"
).substitute(values)

STATUS_INSECURE = string.Template(
    "background-color:$bg;color:$red;"
).substitute(values)

COMPLETION = string.Template(
    'background-color:$window;color:$text;font:10pt "Adwaita Sans";padding:5px;'
).substitute(values)

COMPLETION_HOVER = string.Template(
    "background-color:$elevated;color:$text;"
).substitute(values)

COMPLETION_SELECTED = string.Template(
    "background-color:$accent;color:$on_accent;"
).substitute(values)

STYLE = string.Template(
    """/* ─────────────────────────────────────────────────────────────
   vimb page polish — generated by theme.py
   Theme: $theme
   Edit the template in theme.py, not this file.
   ───────────────────────────────────────────────────────────── */

::-webkit-scrollbar {
    width: 11px;
    height: 11px;
    background: transparent;
}

::-webkit-scrollbar-track {
    background: transparent;
}

::-webkit-scrollbar-thumb {
    background: $border;
    border: 3px solid transparent;
    border-radius: 10px;
    background-clip: content-box;
}

::-webkit-scrollbar-thumb:hover {
    background: $accent;
    border: 3px solid transparent;
    background-clip: content-box;
}

::-webkit-scrollbar-corner {
    background: transparent;
}

::selection {
    background: rgba($accent_rgb, 0.35) !important;
    color: inherit !important;
}

/* ── Hint labels: theme accent pills ───────────────────────── */
span[vimbhint^='label'] {
    background: $accent !important;
    color: $on_accent !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 1px 5px !important;
    margin: 0 !important;
    opacity: 1 !important;
    font: 700 11px "Adwaita Sans", sans-serif !important;
    text-transform: uppercase;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.45);
}

span[vimbhint='label focus'] {
    background: $text !important;
    color: $bg !important;
    box-shadow: 0 0 0 2px rgba($text_rgb, 0.35), 0 2px 12px rgba(0, 0, 0, 0.55);
}

*[vimbhint^='hint'] {
    background: rgba($accent_rgb, 0.16) !important;
    color: inherit !important;
    outline: 2px solid $accent !important;
    outline-offset: 1px;
    border-radius: 3px;
}

*[vimbhint='hint focus'] {
    background: rgba($accent_rgb, 0.32) !important;
    outline-color: $text !important;
}

/* ── Cosmetic ad hiding (network blocking is handled at DNS/proxy) ── */
iframe[src*='doubleclick.net'],
iframe[src*='googlesyndication.com'],
iframe[src*='googleadservices.com'],
iframe[src*='adservice.google.'],
iframe[src*='amazon-adsystem.com'],
iframe[id^='google_ads_iframe'],
ins.adsbygoogle,
[id^='div-gpt-ad'],
[id^='ad-slot-'],
[class^='ad-slot-'],
[class*=' ad-slot'],
[aria-label='Advertisement' i],
[data-ad-slot],
[data-ad-client],
.ad-banner,
.ad-container,
.ad-wrapper,
.ads-container,
.advertisement,
#ad-banner,
#ad-container,
#ad-wrapper,
#advertisement,
.taboola,
.outbrain,
[id^='taboola-'],
[class^='trc_'] {
    display: none !important;
}
"""
).substitute({**values, "theme": theme_name()})


def main():
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    (CONFIG_DIR / "style.css").write_text(STYLE, encoding="utf-8")

    # Match WebKit's prefers-color-scheme to the theme's light/dark mode.
    mode = COLORS.get("mode")
    if mode not in ("light", "dark"):
        r, g, b = rgb(surface)
        mode = "light" if (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255 > 0.55 else "dark"
    print(f"set dark-mode={'on' if mode == 'dark' else 'off'}")
    print(f"set status-bar={'off' if ZEN else 'on'}")
    print(f"set status-css={CHROME}")
    print(f"set status-ssl-css={STATUS_SSL}")
    print(f"set status-ssl-invalid-css={STATUS_INSECURE}")
    print(f"set input-css={INPUT}")
    print(f"set input-error-css={INPUT_ERROR}")
    print(f"set completion-css={COMPLETION}")
    print(f"set completion-hover-css={COMPLETION_HOVER}")
    print(f"set completion-selected-css={COMPLETION_SELECTED}")


if __name__ == "__main__":
    main()
