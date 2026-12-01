# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .player_control import PlayerControl
from .player_palette import PlayerPalette
from .player_theme_mode import PlayerThemeMode

__all__ = ["PlayerAppearance", "Brand", "Watermark"]


class Brand(BaseModel):
    """Brand specifies the logo shown in the control bar.

    Omitted when the Project has none.
    """

    image_url: str
    """ImageUrl specifies the URL of the control-bar logo, served by Chunkify's CDN."""

    label: Optional[str] = None
    """Label specifies the logo's accessible name. Omitted when not set."""

    link_url: Optional[str] = None
    """LinkUrl specifies the page the logo opens in a new tab.

    Omitted when the logo has no link.
    """


class Watermark(BaseModel):
    """Watermark specifies the logo shown over the video.

    Omitted when the Project has none.
    """

    autohide: bool
    """Autohide specifies whether the watermark hides with the player controls."""

    image_url: str
    """ImageUrl specifies the URL of the watermark image, served by Chunkify's CDN."""

    offset: float
    """
    Offset specifies the watermark's distance from its corner, as a percentage of
    the player's smaller side.
    """

    opacity: float
    """Opacity specifies the watermark's opacity, from 0 to 1."""

    position: Literal["top-left", "top-right", "bottom-left", "bottom-right"]
    """Position specifies the corner that holds the watermark."""

    size: float
    """Size specifies the watermark's size, as a percentage of its default size."""


class PlayerAppearance(BaseModel):
    dark: PlayerPalette
    """Dark specifies the player colours in dark mode."""

    hidden_controls: List[PlayerControl]
    """
    HiddenControls lists the player buttons to hide. Other buttons appear when the
    browser and video support them.
    """

    light: PlayerPalette
    """Light specifies the player colours in light mode."""

    mode: PlayerThemeMode
    """Mode specifies which palette the player uses.

    auto follows the viewer's system setting.
    """

    brand: Optional[Brand] = None
    """Brand specifies the logo shown in the control bar.

    Omitted when the Project has none.
    """

    watermark: Optional[Watermark] = None
    """Watermark specifies the logo shown over the video.

    Omitted when the Project has none.
    """
