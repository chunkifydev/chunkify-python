# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["PlayerBrand"]


class PlayerBrand(BaseModel):
    image_url: str
    """ImageUrl specifies the URL of the control-bar logo, served by Chunkify's CDN."""

    label: Optional[str] = None
    """Label specifies the logo's accessible name. Omitted when not set."""

    link_url: Optional[str] = None
    """LinkUrl specifies the page the logo opens in a new tab.

    Omitted when the logo has no link.
    """
