# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["PlayerPalette"]


class PlayerPalette(BaseModel):
    accent: str
    """Accent specifies the colour of progress and active controls."""

    primary: str
    """Primary specifies the colour of control icons and text."""

    secondary: str
    """
    Secondary specifies the background colour of player buttons. #00000000 makes the
    buttons transparent.
    """
