# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Union, Optional, cast
from datetime import datetime

import httpx

from ..types import upload_link_list_params, upload_link_create_params, upload_link_update_params
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._wrappers import DataWrapper
from ..pagination import SyncPaginatedResults, AsyncPaginatedResults
from .._base_client import AsyncPaginator, make_request_options
from ..types.upload_link import UploadLink

__all__ = ["UploadLinksResource", "AsyncUploadLinksResource"]


class UploadLinksResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> UploadLinksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/chunkifydev/chunkify-python#accessing-raw-response-data-eg-headers
        """
        return UploadLinksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UploadLinksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/chunkifydev/chunkify-python#with_streaming_response
        """
        return UploadLinksResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        allowed_origins: SequenceNotStr[str],
        name: str,
        enabled: bool | Omit = omit,
        expires_at: Union[str, datetime] | Omit = omit,
        hold_for_review: bool | Omit = omit,
        max_duration_seconds: int | Omit = omit,
        max_file_size_bytes: int | Omit = omit,
        max_uploads: int | Omit = omit,
        uploads_per_day: int | Omit = omit,
        uploads_per_hour: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadLink:
        """Create an upload link for the Project.

        Visitors of the allowed websites can then
        upload videos through it without an API token, and each upload creates an Asset
        with the Project's settings.

        Args:
          allowed_origins: AllowedOrigins specifies the websites that can use the upload link, as origins
              such as https://example.com. Provide 1 to 20 origins, without a path. Each
              subdomain and port is a separate origin. Origins must use HTTPS, except
              localhost. Requests from other websites are refused. This limits reuse of the
              link and is not an access control.

          name: Name specifies a label for the upload link, shown in the dashboard. Use 1 to 128
              characters.

          enabled: Enabled specifies whether the upload link accepts new uploads. Defaults to true.

          expires_at: ExpiresAt specifies when the upload link stops accepting uploads. Omit for a
              link that does not expire.

          hold_for_review: HoldForReview specifies whether Assets created through the link start with
              public playback off, so their embed does not play until you turn public playback
              on. Defaults to false.

          max_duration_seconds: MaxDurationSeconds specifies the longest video the upload link accepts, in
              seconds. The duration is checked when the upload completes; a longer video fails
              the upload and no Asset is created.

          max_file_size_bytes: MaxFileSizeBytes specifies the largest file the upload link accepts, in bytes.
              Defaults to the plan's file size limit, which always applies.

          max_uploads: MaxUploads specifies the total number of uploads the link accepts over its
              lifetime. Omit for no total limit.

          uploads_per_day: UploadsPerDay specifies how many uploads the link accepts in any 24-hour period.
              Accepts 1 to 100000. Defaults to 50.

          uploads_per_hour: UploadsPerHour specifies how many uploads the link accepts in any one-hour
              period. Accepts 1 to 10000. Defaults to 10.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/upload-links",
            body=maybe_transform(
                {
                    "allowed_origins": allowed_origins,
                    "name": name,
                    "enabled": enabled,
                    "expires_at": expires_at,
                    "hold_for_review": hold_for_review,
                    "max_duration_seconds": max_duration_seconds,
                    "max_file_size_bytes": max_file_size_bytes,
                    "max_uploads": max_uploads,
                    "uploads_per_day": uploads_per_day,
                    "uploads_per_hour": uploads_per_hour,
                },
                upload_link_create_params.UploadLinkCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[UploadLink]._unwrapper,
                security={"project_access_token": True},
            ),
            cast_to=cast(Type[UploadLink], DataWrapper[UploadLink]),
        )

    def retrieve(
        self,
        upload_link_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadLink:
        """
        Retrieve an upload link with its limits and the number of uploads it has
        started.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not upload_link_id:
            raise ValueError(f"Expected a non-empty value for `upload_link_id` but received {upload_link_id!r}")
        return self._get(
            path_template("/upload-links/{upload_link_id}", upload_link_id=upload_link_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[UploadLink]._unwrapper,
                security={"project_access_token": True},
            ),
            cast_to=cast(Type[UploadLink], DataWrapper[UploadLink]),
        )

    def update(
        self,
        upload_link_id: str,
        *,
        allowed_origins: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        hold_for_review: bool | Omit = omit,
        max_duration_seconds: Optional[int] | Omit = omit,
        max_file_size_bytes: Optional[int] | Omit = omit,
        max_uploads: Optional[int] | Omit = omit,
        name: str | Omit = omit,
        uploads_per_day: int | Omit = omit,
        uploads_per_hour: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Update an upload link's settings.

        Changes apply to new uploads; uploads already
        started are not affected.

        Args:
          allowed_origins: AllowedOrigins specifies the websites that can use the upload link, as origins
              such as https://example.com. Provide 1 to 20 origins, without a path. Each
              subdomain and port is a separate origin. Origins must use HTTPS, except
              localhost. Requests from other websites are refused. This limits reuse of the
              link and is not an access control.

          enabled: Enabled specifies whether the upload link accepts new uploads.

          expires_at: ExpiresAt specifies when the upload link stops accepting uploads. Set null to
              remove the expiry.

          hold_for_review: HoldForReview specifies whether Assets created through the link start with
              public playback off, so their embed does not play until you turn public playback
              on. Changing it does not affect Assets already created.

          max_duration_seconds: MaxDurationSeconds specifies the longest video the upload link accepts, in
              seconds. The duration is checked when the upload completes; a longer video fails
              the upload and no Asset is created. Set null to remove the limit.

          max_file_size_bytes: MaxFileSizeBytes specifies the largest file the upload link accepts, in bytes.
              Defaults to the plan's file size limit, which always applies. Set null to remove
              the limit.

          max_uploads: MaxUploads specifies the total number of uploads the link accepts over its
              lifetime. Set null to remove the limit.

          name: Name specifies a label for the upload link, shown in the dashboard. Use 1 to 128
              characters.

          uploads_per_day: UploadsPerDay specifies how many uploads the link accepts in any 24-hour period.
              Accepts 1 to 100000.

          uploads_per_hour: UploadsPerHour specifies how many uploads the link accepts in any one-hour
              period. Accepts 1 to 10000.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not upload_link_id:
            raise ValueError(f"Expected a non-empty value for `upload_link_id` but received {upload_link_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._patch(
            path_template("/upload-links/{upload_link_id}", upload_link_id=upload_link_id),
            body=maybe_transform(
                {
                    "allowed_origins": allowed_origins,
                    "enabled": enabled,
                    "expires_at": expires_at,
                    "hold_for_review": hold_for_review,
                    "max_duration_seconds": max_duration_seconds,
                    "max_file_size_bytes": max_file_size_bytes,
                    "max_uploads": max_uploads,
                    "name": name,
                    "uploads_per_day": uploads_per_day,
                    "uploads_per_hour": uploads_per_hour,
                },
                upload_link_update_params.UploadLinkUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                security={"project_access_token": True},
            ),
            cast_to=NoneType,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPaginatedResults[UploadLink]:
        """
        List the upload links in the Project, newest first.

        Args:
          limit: Limit specifies the maximum number of results to return. Accepts 1 to 100.
              Defaults to 100.

          offset: Offset specifies the number of results to skip. Must be at least 0. Defaults
              to 0.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/upload-links",
            page=SyncPaginatedResults[UploadLink],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                    },
                    upload_link_list_params.UploadLinkListParams,
                ),
                security={"project_access_token": True},
            ),
            model=UploadLink,
        )

    def delete(
        self,
        upload_link_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete an upload link.

        Its URL stops accepting uploads immediately. Assets and
        Uploads already created through it are kept.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not upload_link_id:
            raise ValueError(f"Expected a non-empty value for `upload_link_id` but received {upload_link_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/upload-links/{upload_link_id}", upload_link_id=upload_link_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                security={"project_access_token": True},
            ),
            cast_to=NoneType,
        )


class AsyncUploadLinksResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncUploadLinksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/chunkifydev/chunkify-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUploadLinksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUploadLinksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/chunkifydev/chunkify-python#with_streaming_response
        """
        return AsyncUploadLinksResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        allowed_origins: SequenceNotStr[str],
        name: str,
        enabled: bool | Omit = omit,
        expires_at: Union[str, datetime] | Omit = omit,
        hold_for_review: bool | Omit = omit,
        max_duration_seconds: int | Omit = omit,
        max_file_size_bytes: int | Omit = omit,
        max_uploads: int | Omit = omit,
        uploads_per_day: int | Omit = omit,
        uploads_per_hour: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadLink:
        """Create an upload link for the Project.

        Visitors of the allowed websites can then
        upload videos through it without an API token, and each upload creates an Asset
        with the Project's settings.

        Args:
          allowed_origins: AllowedOrigins specifies the websites that can use the upload link, as origins
              such as https://example.com. Provide 1 to 20 origins, without a path. Each
              subdomain and port is a separate origin. Origins must use HTTPS, except
              localhost. Requests from other websites are refused. This limits reuse of the
              link and is not an access control.

          name: Name specifies a label for the upload link, shown in the dashboard. Use 1 to 128
              characters.

          enabled: Enabled specifies whether the upload link accepts new uploads. Defaults to true.

          expires_at: ExpiresAt specifies when the upload link stops accepting uploads. Omit for a
              link that does not expire.

          hold_for_review: HoldForReview specifies whether Assets created through the link start with
              public playback off, so their embed does not play until you turn public playback
              on. Defaults to false.

          max_duration_seconds: MaxDurationSeconds specifies the longest video the upload link accepts, in
              seconds. The duration is checked when the upload completes; a longer video fails
              the upload and no Asset is created.

          max_file_size_bytes: MaxFileSizeBytes specifies the largest file the upload link accepts, in bytes.
              Defaults to the plan's file size limit, which always applies.

          max_uploads: MaxUploads specifies the total number of uploads the link accepts over its
              lifetime. Omit for no total limit.

          uploads_per_day: UploadsPerDay specifies how many uploads the link accepts in any 24-hour period.
              Accepts 1 to 100000. Defaults to 50.

          uploads_per_hour: UploadsPerHour specifies how many uploads the link accepts in any one-hour
              period. Accepts 1 to 10000. Defaults to 10.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/upload-links",
            body=await async_maybe_transform(
                {
                    "allowed_origins": allowed_origins,
                    "name": name,
                    "enabled": enabled,
                    "expires_at": expires_at,
                    "hold_for_review": hold_for_review,
                    "max_duration_seconds": max_duration_seconds,
                    "max_file_size_bytes": max_file_size_bytes,
                    "max_uploads": max_uploads,
                    "uploads_per_day": uploads_per_day,
                    "uploads_per_hour": uploads_per_hour,
                },
                upload_link_create_params.UploadLinkCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[UploadLink]._unwrapper,
                security={"project_access_token": True},
            ),
            cast_to=cast(Type[UploadLink], DataWrapper[UploadLink]),
        )

    async def retrieve(
        self,
        upload_link_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadLink:
        """
        Retrieve an upload link with its limits and the number of uploads it has
        started.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not upload_link_id:
            raise ValueError(f"Expected a non-empty value for `upload_link_id` but received {upload_link_id!r}")
        return await self._get(
            path_template("/upload-links/{upload_link_id}", upload_link_id=upload_link_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                post_parser=DataWrapper[UploadLink]._unwrapper,
                security={"project_access_token": True},
            ),
            cast_to=cast(Type[UploadLink], DataWrapper[UploadLink]),
        )

    async def update(
        self,
        upload_link_id: str,
        *,
        allowed_origins: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        hold_for_review: bool | Omit = omit,
        max_duration_seconds: Optional[int] | Omit = omit,
        max_file_size_bytes: Optional[int] | Omit = omit,
        max_uploads: Optional[int] | Omit = omit,
        name: str | Omit = omit,
        uploads_per_day: int | Omit = omit,
        uploads_per_hour: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Update an upload link's settings.

        Changes apply to new uploads; uploads already
        started are not affected.

        Args:
          allowed_origins: AllowedOrigins specifies the websites that can use the upload link, as origins
              such as https://example.com. Provide 1 to 20 origins, without a path. Each
              subdomain and port is a separate origin. Origins must use HTTPS, except
              localhost. Requests from other websites are refused. This limits reuse of the
              link and is not an access control.

          enabled: Enabled specifies whether the upload link accepts new uploads.

          expires_at: ExpiresAt specifies when the upload link stops accepting uploads. Set null to
              remove the expiry.

          hold_for_review: HoldForReview specifies whether Assets created through the link start with
              public playback off, so their embed does not play until you turn public playback
              on. Changing it does not affect Assets already created.

          max_duration_seconds: MaxDurationSeconds specifies the longest video the upload link accepts, in
              seconds. The duration is checked when the upload completes; a longer video fails
              the upload and no Asset is created. Set null to remove the limit.

          max_file_size_bytes: MaxFileSizeBytes specifies the largest file the upload link accepts, in bytes.
              Defaults to the plan's file size limit, which always applies. Set null to remove
              the limit.

          max_uploads: MaxUploads specifies the total number of uploads the link accepts over its
              lifetime. Set null to remove the limit.

          name: Name specifies a label for the upload link, shown in the dashboard. Use 1 to 128
              characters.

          uploads_per_day: UploadsPerDay specifies how many uploads the link accepts in any 24-hour period.
              Accepts 1 to 100000.

          uploads_per_hour: UploadsPerHour specifies how many uploads the link accepts in any one-hour
              period. Accepts 1 to 10000.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not upload_link_id:
            raise ValueError(f"Expected a non-empty value for `upload_link_id` but received {upload_link_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._patch(
            path_template("/upload-links/{upload_link_id}", upload_link_id=upload_link_id),
            body=await async_maybe_transform(
                {
                    "allowed_origins": allowed_origins,
                    "enabled": enabled,
                    "expires_at": expires_at,
                    "hold_for_review": hold_for_review,
                    "max_duration_seconds": max_duration_seconds,
                    "max_file_size_bytes": max_file_size_bytes,
                    "max_uploads": max_uploads,
                    "name": name,
                    "uploads_per_day": uploads_per_day,
                    "uploads_per_hour": uploads_per_hour,
                },
                upload_link_update_params.UploadLinkUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                security={"project_access_token": True},
            ),
            cast_to=NoneType,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[UploadLink, AsyncPaginatedResults[UploadLink]]:
        """
        List the upload links in the Project, newest first.

        Args:
          limit: Limit specifies the maximum number of results to return. Accepts 1 to 100.
              Defaults to 100.

          offset: Offset specifies the number of results to skip. Must be at least 0. Defaults
              to 0.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/upload-links",
            page=AsyncPaginatedResults[UploadLink],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "offset": offset,
                    },
                    upload_link_list_params.UploadLinkListParams,
                ),
                security={"project_access_token": True},
            ),
            model=UploadLink,
        )

    async def delete(
        self,
        upload_link_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete an upload link.

        Its URL stops accepting uploads immediately. Assets and
        Uploads already created through it are kept.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not upload_link_id:
            raise ValueError(f"Expected a non-empty value for `upload_link_id` but received {upload_link_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/upload-links/{upload_link_id}", upload_link_id=upload_link_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                security={"project_access_token": True},
            ),
            cast_to=NoneType,
        )


class UploadLinksResourceWithRawResponse:
    def __init__(self, upload_links: UploadLinksResource) -> None:
        self._upload_links = upload_links

        self.create = to_raw_response_wrapper(
            upload_links.create,
        )
        self.retrieve = to_raw_response_wrapper(
            upload_links.retrieve,
        )
        self.update = to_raw_response_wrapper(
            upload_links.update,
        )
        self.list = to_raw_response_wrapper(
            upload_links.list,
        )
        self.delete = to_raw_response_wrapper(
            upload_links.delete,
        )


class AsyncUploadLinksResourceWithRawResponse:
    def __init__(self, upload_links: AsyncUploadLinksResource) -> None:
        self._upload_links = upload_links

        self.create = async_to_raw_response_wrapper(
            upload_links.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            upload_links.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            upload_links.update,
        )
        self.list = async_to_raw_response_wrapper(
            upload_links.list,
        )
        self.delete = async_to_raw_response_wrapper(
            upload_links.delete,
        )


class UploadLinksResourceWithStreamingResponse:
    def __init__(self, upload_links: UploadLinksResource) -> None:
        self._upload_links = upload_links

        self.create = to_streamed_response_wrapper(
            upload_links.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            upload_links.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            upload_links.update,
        )
        self.list = to_streamed_response_wrapper(
            upload_links.list,
        )
        self.delete = to_streamed_response_wrapper(
            upload_links.delete,
        )


class AsyncUploadLinksResourceWithStreamingResponse:
    def __init__(self, upload_links: AsyncUploadLinksResource) -> None:
        self._upload_links = upload_links

        self.create = async_to_streamed_response_wrapper(
            upload_links.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            upload_links.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            upload_links.update,
        )
        self.list = async_to_streamed_response_wrapper(
            upload_links.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            upload_links.delete,
        )
