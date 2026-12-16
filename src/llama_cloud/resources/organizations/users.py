# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.organizations import user_set_access_params
from ...types.organizations.member_access import MemberAccess

__all__ = ["UsersResource", "AsyncUsersResource"]


class UsersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> UsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return UsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return UsersResourceWithStreamingResponse(self)

    def set_access(
        self,
        user_id: str,
        *,
        organization_id: str,
        organization_role: Optional[Literal["admin", "viewer_v2"]] | Omit = omit,
        project_roles: Iterable[user_set_access_params.ProjectRole] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemberAccess:
        """
        Set every role a member holds in the organization, replacing the ones they hold
        now.

        The changes apply together or not at all. Returns the member's grants
        afterwards. Needs the `admin` role on the organization: other members get 404,
        as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          organization_role: The member's role on the organization, which covers its projects as the role
              allows. Omit it to give project roles only.

          project_roles: The member's role on each project, beside any organization role.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._put(
            path_template(
                "/api/v2/organizations/{organization_id}/users/{user_id}/access",
                organization_id=organization_id,
                user_id=user_id,
            ),
            body=maybe_transform(
                {
                    "organization_role": organization_role,
                    "project_roles": project_roles,
                },
                user_set_access_params.UserSetAccessParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemberAccess,
        )


class AsyncUsersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncUsersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return AsyncUsersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUsersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return AsyncUsersResourceWithStreamingResponse(self)

    async def set_access(
        self,
        user_id: str,
        *,
        organization_id: str,
        organization_role: Optional[Literal["admin", "viewer_v2"]] | Omit = omit,
        project_roles: Iterable[user_set_access_params.ProjectRole] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MemberAccess:
        """
        Set every role a member holds in the organization, replacing the ones they hold
        now.

        The changes apply together or not at all. Returns the member's grants
        afterwards. Needs the `admin` role on the organization: other members get 404,
        as if it didn't exist, and a project-scoped API key gets 403.

        Args:
          organization_role: The member's role on the organization, which covers its projects as the role
              allows. Omit it to give project roles only.

          project_roles: The member's role on each project, beside any organization role.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organization_id:
            raise ValueError(f"Expected a non-empty value for `organization_id` but received {organization_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return await self._put(
            path_template(
                "/api/v2/organizations/{organization_id}/users/{user_id}/access",
                organization_id=organization_id,
                user_id=user_id,
            ),
            body=await async_maybe_transform(
                {
                    "organization_role": organization_role,
                    "project_roles": project_roles,
                },
                user_set_access_params.UserSetAccessParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MemberAccess,
        )


class UsersResourceWithRawResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.set_access = to_raw_response_wrapper(
            users.set_access,
        )


class AsyncUsersResourceWithRawResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.set_access = async_to_raw_response_wrapper(
            users.set_access,
        )


class UsersResourceWithStreamingResponse:
    def __init__(self, users: UsersResource) -> None:
        self._users = users

        self.set_access = to_streamed_response_wrapper(
            users.set_access,
        )


class AsyncUsersResourceWithStreamingResponse:
    def __init__(self, users: AsyncUsersResource) -> None:
        self._users = users

        self.set_access = async_to_streamed_response_wrapper(
            users.set_access,
        )
