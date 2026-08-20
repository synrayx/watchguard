"""WatchGuard: Runs a command whenever files change, with debounce and per-extension rules."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]