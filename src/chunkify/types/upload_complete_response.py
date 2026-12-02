# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel
from .upload_completion import UploadCompletion

__all__ = ["UploadCompleteResponse"]


class UploadCompleteResponse(BaseModel):
    data: UploadCompletion
    """Data contains the completed Upload"""

    status: Literal["success"]
    """Status indicates the response status "success" """
