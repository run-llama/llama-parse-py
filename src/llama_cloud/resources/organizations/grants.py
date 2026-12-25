# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncPaginatedCursor, AsyncPaginatedCursor
from ..._base_client import AsyncPaginator, make_request_options
from ...types.organizations import grant_list_params, grant_create_params, grant_update_params
from ...types.organizations.grant import Grant

__all__ = ["GrantsResource", "AsyncGrantsResource"]


class GrantsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> GrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return GrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return GrantsResourceWithStreamingResponse(self)

    def create(
        self,
        organization_id: str,
        *,
        role: Literal["admin", "viewer_v2"],
        email: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Grant:
        """
        Grant a member a role on the organization or one of its projects.

        Returns 409 when the member already holds a role at that scope; change that
        grant instead. Needs the `admin` role on the organization: other members get
        404, as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          role: The role to grant.

          email: A pending invitation's email address. Set this or `user_id`.

          project_id: The project to grant the role on. Omit it to grant the role on the organization.

          user_id: The member to grant the role to. Set this or `email`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return self._post(
            path_template("/api/v2/organizations/{organization_id}/grants", organization_id=organization_id),
            body=maybe_transform(
                {
                    "role": role,
                    "email": email,
                    "project_id": project_id,
                    "user_id": user_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Grant,
        )

    def update(
        self,
        grant_id: str,
        *,
        organization_id: str,
        role: Literal["admin", "viewer_v2"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Grant:
        """
        Change the role a grant holds.

        Needs the `admin` role on the organization: other members get 404, as if it
        didn't exist, and a project-scoped API key gets 403.

        Args:
          role: The new role.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return self._put(
            path_template(
                "/api/v2/organizations/{organization_id}/grants/{grant_id}",
                organization_id=organization_id,
                grant_id=grant_id,
            ),
            body=maybe_transform({"role": role}, grant_update_params.GrantUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Grant,
        )

    def list(
        self,
        organization_id: str,
        *,
        email: Optional[str] | Omit = omit,
        include_total: bool | Omit = omit,
        page_size: int | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        scope_type: Optional[Literal["organization", "project"]] | Omit = omit,
        user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPaginatedCursor[Grant]:
        """
        List the grants on an organization and its projects, newest first.

        Anyone in the organization can list their own grants (`user_id` set to their ID,
        no `email`). Listing anyone else's needs a role on the organization.

        Args:
          email: Only this pending invitation's grants.

          include_total: Include `total_size`, the count of matching items. Adds latency, so leave it off
              unless you need it.

          page_size: Number of items per page

          page_token: Cursor from the previous page's `next_page_token`.

          project_id: Only grants on this project.

          scope_type: Only grants on the organization, or only grants on its projects.

          user_id: Only this user's grants.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return self._get_api_list(
            path_template("/api/v2/organizations/{organization_id}/grants", organization_id=organization_id),
            page=SyncPaginatedCursor[Grant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "email": email,
                        "include_total": include_total,
                        "page_size": page_size,
                        "page_token": page_token,
                        "project_id": project_id,
                        "scope_type": scope_type,
                        "user_id": user_id,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=Grant,
        )

    def delete(
        self,
        grant_id: str,
        *,
        organization_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a grant.

        Returns 409 when it is the member's last grant in the organization; remove the
        member instead. Needs the `admin` role on the organization: other members get
        404, as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/api/v2/organizations/{organization_id}/grants/{grant_id}",
                organization_id=organization_id,
                grant_id=grant_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncGrantsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncGrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return AsyncGrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return AsyncGrantsResourceWithStreamingResponse(self)

    async def create(
        self,
        organization_id: str,
        *,
        role: Literal["admin", "viewer_v2"],
        email: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Grant:
        """
        Grant a member a role on the organization or one of its projects.

        Returns 409 when the member already holds a role at that scope; change that
        grant instead. Needs the `admin` role on the organization: other members get
        404, as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          role: The role to grant.

          email: A pending invitation's email address. Set this or `user_id`.

          project_id: The project to grant the role on. Omit it to grant the role on the organization.

          user_id: The member to grant the role to. Set this or `email`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return await self._post(
            path_template("/api/v2/organizations/{organization_id}/grants", organization_id=organization_id),
            body=await async_maybe_transform(
                {
                    "role": role,
                    "email": email,
                    "project_id": project_id,
                    "user_id": user_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Grant,
        )

    async def update(
        self,
        grant_id: str,
        *,
        organization_id: str,
        role: Literal["admin", "viewer_v2"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Grant:
        """
        Change the role a grant holds.

        Needs the `admin` role on the organization: other members get 404, as if it
        didn't exist, and a project-scoped API key gets 403.

        Args:
          role: The new role.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        return await self._put(
            path_template(
                "/api/v2/organizations/{organization_id}/grants/{grant_id}",
                organization_id=organization_id,
                grant_id=grant_id,
            ),
            body=await async_maybe_transform({"role": role}, grant_update_params.GrantUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Grant,
        )

    def list(
        self,
        organization_id: str,
        *,
        email: Optional[str] | Omit = omit,
        include_total: bool | Omit = omit,
        page_size: int | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        scope_type: Optional[Literal["organization", "project"]] | Omit = omit,
        user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Grant, AsyncPaginatedCursor[Grant]]:
        """
        List the grants on an organization and its projects, newest first.

        Anyone in the organization can list their own grants (`user_id` set to their ID,
        no `email`). Listing anyone else's needs a role on the organization.

        Args:
          email: Only this pending invitation's grants.

          include_total: Include `total_size`, the count of matching items. Adds latency, so leave it off
              unless you need it.

          page_size: Number of items per page

          page_token: Cursor from the previous page's `next_page_token`.

          project_id: Only grants on this project.

          scope_type: Only grants on the organization, or only grants on its projects.

          user_id: Only this user's grants.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        return self._get_api_list(
            path_template("/api/v2/organizations/{organization_id}/grants", organization_id=organization_id),
            page=AsyncPaginatedCursor[Grant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "email": email,
                        "include_total": include_total,
                        "page_size": page_size,
                        "page_token": page_token,
                        "project_id": project_id,
                        "scope_type": scope_type,
                        "user_id": user_id,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=Grant,
        )

    async def delete(
        self,
        grant_id: str,
        *,
        organization_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a grant.

        Returns 409 when it is the member's last grant in the organization; remove the
        member instead. Needs the `admin` role on the organization: other members get
        404, as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not grant_id:
            raise ValueError(f"Expected a non-empty value for `grant_id` but received {grant_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/api/v2/organizations/{organization_id}/grants/{grant_id}",
                organization_id=organization_id,
                grant_id=grant_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class GrantsResourceWithRawResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_raw_response_wrapper(
            grants.create,
        )
        self.update = to_raw_response_wrapper(
            grants.update,
        )
        self.list = to_raw_response_wrapper(
            grants.list,
        )
        self.delete = to_raw_response_wrapper(
            grants.delete,
        )


class AsyncGrantsResourceWithRawResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_raw_response_wrapper(
            grants.create,
        )
        self.update = async_to_raw_response_wrapper(
            grants.update,
        )
        self.list = async_to_raw_response_wrapper(
            grants.list,
        )
        self.delete = async_to_raw_response_wrapper(
            grants.delete,
        )


class GrantsResourceWithStreamingResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_streamed_response_wrapper(
            grants.create,
        )
        self.update = to_streamed_response_wrapper(
            grants.update,
        )
        self.list = to_streamed_response_wrapper(
            grants.list,
        )
        self.delete = to_streamed_response_wrapper(
            grants.delete,
        )


class AsyncGrantsResourceWithStreamingResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_streamed_response_wrapper(
            grants.create,
        )
        self.update = async_to_streamed_response_wrapper(
            grants.update,
        )
        self.list = async_to_streamed_response_wrapper(
            grants.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            grants.delete,
        )
