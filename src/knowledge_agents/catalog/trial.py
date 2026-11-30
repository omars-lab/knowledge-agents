"""Try a change on a copy of the vault before making it in the real one.

`change_and_check` makes a change in the vault folder it is given, rebuilds the generated
sections there and returns every vault rule that now fails. Run it on a copy first (`on_copy`);
only when the copy comes back clean does a script make the same change in the real vault.
"""

from __future__ import annotations

import shutil
import tempfile
from pathlib import Path
from typing import Callable

from knowledge_agents.catalog import generate
from knowledge_agents.catalog.check import check_vault
from knowledge_agents.catalog.vault import load_vault


def change_and_check(root: Path, change: Callable[[Path], object]) -> list[str]:
    """Make `change(root)`, rebuild root's generated sections, and return its problems."""
    change(root)
    generate.write(load_vault(root))
    return [str(p) for p in check_vault(load_vault(root)).problems]


def on_copy(root: Path, change: Callable[[Path], object]) -> list[str]:
    """The problems `change` would leave, found in a throwaway copy of the vault at root."""
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "vault"
        shutil.copytree(root, copy)
        return change_and_check(copy, change)
