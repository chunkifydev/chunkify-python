# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .player_watermark_position import PlayerWatermarkPosition

__all__ = ["PlayerWatermarkParams"]


class PlayerWatermarkParams(TypedDict, total=False):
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

    position: PlayerWatermarkPosition
    """Position specifies the corner that holds the watermark. Defaults to top-right."""

    size: float
    """
    Size specifies the watermark's size, as a percentage of its default size, which
    is 10% of the player's smaller side. For example, 50 shows it at half size and
    120 at 120%. From 1 to 300. Defaults to 100.
    """
