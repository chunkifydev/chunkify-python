# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["PlayerBrandParams"]


class PlayerBrandParams(TypedDict, total=False):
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
