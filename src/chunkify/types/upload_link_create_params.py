# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["UploadLinkCreateParams"]


class UploadLinkCreateParams(TypedDict, total=False):
    allowed_origins: Required[SequenceNotStr[str]]
    """
    AllowedOrigins specifies the websites that can use the upload link, as origins
    such as https://example.com. Provide 1 to 20 origins, without a path. Each
    subdomain and port is a separate origin. Origins must use HTTPS, except
    localhost. Requests from other websites are refused. This limits reuse of the
    link and is not an access control.
    """

    name: Required[str]
    """
    Name specifies a label for the upload link, shown in the dashboard. Use 1 to 128
    characters.
    """

    enabled: bool
    """Enabled specifies whether the upload link accepts new uploads.

    Defaults to true.
    """

    expires_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """ExpiresAt specifies when the upload link stops accepting uploads.

    Omit for a link that does not expire.
    """

    hold_for_review: bool
    """
    HoldForReview specifies whether Assets created through the link start with
    public playback off, so their embed does not play until you turn public playback
    on. Defaults to false.
    """

    max_duration_seconds: int
    """
    MaxDurationSeconds specifies the longest video the upload link accepts, in
    seconds. The duration is checked when the upload completes; a longer video fails
    the upload and no Asset is created.
    """

    max_file_size_bytes: int
    """
    MaxFileSizeBytes specifies the largest file the upload link accepts, in bytes.
    Defaults to the plan's file size limit, which always applies.
    """

    max_uploads: int
    """
    MaxUploads specifies the total number of uploads the link accepts over its
    lifetime. Omit for no total limit.
    """

    uploads_per_day: int
    """
    UploadsPerDay specifies how many uploads the link accepts in any 24-hour period.
    Accepts 1 to 100000. Defaults to 50.
    """

    uploads_per_hour: int
    """
    UploadsPerHour specifies how many uploads the link accepts in any one-hour
    period. Accepts 1 to 10000. Defaults to 10.
    """
