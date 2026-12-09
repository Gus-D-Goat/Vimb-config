# Local vimb build (UI patches)

Vimb 4.0 does not support Alt-modified keys, and its command prompt is hard-coded
at the bottom of the window. To provide the requested UI, a patched vimb is
installed **for your user only**:

```
~/.local/bin/vimb                    # patched binary (shadows /usr/bin/vimb)
~/.local/lib/vimb/webext_main.so     # matching web-process extension
```

The system package at `/usr/bin/vimb` is untouched.

## Patches included

1. **Alt+1…9 / Alt+0 tab switching**
   - `Alt+1` … `Alt+9` jump directly to that tab.
   - `Alt+0` jumps to the last tab.
   - Works in normal mode and while the command prompt is open.

2. **Floating prompt**
   - The `o` / `t` command prompt is now a compact 660 px rounded pill at the
     center of the window, instead of a full-width row at the bottom.
   - The completion list appears directly below it.
   - The prompt is hidden while hint labels are displayed.

3. **Hint prompt hiding**
   - While `f` hint mode is active, the prompt fades out so it never covers the
     hint labels.

4. **Fullscreen-safe new tabs**
   - Registering a new tab's default settings no longer calls
     `gtk_window_unfullscreen()` / `gtk_window_set_decorated()` on the shared
     window, so opening a tab keeps vimb fullscreen.

5. **Clean prompt hide**
   - The prompt's height-capped scroller follows the text view's visibility, so
     after `Enter` the pill, border and shadow disappear completely instead of
     leaving a ghost behind.

## Reverting to the stock browser

```bash
rm ~/.local/bin/vimb
rm -rf ~/.local/lib/vimb
hash -r
```

The next `vimb` launch uses `/usr/bin/vimb` again. The config, theme generator,
keybindings and styles keep working; only Alt+number switching and the floating
prompt go away (the `g1`…`g9` tab mappings remain as a fallback).

## Rebuilding after an upstream update

If you remove the local binary to take an Omarchy/vimb update, the UI patches are
gone. Rebuilding requires the vimb source and `base-devel`. The local build was
made from the upstream master branch with:

- `#include <gdk/gdk.h>` instead of `<gdk/gdkkeysyms.h>` (GTK 4.24)
- the Alt-tab handler in `on_map_key_pressed()`
- a `GtkOverlay`-based prompt in `create_main_window()`
- completion parented to the overlay box
- a `hinting` CSS class added/removed in `hints.c`
