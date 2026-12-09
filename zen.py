#!/usr/bin/env python3
"""Toggle vimb zen mode: hide the tab strip and bottom status bar.

The state lives in ~/.config/vimb/.zen, so it survives restarts.
Invoked from a vimb mapping:

    nmap zt :shellex /home/gus/.config/vimb/zen.py<CR>
"""

import sys
from pathlib import Path

CONFIG = Path.home() / ".config" / "vimb"
STATE = CONFIG / ".zen"

if STATE.exists():
    STATE.unlink()
else:
    STATE.write_text("on\n", encoding="utf-8")

# Regenerate the chrome CSS + settings for the new state.
sys.path.insert(0, str(CONFIG))
import theme  # noqa: E402

theme.main()
