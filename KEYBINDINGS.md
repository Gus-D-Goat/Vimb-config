# vimb — full keyboard reference

Vimb is modal: **Normal** (browse), **Input** (typing in a field), **Command**
(`:` line), **Hints** (`f`, `;…`) and **Pass-through** (`Ctrl-Z`). `Esc` always
returns to Normal mode.

Paths in this setup:

- Config: `~/.config/vimb/config`
- Theme generator: `~/.config/vimb/theme.py`
- Page CSS: `~/.config/vimb/style.css`
- User script: `~/.config/vimb/scripts.js`

---

## Custom bindings added by this configuration

| Key | Action |
|---|---|
| `zt` | Toggle zen mode: hide/show the tab strip and bottom status bar |
| `Ctrl-T` | New tab (opens `:tabopen ` prompt) |
| `Ctrl-W` | Close current tab (`:tabclose`) |
| `Ctrl-L` | Address bar (`:open ` prompt) |
| `Ctrl-R` | Reload page |
| `zt` | Toggle zen mode: hide/show the tab strip and bottom status bar |
| `Alt-1` … `Alt-9` | Jump to tab 1 … 9 (patched local vimb) |
| `Alt-0` | Jump to the last tab |
| `g1` … `g9` | Numbered tabs without Alt (fallback mappings) |

Search shortcuts (`:open <shortcut> <query>` or type the shortcut in the `o`
prompt):

| Shortcut | Destination |
|---|---|
| `dd` | DuckDuckGo (default) |
| `gs` | Google |
| `yt` | YouTube |
| `gh` | GitHub |
| `npm` | npm |
| `aw` | Arch Wiki |

---

## General (Normal mode)

| Key | Action |
|---|---|
| `:` | Enter Command mode |
| `gi` | Focus the first editable element on the page |
| `i` | Focus the last focused editable element |
| `Ctrl-Z` | Enter Pass-through mode (send all keys to the page) |
| `gf` | Open the current page source in `$EDITOR` (`editor-command`) |
| `gF` | Open the Web Inspector |
| `Ctrl-V` | Send the next key press directly to GTK |
| `Ctrl-Q` | Quit vimb (refused while downloads are running) |
| `Esc` | Return to Normal mode |

## Tabs

| Key | Action |
|---|---|
| `gt` | Next tab |
| `gT` | Previous tab |
| `g0` | First tab |
| `g$` | Last tab |
| `Alt-1` … `Alt-9` | Jump to tab 1 … 9 |
| `Alt-0` | Jump to the last tab |
| `g1` … `g9` | Numbered tabs (fallback mappings) |
| `Ctrl-T` | New tab (custom) |
| `Ctrl-W` | Close tab (custom) |

Ex equivalents: `:tabopen [URI]` / `:tabo`, `:tabclose`, `:tabnext` / `:tabn`,
`:tabprev` / `:tabp`, `:tabfirst`, `:tablast`. Closing the last tab closes the
window.

## Navigation

| Key | Action |
|---|---|
| `o` | Open URL in current tab (address bar) |
| `O` | Open URL in current tab, prefilled with current URI |
| `t` | Open URL in a new tab |
| `T` | Open URL in a new tab, prefilled with current URI |
| `gh` | Open the home page |
| `gH` | Open the home page in a new tab |
| `u` | Reopen the last closed page |
| `U` | Reopen the last closed page in a new tab |
| `Ctrl-P` | Open the oldest “read later” queue entry |
| `p` / `P` | Open the clipboard/register URI in current tab / new tab |
| `"ap` / `"aP` | Same, from register `a` |
| `;p` / `;P` | Push link to end / beginning of read-later queue |
| `[N]Ctrl-O` | Go back N steps in history |
| `[N]Ctrl-I` | Go forward N steps in history |
| `[N]gu` | Go to the Nth parent directory of the current URI |
| `gU` | Go to the domain root |
| `r` | Reload |
| `R` | Reload without cache |
| `Ctrl-C` | Stop loading |
| `Ctrl-LeftClick`, `MiddleClick` | Open link in a new tab |
| `Shift-LeftClick` | Push link to the read-later queue |

Registers for `p`/`P`: `"` (last yanked), `0`-`9`, `a`-`z`, `%` (current URI),
`;` (last hinted URI), `:` (last command).

## Motion / scrolling

| Key | Action |
|---|---|
| `[N]Ctrl-F` | Scroll N pages down |
| `[N]Ctrl-B` | Scroll N pages up |
| `[N]Ctrl-D` | Scroll half a page down |
| `[N]Ctrl-U` | Scroll half a page up |
| `[N]gg` | Go to top, or N% of the page |
| `[N]G` | Go to bottom, or N% of the page |
| `[N]j` / `[N]k` | Scroll N steps down / up (`scroll-step`) |
| `[N]h` / `[N]l` | Scroll N steps left / right |
| `0`, `^` | Scroll to the far left |
| `$` | Scroll to the far right |

Marks:

| Key | Action |
|---|---|
| `m{a-z}` | Set a page-local mark |
| `m{A-Z}` | Set a global mark (survives page changes) |
| `'{a-z}` | Jump to a page mark |
| `'{A-Z}` | Jump to a global mark |
| `''` | Jump to the position before the last jump |

## Hinting (the `f` key)

Start hint mode with `f` (open) or `F` (open in new tab). Hints are numbered
in this setup: `1`, `2`, … `9`, `10`, `11`, …

Type the number shown on a link. Vimb waits **600 ms** for another digit,
then follows the link. A label that is already unique fires immediately.
`Enter` fires the focused hint, `Tab` / `Shift-Tab` cycle hints, and
`Esc` / `Ctrl-C` cancel.

| Key | Action |
|---|---|
| `f` | Hint links → open in current tab (`;o`) |
| `F` | Hint links → open in new tab (`;t`) |
| `;o` | Open hint in current tab |
| `;t` | Open hint in a new tab |
| `;s` | Save hint destination |
| `;O` / `;T` | Prefill `:open` / `:tabopen` with the hinted URI |
| `;e` | Edit hinted form field content in `$EDITOR` |
| `;i` / `;I` | Open hinted image in current tab / new tab |
| `;k` | Remove the hinted element from the page |
| `;p` / `;P` | Push hinted URI to end / start of read-later queue |
| `;x` | Run `x-hint-command` with the hinted URI |
| `;y` / `;Y` | Yank hinted URI / hinted text |
| `g;…` | Extended hint mode: stay in hints after each selection |
| `Enter` | Fire the focused hint |
| `Tab` / `Shift-Tab` | Next / previous hint |
| `Esc`, `Ctrl-C`, `Ctrl-[` | Leave hint mode |
| `Ctrl-F/B/D/U` | Scroll while hinting |
| `Ctrl-J/K` | Scroll one step while hinting |

Hint labels are rendered by `style.css` using the current theme's accent
color.

## Searching

| Key | Action |
|---|---|
| `/query` | Search forward |
| `?query` | Search backward |
| `*` | Search forward for selection/clipboard text |
| `#` | Search backward for selection/clipboard text |
| `[N]n` | Next match |
| `[N]N` | Previous match |
| `Enter` (on a search result) | Click the element containing the match |

## Zoom

| Key | Action |
|---|---|
| `[N]zi` | Zoom text in |
| `[N]zo` | Zoom text out |
| `[N]zI` | Zoom full content in |
| `[N]zO` | Zoom full content out |
| `zz` | Reset zoom |

## Yanking

| Key | Action |
|---|---|
| `y` | Yank current URI/page into the clipboard and register |
| `"ay` | Yank into register `a` |
| `;y` | Yank a hinted link's URI |
| `Y` | Yank the current selection |
| `;Y` | Yank hinted element text |

---

## Command-line / ex commands

Type `:` in Normal mode. Common commands:

| Command | Action |
|---|---|
| `:open [URI]`, `:o` | Open URI (home page if empty) |
| `:tabopen [URI]`, `:tabo` | Open in a new tab |
| `:tabclose`, `:tabc` | Close tab |
| `:tabnext` / `:tabprev` / `:tabfirst` / `:tablast` | Tab navigation |
| `:bma [tags]` | Bookmark current page |
| `:bmr [URI]` | Remove bookmark(s) |
| `:set var=value` | Change a setting |
| `:set var?` | Show a setting |
| `:set var!` | Toggle a boolean setting |
| `:shortcut-add name=URL` | Add a search shortcut |
| `:shortcut-default name` | Make shortcut the default search |
| `:handler-add mailto=cmd %s` | Add an external URI handler |
| `:save [path]` | Download current page |
| `:source [file]`, `:so` | Read ex commands from a file |
| `:qpush [URI]`, `:qpop`, `:qclear` | Read-later queue |
| `:cleardata [types] [timespan]` | Clear cookies/cache/storage |
| `:shellcmd cmd` / `:sh!` | Run a command (sync / async) |
| `:shellex cmd` | Run a command and execute its output as ex commands |
| `:register` | Show registers |
| `:eval js` | Run JavaScript in the page |
| `:normal cmds` | Run Normal-mode keys from the command line |
| `:hardcopy` | Print |
| `:quit` / `:quitall` | Close tab / all tabs |
| `:autocmd …` | Run commands on events (LoadStarting, LoadFinished, …) |

Command-line editing keys:

| Key | Action |
|---|---|
| `Enter` | Run command |
| `Esc`, `Ctrl-[`, `Ctrl-C` | Cancel |
| `Ctrl-H` | Delete character before cursor |
| `Ctrl-W` | Delete previous word |
| `Ctrl-U` | Delete to start of line |
| `Ctrl-B` / `Ctrl-E` | Move to start / end |
| `Ctrl-V` | Insert next key literally |
| `Ctrl-R {register}` | Insert register contents |
| `Tab` / `Shift-Tab` | Completion (commands, settings, history, bookmarks, searches) |
| `Up` / `Down` | Command history |

## Input mode (inside forms)

| Key | Action |
|---|---|
| `Esc`, `Ctrl-[` | Back to Normal mode |
| `Ctrl-O` | Run one Normal-mode command, then return to Input |
| `Ctrl-T` | Open `$EDITOR` with the field content |
| `Ctrl-V` | Pass the next key directly to WebKit |
| `Ctrl-Z` | Pass-through mode |

## Pass-through mode

| Key | Action |
|---|---|
| `Esc`, `Ctrl-[` | Back to Normal mode |
| everything else | Sent to the web page |

---

## Current vimb settings worth knowing

| Setting | Value |
|---|---|
| `hint-keys` | `0123456789` |
| `hint-timeout` | `600` ms |
| `hint-keys-same-length` | `off` |
| `dark-mode` | Tracks the active Omarchy theme |
| `stylesheet` / `user-scripts` | on |
| `cookie-accept` | `origin` |
| `strict-ssl` | on |
| `geolocation` | `never` |
| `intelligent-tracking-prevention` | on |

Use `:set <name>?` to inspect any value, e.g. `:set hint-timeout?`.

## Address bar: site vs. search

- `o dog` → DuckDuckGo search for “dog”
- `o dog.com` → `https://dog.com` (the site itself)
- `o https://dog.com/path` → the exact URL
- The start page search box follows the same rule.
- This is also why a bare word is searched, while anything with a valid
  domain-shaped host and TLD is treated as a site.

## Zen mode

`zt` hides both the tab strip and the bottom status bar, so the page fills the
window. Press `zt` again to bring them back. The state is stored in
`~/.config/vimb/.zen`, so it survives restarts. The prompt (`o`) still works in
zen mode and floats at the top of the page.

## Floating prompt

With the local build (see `LOCAL-BUILD.md`), the `o` / `t` prompt is a compact
rounded pill at the center of the screen, with its completion list directly beneath it.
It is hidden while hint labels are visible.

## Dynamic theme note

`~/.config/vimb/theme.py` reads
`~/.local/state/omarchy/current/theme/colors.toml` and regenerates both the
chrome CSS and `style.css`. It runs at every vimb start and every new tab.
After changing Omarchy themes, open a new tab (`Ctrl-T`, then `Enter`) or
restart vimb. A light theme also flips `dark-mode` off for websites.
