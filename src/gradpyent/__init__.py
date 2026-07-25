"""Generate color gradients from RGB, HTML, and KML color inputs."""

from importlib.metadata import PackageNotFoundError, version

from .colors import known_colors
from .formats import get_verified_color
from .gradient import Gradient
from .rgb import RGB

try:
    __version__ = version("gradpyent")
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = ["RGB", "Gradient", "get_verified_color", "known_colors"]
