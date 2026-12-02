# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .player_watermark_position import PlayerWatermarkPosition

__all__ = ["PlayerWatermark"]


class PlayerWatermark(BaseModel):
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

    position: PlayerWatermarkPosition
    """Position specifies the corner that holds the watermark."""

    size: float
    """Size specifies the watermark's size, as a percentage of its default size."""
