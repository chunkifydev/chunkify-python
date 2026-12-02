# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["UploadCompleteResponse", "Data"]


class Data(BaseModel):
    """Data contains the completed Upload"""

    id: str
    """Id is the identifier of the completed Upload"""

    source_id: str
    """SourceId is the id of the Source created from the Upload"""

    status: Literal["completed"]
    """Status is always "completed" """

    asset_id: Optional[str] = None
    """
    AssetId is the id of the Asset created from the Upload. Present when the Upload
    was created with create_asset, until that Asset is deleted.
    """


class UploadCompleteResponse(BaseModel):
    data: Data
    """Data contains the completed Upload"""

    status: Literal["success"]
    """Status indicates the response status "success" """
