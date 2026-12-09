# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["UploadLinkUpdateParams"]


class UploadLinkUpdateParams(TypedDict, total=False):
    allowed_origins: SequenceNotStr[str]
    """
    AllowedOrigins specifies the websites that can use the upload link, as origins
    such as https://example.com. Provide 1 to 20 origins, without a path. Each
    subdomain and port is a separate origin. Origins must use HTTPS, except
    localhost. Requests from other websites are refused. This limits reuse of the
    link and is not an access control.
    """

    enabled: bool
    """Enabled specifies whether the upload link accepts new uploads."""

    expires_at: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """ExpiresAt specifies when the upload link stops accepting uploads.

    Set null to remove the expiry.
    """

    hold_for_review: bool
    """
    HoldForReview specifies whether Assets created through the link start with
    public playback off, so their embed does not play until you turn public playback
    on. Changing it does not affect Assets already created.
    """

    max_duration_seconds: Optional[int]
    """
    MaxDurationSeconds specifies the longest video the upload link accepts, in
    seconds. The duration is checked when the upload completes; a longer video fails
    the upload and no Asset is created. Set null to remove the limit.
    """

    max_file_size_bytes: Optional[int]
    """
    MaxFileSizeBytes specifies the largest file the upload link accepts, in bytes.
    Defaults to the plan's file size limit, which always applies. Set null to remove
    the limit.
    """

    max_uploads: Optional[int]
    """
    MaxUploads specifies the total number of uploads the link accepts over its
    lifetime. Set null to remove the limit.
    """

    name: str
    """
    Name specifies a label for the upload link, shown in the dashboard. Use 1 to 128
    characters.
    """

    uploads_per_day: int
    """
    UploadsPerDay specifies how many uploads the link accepts in any 24-hour period.
    Accepts 1 to 100000.
    """

    uploads_per_hour: int
    """
    UploadsPerHour specifies how many uploads the link accepts in any one-hour
    period. Accepts 1 to 10000.
    """
