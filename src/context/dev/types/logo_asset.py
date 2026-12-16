# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["LogoAsset", "Color"]


class Color(BaseModel):
    hex: str
    """Hex color code, such as `#533afd`."""

    name: Optional[str] = None
    """Human-readable color name."""


class LogoAsset(BaseModel):
    colors: List[Color]
    """Colors in the image."""

    height: int
    """Height, in pixels."""

    mode: Literal["light", "dark", "has_opaque_background"]
    """Background the image suits.

    `has_opaque_background` suits both, because the image has its own.
    """

    type: Literal["logo", "icon"]
    """`logo` is the wide version, `icon` the square one."""

    url: str
    """URL of the hosted image."""

    width: int
    """Width, in pixels."""
