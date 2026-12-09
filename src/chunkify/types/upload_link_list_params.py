# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["UploadLinkListParams"]


class UploadLinkListParams(TypedDict, total=False):
    limit: int
    """Limit specifies the maximum number of results to return. Accepts 1 to 100.

    Defaults to 100.
    """

    offset: int
    """Offset specifies the number of results to skip. Must be at least 0.

    Defaults to 0.
    """
