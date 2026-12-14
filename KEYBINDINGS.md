# vimb — complete keyboard reference

Every key vimb understands, by mode. Based on vimb 4.0's manual plus the
bindings added by this configuration.

Paths in this setup:

- Config: `~/.config/vimb/config`
- Theme generator: `~/.config/vimb/theme.py`
- Page CSS: `~/.config/vimb/style.css`
- User script: `~/.config/vimb/scripts.js`

## Modes

| Mode | How you get there | What it does |
|---|---|---|
| **Normal** | default; `Esc` from anywhere | browse, scroll, follow links |
| **Input** | `i`, `gi`, or clicking a form field | type into text fields on the page |
| **Command** | `:` or `o`/`t`/`O`/`T`/`/`/`?` | the `:` ex prompt at the center of the screen |
| **Hints** | `f`, `F`, `;…`, `g;…` | numbered labels on links and other elements |
| **Pass-through** | `Ctrl-Z` | every key goes to the web page until `Esc` |

`Esc` (or `Ctrl-[`) always returns to Normal mode.

## Notation

- `[N]` — optional count, e.g. `3j` scrolls three steps. Given before the key.
- `[dq x]` — optional register prefix, e.g. `"ay` yanks into register `a`.
- `<...>` — special key names used in mappings: `<Left>`, `<Up>`, `<Right>`,
  `<Down>`, `<Tab>`, `<Esc>`, `<CR>`, `<Space>`, `<BS>`, `<F1>`–`<F12>`,
  `<C-A>`–`<C-Z>`.

Registers: `"` (last yank), `0`–`9`, `a`–`z` (named), `%` (current URI),
`/` (last search), `;` (last hinted URI), `:` (last command).

---

## Custom bindings added by this configuration

| Key | Action |
|---|---|
| `zt` | Toggle zen mode: hide/show the tab strip and bottom status bar |
| `Ctrl-T` | New tab (opens the `:tabopen ` prompt) |
| `Ctrl-W` | Close current tab (`:tabclose`) |
| `Ctrl-L` | Address bar (`:open ` prompt) |
| `Ctrl-R` | Reload page |
| `Alt-1` … `Alt-9` | Jump to tab 1 … 9 (patched local vimb) |
| `Alt-0` | Jump to the last tab (patched local vimb) |
| `g1` … `g9` | Numbered tabs without Alt (fallback mappings) |

Search shortcuts (`:open <shortcut> <query>`, or type the shortcut in the `o`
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

## Normal mode

### General

| Key | Action |
|---|---|
| `:` | Enter Command mode |
| `gi` | Focus the first editable element and switch to Input mode |
| `i` | Focus the last focused editable element (or the first) and switch to Input mode |
| `Ctrl-Z` | Enter Pass-through mode |
| `gf` | Open the current page source in `$EDITOR` (`editor-command`) |
| `gF` | Open the Web Inspector |
| `Ctrl-V` | Send the next key press directly to GTK |
| `Ctrl-Q` | Quit vimb (refused while downloads are running) |
| `Esc`, `Ctrl-[` | Return to Normal mode |

### Tabs

| Key | Action |
|---|---|
| `gt` | Next tab |
| `gT` | Previous tab |
| `g0` | First tab |
| `g$` | Last tab |
| `Alt-1` … `Alt-9` | Jump to tab 1 … 9 (local build) |
| `Alt-0` | Jump to the last tab (local build) |
| `g1` … `g9` | Numbered tabs (config mappings) |
| `Ctrl-T` | New tab (config mapping for `:tabopen`) |
| `Ctrl-W` | Close tab (config mapping for `:tabclose`) |

Ex equivalents: `:tabopen [URI]` / `:tabo`, `:tabclose` / `:tabc`,
`:tabnext` / `:tabn`, `:tabprev` / `:tabp`, `:tabfirst`, `:tablast`.
Closing the last tab closes the window.

### Navigation

| Key | Action |
|---|---|
| `o` | Command mode with `:open ` — open URL in the current tab |
| `O` | `:open ` prefilled with the current URI |
| `t` | `:tabopen ` — open URL in a new tab |
| `T` | `:tabopen ` prefilled with the current URI |
| `gh` | Open the home page |
| `gH` | Open the home page in a new tab |
| `u` | Reopen the last closed page |
| `U` | Reopen the last closed page in a new tab |
| `Ctrl-P` | Open the oldest "read later" queue entry |
| `[dq x]p` | Open the URI from register `x`, or from the clipboard |
| `[dq x]P` | Same, but in a new tab |
| `[N]Ctrl-O` | Go back N steps in history |
| `[N]Ctrl-I` | Go forward N steps in history |
| `[N]gu` | Go to the Nth descendant directory of the current URI |
| `gU` | Go to the domain of the current page |
| `r` | Reload |
| `R` | Reload without cache |
| `Ctrl-C` | Stop loading |

### Motion / scrolling

| Key | Action |
|---|---|
| `[N]Ctrl-F` | Scroll N pages down |
| `[N]Ctrl-B` | Scroll N pages up |
| `[N]Ctrl-D` | Scroll N half-pages down |
| `[N]Ctrl-U` | Scroll N half-pages up |
| `[N]gg` | Top of page, or N% of the page |
| `[N]G` | Bottom of page, or N% of the page |
| `[N]j` / `[N]k` | Scroll N steps down / up (`scroll-step`) |
| `[N]h` / `[N]l` | Scroll N steps left / right |
| `0`, `^` | Scroll to the far left (both identical, unlike vim) |
| `$` | Scroll to the far right |

### Marks

| Key | Action |
|---|---|
| `m{a-z}` | Set a page-local mark |
| `m{A-Z}` | Set a global mark (survives page changes) |
| `'{a-z}` | Jump to a page mark |
| `'{A-Z}` | Jump to a global mark |
| `''` | Jump to the position before the last jump |

### Hinting

Start hinting with `f` (open in current tab) or `F` (open in new tab), or with
`;` + a mode. Hints can be selected by typing the label characters, by typing
part of the element's text (URI, link text, button label) to filter, or by
cycling with `Tab` / `Ctrl-I` / `Ctrl-Tab` / `Ctrl-O`. `Enter` fires the
focused hint; if only one hint remains it fires automatically.

In this setup labels are numeric: `1`, `2`, … `9`, `10`, `11`, …

#### Hint modes

| Key | Action |
|---|---|
| `f` | Alias for `;o` |
| `F` | Alias for `;t` |
| `;o` | Open hint's location in the current tab |
| `;t` | Open hint's location in a new tab |
| `;s` | Save the hint's destination under `download-path` |
| `;O` | `:open` prompt with the hint's URI |
| `;T` | `:tabopen` prompt with the hint's URI |
| `;e` | Edit the hinted form element in `$EDITOR` |
| `;i` | Open the hinted image in the current tab |
| `;I` | Open the hinted image in a new tab |
| `;k` | Remove the hinted element from the page |
| `;p` | Push the hinted URI to the end of the read-later queue |
| `;P` | Push the hinted URI to the front of the read-later queue |
| `;x` | Run `x-hint-command` with the hinted URI |
| `[dq x];y` | Yank the hint's destination into clipboard and register `x` |
| `[dq x];Y` | Yank the hint's text/form text into clipboard and register `x` |
| `g;{mode}` | Extended hints: stay in hint mode after each selection |

Extended hint mode (`g;…`) works with `I o p P s t y Y` and lasts until `Esc`.

#### Keys while hinting

| Key | Action |
|---|---|
| `Enter` | Fire the focused hint |
| `Tab`, `Ctrl-I` | Next hint |
| `Shift-Tab` | Previous hint |
| `Ctrl-Tab`, `Ctrl-O` | Cycle hints |
| `Esc`, `Ctrl-C`, `Ctrl-[` | Leave hint mode |
| `Ctrl-F` / `Ctrl-B` | Scroll one page down / up |
| `Ctrl-D` / `Ctrl-U` | Scroll half a page down / up |
| `Ctrl-J` / `Ctrl-K` | Scroll one step down / up |

### Searching

| Key | Action |
|---|---|
| `/query` | Search forward |
| `?query` | Search backward |
| `*` / `#` | Search forward / backward for the selection or clipboard text |
| `[N]n` | Nth next match |
| `[N]N` | Nth previous match |
| `Enter` | Click the element containing the highlighted result |

### Zoom

| Key | Action |
|---|---|
| `[N]zi` | Zoom text in |
| `[N]zo` | Zoom text out |
| `[N]zI` | Zoom full content in |
| `[N]zO` | Zoom full content out |
| `zz` | Reset zoom |

### Yank

| Key | Action |
|---|---|
| `[dq x]y` | Yank the URI (or current page) into register `x` and the clipboard |
| `[dq x]Y` | Yank the current selection into register `x` and the clipboard |

### Mouse

| Binding | Action |
|---|---|
| `Ctrl-LeftClick`, `MiddleClick` | Open the clicked link in a new tab |
| `Shift-LeftClick` | Push the link to the end of the read-later queue |

---

## Command mode (the `:` prompt)

Opened with `:` or by `o` / `t` / `O` / `T` / `/` / `?`. Multiple commands can be
joined with `|`. Prefix a command with extra `:` or whitespace to keep it out of
history.

### Line editing

| Key | Action |
|---|---|
| `Enter` | Run the command |
| `Esc`, `Ctrl-[`, `Ctrl-C` | Discard and return to Normal mode |
| `Ctrl-H` | Delete the character before the cursor |
| `Ctrl-W` | Delete the previous word |
| `Ctrl-U` | Delete everything between the cursor and the prompt |
| `Ctrl-B` | Move the cursor just after the prompt `:` |
| `Ctrl-E` | Move the cursor to the end |
| `Ctrl-V` | Pass the next key press directly to GTK |
| `Ctrl-R {register}` | Insert the contents of a register |
| `Tab` / `Shift-Tab` | Completion forward / backward |
| `Up` / `Down` | Command history |

Completion covers commands, settings, history, bookmarks and search phrases,
depending on what is typed.

### Ex commands

| Command | Action |
|---|---|
| `:o[pen] [URI]` | Open URI (home page if empty) in the current tab |
| `:t[abopen] [URI]` | Open URI in a new tab |
| `:tabc[lose]` | Close the current tab |
| `:tabn[ext]` | Next tab |
| `:tabp[rev]`, `:tabp[revious]` | Previous tab |
| `:tabfirst` | First tab |
| `:tablast` | Last tab |
| `:bma [tags]` | Bookmark the current page |
| `:bmr [URI]` | Remove bookmark(s) |
| `:handler-add handler=cmd` | Add an external URI handler (`%s` = URI) |
| `:handler-remove handler` | Remove a URI handler |
| `:shortcut-add name=URL` | Add a search shortcut (`$0`–`$9` placeholders) |
| `:shortcut-remove name` | Remove a shortcut |
| `:shortcut-default name` | Make a shortcut the default search |
| `:se[t] var=value` | Set a setting |
| `:se[t] var+=value` | Add to a number / append to a string or list |
| `:se[t] var^=value` | Multiply a number / prepend to a string or list |
| `:se[t] var-=value` | Subtract from a number / remove from a string or list |
| `:se[t] var?` | Show the current value |
| `:se[t] var!` | Toggle a boolean and show the new value |
| `:qpu[sh] [URI]` | Push URI (or current page) to the end of the read-later queue |
| `:qun[shift] [URI]` | Push URI to the front of the queue |
| `:qp[op]` | Open and remove the oldest queue entry |
| `:qc[lear]` | Empty the queue |
| `:au[tocmd] [group] {event} {pat} {cmd}` | Add an autocommand |
| `:au[tocmd]! …` | Remove matching autocommands (several forms) |
| `:aug[roup] {name}` | Select an autocommand group (`end` = default) |
| `:aug[roup]! {name}` | Delete a group |
| `:cl[eardata] [types] [timespan]` | Clear site data (e.g. `:cleardata cookies 2d`) |
| `:sh[ellcmd] cmd` | Run a shell command synchronously, print output in the prompt |
| `:sh[ellcmd]! cmd` | Run asynchronously |
| `:shelle[x] cmd` | Run a command and execute its output as ex commands |
| `:s[ave] [path]` | Download the current page |
| `:so[urce] [file]` | Read ex commands from a file |
| `:q[uit]` | Close tab (or window if last; refused during downloads) |
| `:q[uit]!` | Same, ignoring downloads |
| `:quita[ll]` | Close all tabs and quit |
| `:quita[ll]!` | Same, ignoring downloads |
| `:reg[ister]` | Show all registers |
| `:e[val] javascript` | Evaluate JS in the page and print the result |
| `:e[val]! javascript` | Same, but print nothing |
| `:no[rmal] cmds` | Run Normal-mode keys |
| `:no[rmal]! cmds` | Same, without applying mappings |
| `:ha[rdcopy]` | Print the current document |

### Mapping commands

| Command | Action |
|---|---|
| `:nm[ap] lhs rhs` | Map keys in Normal mode |
| `:im[ap] lhs rhs` | Map keys in Input mode |
| `:cm[ap] lhs rhs` | Map keys in Command mode |
| `:nn[oremap] lhs rhs` | Non-recursive Normal-mode map |
| `:ino[remap] lhs rhs` | Non-recursive Input-mode map |
| `:cno[remap] lhs rhs` | Non-recursive Command-mode map |
| `:nu[nmap] lhs` | Remove a Normal-mode map |
| `:iu[nmap] lhs` | Remove an Input-mode map |
| `:cu[nmap] lhs` | Remove a Command-mode map |

`lhs` ends at the first space; escape a literal space as `\ `, and start a `rhs`
with a space using `<Space>`.

Examples:

```
:nmap <F1> :set scripts=on<CR>:open !glib<Tab><CR>
:cmap <C-G>h /home/gus/Downloads/
:nmap \ \  50G
```

### Autocommand events

`LoadStarting`, `LoadStarted`, `LoadCommitted`, `LoadFinished`,
`DownloadStarted`, `DownloadFinished`, `DownloadFailed`.

`cleardata` data types: `memory-cache`, `disk-cache`, `session-storage`,
`local-storage`, `indexeddb-databases`, `plugin-data`, `cookies`,
`hsts-cache`, `-` (all). Timespan units: `y`, `w`, `d`, `h`, `m`, `s`.

---

## Input mode (inside web forms)

| Key | Action |
|---|---|
| `Esc`, `Ctrl-[` | Back to Normal mode |
| `Ctrl-O` | Run one Normal-mode command, then return to Input |
| `Ctrl-T` | Open `$EDITOR` with the field content |
| `Ctrl-V` | Pass the next key directly to WebKit |
| `Ctrl-Z` | Pass-through mode |

`Ctrl-C` and `Ctrl-X` are handled by WebKit normally (copy/cut); `Ctrl-V` is
reserved by vimb, so paste with middle-click or `Ctrl-Z` → `Ctrl-V` → `Esc`.

## Pass-through mode

| Key | Action |
|---|---|
| `Esc`, `Ctrl-[` | Back to Normal mode |
| everything else | Sent to the web page (lets sites use their own shortcuts) |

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

- `o dog` → DuckDuckGo search for "dog"
- `o dog.com` → `https://dog.com` (the site itself)
- `o https://dog.com/path` → the exact URL
- The start page search box follows the same rule.
- A bare word is searched; anything with a valid domain-shaped host and TLD is
  treated as a site.

## Zen mode

`zt` hides both the tab strip and the bottom status bar, so the page fills the
window. Press `zt` again to bring them back. The state is stored in
`~/.config/vimb/.zen`, so it survives restarts. The prompt (`o`) still works in
zen mode.

## Floating prompt

With the local build (see `LOCAL-BUILD.md`), the `o` / `t` prompt is a compact
rounded pill at the center of the screen, with its completion list directly
beneath it. It is hidden while hint labels are visible.

## Dynamic theme note

`~/.config/vimb/theme.py` reads
`~/.local/state/omarchy/current/theme/colors.toml` and regenerates both the
chrome CSS and `style.css`. It runs at every vimb start and every new tab.
After changing Omarchy themes, open a new tab (`Ctrl-T`, then `Enter`) or
restart vimb. A light theme also flips `dark-mode` off for websites.
