# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .player_brand import PlayerBrand
from .player_control import PlayerControl
from .player_palette import PlayerPalette
from .player_watermark import PlayerWatermark
from .player_theme_mode import PlayerThemeMode

__all__ = ["PlayerAppearance"]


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

    brand: Optional[PlayerBrand] = None
    """Brand specifies the logo shown in the control bar.

    Omitted when the Project has none.
    """

    watermark: Optional[PlayerWatermark] = None
    """Watermark specifies the logo shown over the video.

    Omitted when the Project has none.
    """
