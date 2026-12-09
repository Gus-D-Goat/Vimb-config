# Vimb config — Zen-style

My personal [vimb](https://github.com/fanglingsu/vimb) configuration for
Omarchy (Arch Linux, Hyprland). Dark, compact, keyboard-first, and themed from
the active Omarchy palette.

## What it does

- **Theme-following colors** — `theme.py` reads
  `~/.local/state/omarchy/current/theme/colors.toml` and regenerates the chrome
  CSS and `style.css` on every launch/new tab. Light themes flip `dark-mode`
  off automatically.
- **Zen mode** — `zt` hides the tab strip and bottom status bar; press again to
  restore. State survives restarts.
- **Numeric hints** — `f` labels links `1, 2, 3…`; type the number to follow.
- **Modern keys** — `Ctrl-T`, `Ctrl-W`, `Ctrl-L`, `Ctrl-R`, plus `g1`…`g9`
  numbered tabs.
- **Centered command palette** — the `o` / `t` prompt floats in the middle of
  the screen, with a compact completion card below it.
- **Ad/tracker cleanup** — cosmetic ad hiding in `style.css`; `scripts.js`
  blocks clicks and scripted popups to known ad/redirect hosts.
- **Start page** — dark dashboard with clock and a site-vs-search field.

## Files

| File | Purpose |
|---|---|
| `config` | vimb settings, mappings, shortcuts, handlers |
| `theme.py` | generates chrome CSS and `style.css` from the Omarchy theme |
| `zen.py` | toggles `.zen` and regenerates the theme |
| `style.css` | generated page CSS (ad hiding, scrollbars, hint pills) |
| `scripts.js` | injected page script (ad/redirect guards) |
| `start.html` | new-tab / home page |
| `KEYBINDINGS.md` | full key reference |
| `LOCAL-BUILD.md` | notes on the patched local vimb build |

## Install

Vimb 4.0 with GTK4 / WebKitGTK 6.0 and Omarchy are expected.

```bash
git clone https://github.com/Gus-D-Goat/Vimb-config.git ~/.config/vimb
cd ~/.config/vimb
chmod +x theme.py zen.py
./theme.py >/dev/null
```

Then restart vimb. The config uses `/home/gus/...` paths in `config`; adjust
those if your home directory differs.

## Notes

- `style.css` is generated. Edit the template in `theme.py`, not the CSS.
- The centered/floating prompt and `Alt+1…9` tab switching require the patched
  local build documented in `LOCAL-BUILD.md`; everything else works with stock
  vimb.
- `Alt+1…9` is handled by the local binary; `g1…g9` work in stock vimb too.
- Ads are only fully blocked at the network layer (DNS or proxy). The included
  script/style handle cosmetic ads, click redirects and scripted popups.

## Useful keys

| Key | Action |
|---|---|
| `zt` | Toggle tab strip + status bar |
| `Alt-1…9` / `g1…g9` | Go to tab 1…9 |
| `Ctrl-T` / `Ctrl-W` | New / close tab |
| `Ctrl-L` / `Ctrl-R` | Address bar / reload |
| `Ctrl-O` / `Ctrl-I` | Back / forward |
| `f` | Hint links; type the number |
| `o` / `t` | Open in current / new tab |

See [`KEYBINDINGS.md`](KEYBINDINGS.md) for the full reference.
