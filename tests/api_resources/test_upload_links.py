# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from chunkify import Chunkify, AsyncChunkify
from tests.utils import assert_matches_type
from chunkify.types import UploadLink
from chunkify._utils import parse_datetime
from chunkify.pagination import SyncPaginatedResults, AsyncPaginatedResults

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestUploadLinks:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Chunkify) -> None:
        upload_link = client.upload_links.create(
            allowed_origins=["x"],
            name="x",
        )
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Chunkify) -> None:
        upload_link = client.upload_links.create(
            allowed_origins=["x"],
            name="x",
            enabled=True,
            expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            hold_for_review=True,
            max_duration_seconds=1,
            max_file_size_bytes=1,
            max_uploads=1,
            uploads_per_day=1,
            uploads_per_hour=1,
        )
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Chunkify) -> None:
        response = client.upload_links.with_raw_response.create(
            allowed_origins=["x"],
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = response.parse()
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Chunkify) -> None:
        with client.upload_links.with_streaming_response.create(
            allowed_origins=["x"],
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = response.parse()
            assert_matches_type(UploadLink, upload_link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Chunkify) -> None:
        upload_link = client.upload_links.retrieve(
            "uploadLinkId",
        )
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Chunkify) -> None:
        response = client.upload_links.with_raw_response.retrieve(
            "uploadLinkId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = response.parse()
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Chunkify) -> None:
        with client.upload_links.with_streaming_response.retrieve(
            "uploadLinkId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = response.parse()
            assert_matches_type(UploadLink, upload_link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Chunkify) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_link_id` but received ''"):
            client.upload_links.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Chunkify) -> None:
        upload_link = client.upload_links.update(
            upload_link_id="uploadLinkId",
        )
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Chunkify) -> None:
        upload_link = client.upload_links.update(
            upload_link_id="uploadLinkId",
            allowed_origins=["x"],
            enabled=True,
            expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            hold_for_review=True,
            max_duration_seconds=1,
            max_file_size_bytes=1,
            max_uploads=1,
            name="x",
            uploads_per_day=1,
            uploads_per_hour=1,
        )
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Chunkify) -> None:
        response = client.upload_links.with_raw_response.update(
            upload_link_id="uploadLinkId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = response.parse()
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Chunkify) -> None:
        with client.upload_links.with_streaming_response.update(
            upload_link_id="uploadLinkId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = response.parse()
            assert upload_link is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Chunkify) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_link_id` but received ''"):
            client.upload_links.with_raw_response.update(
                upload_link_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Chunkify) -> None:
        upload_link = client.upload_links.list()
        assert_matches_type(SyncPaginatedResults[UploadLink], upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Chunkify) -> None:
        upload_link = client.upload_links.list(
            limit=1,
            offset=0,
        )
        assert_matches_type(SyncPaginatedResults[UploadLink], upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Chunkify) -> None:
        response = client.upload_links.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = response.parse()
        assert_matches_type(SyncPaginatedResults[UploadLink], upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Chunkify) -> None:
        with client.upload_links.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = response.parse()
            assert_matches_type(SyncPaginatedResults[UploadLink], upload_link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Chunkify) -> None:
        upload_link = client.upload_links.delete(
            "uploadLinkId",
        )
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Chunkify) -> None:
        response = client.upload_links.with_raw_response.delete(
            "uploadLinkId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = response.parse()
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Chunkify) -> None:
        with client.upload_links.with_streaming_response.delete(
            "uploadLinkId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = response.parse()
            assert upload_link is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Chunkify) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_link_id` but received ''"):
            client.upload_links.with_raw_response.delete(
                "",
            )


class TestAsyncUploadLinks:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.create(
            allowed_origins=["x"],
            name="x",
        )
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.create(
            allowed_origins=["x"],
            name="x",
            enabled=True,
            expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            hold_for_review=True,
            max_duration_seconds=1,
            max_file_size_bytes=1,
            max_uploads=1,
            uploads_per_day=1,
            uploads_per_hour=1,
        )
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncChunkify) -> None:
        response = await async_client.upload_links.with_raw_response.create(
            allowed_origins=["x"],
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = await response.parse()
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncChunkify) -> None:
        async with async_client.upload_links.with_streaming_response.create(
            allowed_origins=["x"],
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = await response.parse()
            assert_matches_type(UploadLink, upload_link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.retrieve(
            "uploadLinkId",
        )
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncChunkify) -> None:
        response = await async_client.upload_links.with_raw_response.retrieve(
            "uploadLinkId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = await response.parse()
        assert_matches_type(UploadLink, upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncChunkify) -> None:
        async with async_client.upload_links.with_streaming_response.retrieve(
            "uploadLinkId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = await response.parse()
            assert_matches_type(UploadLink, upload_link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncChunkify) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_link_id` but received ''"):
            await async_client.upload_links.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.update(
            upload_link_id="uploadLinkId",
        )
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.update(
            upload_link_id="uploadLinkId",
            allowed_origins=["x"],
            enabled=True,
            expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            hold_for_review=True,
            max_duration_seconds=1,
            max_file_size_bytes=1,
            max_uploads=1,
            name="x",
            uploads_per_day=1,
            uploads_per_hour=1,
        )
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncChunkify) -> None:
        response = await async_client.upload_links.with_raw_response.update(
            upload_link_id="uploadLinkId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = await response.parse()
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncChunkify) -> None:
        async with async_client.upload_links.with_streaming_response.update(
            upload_link_id="uploadLinkId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = await response.parse()
            assert upload_link is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncChunkify) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_link_id` but received ''"):
            await async_client.upload_links.with_raw_response.update(
                upload_link_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.list()
        assert_matches_type(AsyncPaginatedResults[UploadLink], upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.list(
            limit=1,
            offset=0,
        )
        assert_matches_type(AsyncPaginatedResults[UploadLink], upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncChunkify) -> None:
        response = await async_client.upload_links.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = await response.parse()
        assert_matches_type(AsyncPaginatedResults[UploadLink], upload_link, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncChunkify) -> None:
        async with async_client.upload_links.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = await response.parse()
            assert_matches_type(AsyncPaginatedResults[UploadLink], upload_link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncChunkify) -> None:
        upload_link = await async_client.upload_links.delete(
            "uploadLinkId",
        )
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncChunkify) -> None:
        response = await async_client.upload_links.with_raw_response.delete(
            "uploadLinkId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload_link = await response.parse()
        assert upload_link is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncChunkify) -> None:
        async with async_client.upload_links.with_streaming_response.delete(
            "uploadLinkId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload_link = await response.parse()
            assert upload_link is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncChunkify) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `upload_link_id` but received ''"):
            await async_client.upload_links.with_raw_response.delete(
                "",
            )
