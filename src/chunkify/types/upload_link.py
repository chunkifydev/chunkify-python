# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["UploadLink"]


class UploadLink(BaseModel):
    """
    A public link that lets visitors of your website upload videos to the Project without an API token. Each upload creates an Asset within the link's limits.
    """

    id: str
    """Unique upload link ID. The public upload URL ends with this ID."""

    allowed_origins: List[str]
    """
    Origins of the websites that can use the upload link, such as
    https://example.com.
    """

    created_at: datetime
    """When the upload link was created."""

    enabled: bool
    """Whether the upload link accepts new uploads."""

    expires_at: Optional[datetime] = None
    """When the upload link stops accepting uploads, or null if it does not expire."""

    hold_for_review: bool
    """Whether Assets created through the link start with public playback off."""

    max_duration_seconds: Optional[int] = None
    """Longest accepted video, in seconds, or null when there is no duration limit."""

    max_file_size_bytes: Optional[int] = None
    """
    Largest accepted file, in bytes, or null when only the plan's file size limit
    applies.
    """

    max_uploads: Optional[int] = None
    """
    Total uploads accepted over the link's lifetime, or null when there is no total
    limit.
    """

    name: str
    """Label of the upload link."""

    updated_at: datetime
    """When the upload link was last updated."""

    uploads_count: int
    """Number of uploads started through the link since it was created."""

    uploads_per_day: int
    """Uploads accepted in any 24-hour period."""

    uploads_per_hour: int
    """Uploads accepted in any one-hour period."""
