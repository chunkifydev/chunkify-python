# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, TypedDict

from .player_control import PlayerControl
from .player_theme_mode import PlayerThemeMode
from .player_palette_params import PlayerPaletteParams

__all__ = ["PlayerAppearanceParams", "Brand", "Watermark"]


class Brand(TypedDict, total=False):
    """Brand specifies a logo shown in the control bar. Omit for no logo."""

    image_url: Required[str]
    """
    ImageUrl specifies the control-bar logo. Send a data:image/png, data:image/webp
    or data:image/jpeg base64 URL to upload a new image, up to 256 KB and 2048
    pixels on each side. Send the current image_url to keep the saved image.
    """

    label: str
    """Label specifies the logo's accessible name, such as your company name."""

    link_url: str
    """LinkUrl specifies an http or https page the logo opens in a new tab.

    Omit for a logo without a link.
    """


class Watermark(TypedDict, total=False):
    """Watermark specifies a logo shown over the video. Omit for no watermark."""

    image_url: Required[str]
    """
    ImageUrl specifies the watermark image. Send a data:image/png, data:image/webp
    or data:image/jpeg base64 URL to upload a new image, up to 256 KB and 2048
    pixels on each side. Send the current image_url to keep the saved image.
    """

    autohide: bool
    """Autohide specifies whether the watermark hides with the player controls.

    Defaults to false.
    """

    offset: float
    """
    Offset specifies the watermark's distance from its corner, as a percentage of
    the player's smaller side. From 0 to 20. Defaults to 3.
    """

    opacity: float
    """Opacity specifies the watermark's opacity, from 0 (invisible) to 1 (opaque).

    Defaults to 1.
    """

    position: Literal["top-left", "top-right", "bottom-left", "bottom-right"]
    """Position specifies the corner that holds the watermark. Defaults to top-right."""

    size: float
    """
    Size specifies the watermark's size, as a percentage of its default size, which
    is 10% of the player's smaller side. For example, 50 shows it at half size and
    120 at 120%. From 1 to 300. Defaults to 100.
    """


class PlayerAppearanceParams(TypedDict, total=False):
    brand: Brand
    """Brand specifies a logo shown in the control bar. Omit for no logo."""

    dark: PlayerPaletteParams
    """Dark specifies the player colours in dark mode.

    Omit to use the default dark colours.
    """

    hidden_controls: List[PlayerControl]
    """HiddenControls lists the player buttons to hide.

    Defaults to ["pip"]. Other buttons appear when the browser and video support
    them.
    """

    light: PlayerPaletteParams
    """Light specifies the player colours in light mode.

    Omit to use the default light colours.
    """

    mode: PlayerThemeMode
    """Mode specifies which palette the player uses.

    auto follows the viewer's system setting. An embed can override it with its
    theme URL parameter. Defaults to auto.
    """

    watermark: Watermark
    """Watermark specifies a logo shown over the video. Omit for no watermark."""
