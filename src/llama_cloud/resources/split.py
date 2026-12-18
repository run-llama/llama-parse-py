# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import (
    split_get_params,
    split_list_params,
    split_cancel_params,
    split_create_params,
    split_delete_params,
    split_get_completion_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._polling import (
    DEFAULT_TIMEOUT,
    BackoffStrategy,
    poll_until_complete,
    long_poll_request_options,
    poll_until_complete_async,
)
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncPaginatedCursor, AsyncPaginatedCursor
from .._base_client import AsyncPaginator, make_request_options
from ..types.split_get_response import SplitGetResponse
from ..types.split_list_response import SplitListResponse
from ..types.split_cancel_response import SplitCancelResponse
from ..types.split_create_response import SplitCreateResponse
from ..types.split_get_completion_response import SplitGetCompletionResponse

__all__ = ["SplitResource", "AsyncSplitResource"]


class SplitResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SplitResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return SplitResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SplitResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return SplitResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        file_input: str,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[split_create_params.Configuration] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Optional[Iterable[split_create_params.WebhookConfiguration]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitCreateResponse:
        """
        Create a split job.

        ## Document input

        Set `file_input` to a file ID or a completed parse job ID (`pjb-...`). Supplying
        a parse job reuses its output instead of reading the document again.

        ## Page selection

        `configuration.target_pages` selects which pages of a supplied parse job to
        split (1-based; `1-50`, `1,3,5-7`). Pages are read in ascending document order,
        and each segment's `pages` are the parse job's own page numbers, so segments map
        straight back to the original document. Requires a parse job as `file_input`;
        passing it with a file ID returns 400.

        ## Parse settings

        `configuration.parse_tier` and `configuration.parse_config_id` control how the
        document is read before splitting; both are ignored when a parse job is
        supplied. A parse configuration restricted to a page subset (`target_pages` or
        `max_pages`) is rejected, since split results always number pages relative to
        the full document.

        The job runs asynchronously. Poll `GET /split/jobs/{split_job_id}` or register a
        webhook to monitor completion.

        Args:
          file_input: File ID or parse job ID

          configuration: Split configuration with categories and splitting strategy.

          configuration_id: Saved configuration ID

          transaction_id: Idempotency key scoped to the project. Reusing a key returns the original job;
              the new request body is ignored.

          webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

          webhook_configurations: Outbound webhook endpoints to notify on job status changes

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/split/jobs",
            body=maybe_transform(
                {
                    "file_input": file_input,
                    "configuration": configuration,
                    "configuration_id": configuration_id,
                    "transaction_id": transaction_id,
                    "webhook_configuration_ids": webhook_configuration_ids,
                    "webhook_configurations": webhook_configurations,
                },
                split_create_params.SplitCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_create_params.SplitCreateParams,
                ),
            ),
            cast_to=SplitCreateResponse,
        )

    def wait_for_completion(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        polling_interval: float = 1.0,
        max_interval: float = 5.0,
        timeout: float = DEFAULT_TIMEOUT,
        backoff: BackoffStrategy = "linear",
        verbose: bool = False,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
    ) -> SplitGetResponse:
        """
        Wait for a split job to complete by polling until it reaches a terminal state.

        Args:
            split_job_id: The ID of the split job to wait for

            organization_id: Optional organization ID

            project_id: Optional project ID

            polling_interval: Initial polling interval in seconds (default: 1.0)

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0)

            timeout: Maximum time to wait in seconds (default: 2 hours)

            backoff: Backoff strategy: "constant", "linear" (default), or "exponential"

            verbose: Print progress indicators every 10 polls (default: False)

            extra_headers: Send extra headers

            extra_query: Add additional query parameters to the request

            extra_body: Add additional JSON properties to the request

        Returns:
            The completed split job

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import LlamaCloud

            client = LlamaCloud(api_key="...")

            job = client.split.create(file_input="dfl-...", configuration_id="cfg-...")
            completed_job = client.split.wait_for_completion(job.id, verbose=True)
            print(completed_job.result)
            ```
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")

        def get_status() -> SplitGetResponse:
            return self.get(
                split_job_id,
                organization_id=organization_id,
                project_id=project_id,
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
            )

        def long_poll(hold: float) -> SplitGetResponse:
            return self._get(
                path_template("/api/v1/split/jobs/{split_job_id}/completion", split_job_id=split_job_id),
                options=long_poll_request_options(
                    hold,
                    query=maybe_transform(
                        {"organization_id": organization_id, "project_id": project_id},
                        split_get_params.SplitGetParams,
                    ),
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                ),
                cast_to=SplitGetResponse,
            )

        def is_complete(job: SplitGetResponse) -> bool:
            return job.status == "completed"

        def is_error(job: SplitGetResponse) -> bool:
            return job.status in ("failed", "cancelled")

        def get_error_message(job: SplitGetResponse) -> str:
            error_parts = [f"Job {split_job_id} failed with status: {job.status}"]
            if job.error_message:
                error_parts.append(f"Error: {job.error_message}")
            return " | ".join(error_parts)

        return poll_until_complete(
            get_status_fn=get_status,
            is_complete_fn=is_complete,
            is_error_fn=is_error,
            get_error_message_fn=get_error_message,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            long_poll_fn=long_poll,
        )

    def run(
        self,
        *,
        file_input: str,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[split_create_params.Configuration] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Optional[Iterable[split_create_params.WebhookConfiguration]] | Omit = omit,
        # Polling parameters
        polling_interval: float = 1.0,
        max_interval: float = 5.0,
        polling_timeout: float = DEFAULT_TIMEOUT,
        backoff: BackoffStrategy = "linear",
        verbose: bool = False,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitGetResponse:
        """
        Create a split job, wait for it to complete, and return the result.

        This is a convenience method that combines create() and wait_for_completion()
        into a single call for the most common end-to-end workflow.

        Args:
            file_input: File ID or parse job ID (`pjb-...`) to split.

            configuration: Inline split configuration with categories and splitting strategy.

            configuration_id: Saved split configuration ID (mutually exclusive with configuration).

            transaction_id: Idempotency key scoped to the project.

            webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

            webhook_configurations: Outbound webhook endpoints to notify on job status changes.

            polling_interval: Initial polling interval in seconds (default: 1.0).

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0).

            polling_timeout: Maximum time to wait in seconds (default: 2 hours).

            backoff: Backoff strategy: "constant", "linear" (default), or "exponential".

            verbose: Print progress indicators every 10 polls (default: False).

        Example:
            ```python
            result = client.split.run(
                file_input="dfl-aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
                configuration={"categories": [{"name": "invoice", "description": "..."}]},
                verbose=True,
            )
            print(result.result)
            ```
        """
        job = self.create(
            file_input=file_input,
            organization_id=organization_id,
            project_id=project_id,
            configuration=configuration,
            configuration_id=configuration_id,
            transaction_id=transaction_id,
            webhook_configuration_ids=webhook_configuration_ids,
            webhook_configurations=webhook_configurations,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )

        return self.wait_for_completion(
            job.id,
            organization_id=organization_id,
            project_id=project_id,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=polling_timeout,
            backoff=backoff,
            verbose=verbose,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )

    def list(
        self,
        *,
        created_at_on_or_after: Union[str, datetime, None] | Omit = omit,
        created_at_on_or_before: Union[str, datetime, None] | Omit = omit,
        job_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        status: Optional[Literal["cancelled", "completed", "failed", "pending", "processing"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPaginatedCursor[SplitListResponse]:
        """
        List document split jobs.

        Args:
          created_at_on_or_after: Include items created at or after this timestamp (inclusive)

          created_at_on_or_before: Include items created at or before this timestamp (inclusive)

          job_ids: Filter by specific job IDs

          status: Filter by job status (pending, processing, completed, failed, cancelled)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/split/jobs",
            page=SyncPaginatedCursor[SplitListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "created_at_on_or_after": created_at_on_or_after,
                        "created_at_on_or_before": created_at_on_or_before,
                        "job_ids": job_ids,
                        "organization_id": organization_id,
                        "page_size": page_size,
                        "page_token": page_token,
                        "project_id": project_id,
                        "status": status,
                    },
                    split_list_params.SplitListParams,
                ),
            ),
            model=SplitListResponse,
        )

    def delete(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """Delete a split job and its results.

        A job that is not in a terminal state is
        refused with 409; cancel it first.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return self._delete(
            path_template("/api/v1/split/jobs/{split_job_id}", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_delete_params.SplitDeleteParams,
                ),
            ),
            cast_to=object,
        )

    def cancel(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitCancelResponse:
        """
        Cancel a running split job.

        Requests cancellation; the job transitions to CANCELLED asynchronously once
        processing stops. Returns the job, which may still be in its current
        non-terminal state. Jobs already in a terminal state (COMPLETED, FAILED,
        CANCELLED) cannot be cancelled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return self._post(
            path_template("/api/v1/split/jobs/{split_job_id}/cancel", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_cancel_params.SplitCancelParams,
                ),
            ),
            cast_to=SplitCancelResponse,
        )

    def get(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitGetResponse:
        """
        Get a document split job.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return self._get(
            path_template("/api/v1/split/jobs/{split_job_id}", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_get_params.SplitGetParams,
                ),
            ),
            cast_to=SplitGetResponse,
        )

    def get_completion(
        self,
        split_job_id: str,
        *,
        condition: Literal["processing", "terminal"] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        timeout_seconds: Optional[float] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitGetCompletionResponse:
        """
        Get a split job once it reaches a status (long-polling).

        The request stays open until the job reaches `condition` or `timeout_seconds`
        passes, then returns the job as `GET /split/jobs/{split_job_id}` does.
        `terminal` (the default) waits for completed, failed or cancelled; `processing`
        returns once the job has started or finished.

        The `X-Wait-Outcome` header says why the request ended: `met` when the job
        reached the condition, `timeout` when the wait ended before the job got there
        (send the request again to keep waiting), and `skipped` when the server answered
        without waiting (pause a second or two before asking again).

        Args:
          condition: How far along the job must be for the request to answer.

          timeout_seconds: Longest time to hold the request, in seconds. The server may answer sooner.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return self._get(
            path_template("/api/v1/split/jobs/{split_job_id}/completion", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "condition": condition,
                        "organization_id": organization_id,
                        "project_id": project_id,
                        "timeout_seconds": timeout_seconds,
                    },
                    split_get_completion_params.SplitGetCompletionParams,
                ),
            ),
            cast_to=SplitGetCompletionResponse,
        )


class AsyncSplitResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSplitResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return AsyncSplitResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSplitResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return AsyncSplitResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        file_input: str,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[split_create_params.Configuration] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Optional[Iterable[split_create_params.WebhookConfiguration]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitCreateResponse:
        """
        Create a split job.

        ## Document input

        Set `file_input` to a file ID or a completed parse job ID (`pjb-...`). Supplying
        a parse job reuses its output instead of reading the document again.

        ## Page selection

        `configuration.target_pages` selects which pages of a supplied parse job to
        split (1-based; `1-50`, `1,3,5-7`). Pages are read in ascending document order,
        and each segment's `pages` are the parse job's own page numbers, so segments map
        straight back to the original document. Requires a parse job as `file_input`;
        passing it with a file ID returns 400.

        ## Parse settings

        `configuration.parse_tier` and `configuration.parse_config_id` control how the
        document is read before splitting; both are ignored when a parse job is
        supplied. A parse configuration restricted to a page subset (`target_pages` or
        `max_pages`) is rejected, since split results always number pages relative to
        the full document.

        The job runs asynchronously. Poll `GET /split/jobs/{split_job_id}` or register a
        webhook to monitor completion.

        Args:
          file_input: File ID or parse job ID

          configuration: Split configuration with categories and splitting strategy.

          configuration_id: Saved configuration ID

          transaction_id: Idempotency key scoped to the project. Reusing a key returns the original job;
              the new request body is ignored.

          webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

          webhook_configurations: Outbound webhook endpoints to notify on job status changes

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/split/jobs",
            body=await async_maybe_transform(
                {
                    "file_input": file_input,
                    "configuration": configuration,
                    "configuration_id": configuration_id,
                    "transaction_id": transaction_id,
                    "webhook_configuration_ids": webhook_configuration_ids,
                    "webhook_configurations": webhook_configurations,
                },
                split_create_params.SplitCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_create_params.SplitCreateParams,
                ),
            ),
            cast_to=SplitCreateResponse,
        )

    async def wait_for_completion(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        polling_interval: float = 1.0,
        max_interval: float = 5.0,
        timeout: float = DEFAULT_TIMEOUT,
        backoff: BackoffStrategy = "linear",
        verbose: bool = False,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
    ) -> SplitGetResponse:
        """
        Wait for a split job to complete by polling until it reaches a terminal state.

        Args:
            split_job_id: The ID of the split job to wait for

            organization_id: Optional organization ID

            project_id: Optional project ID

            polling_interval: Initial polling interval in seconds (default: 1.0)

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0)

            timeout: Maximum time to wait in seconds (default: 2 hours)

            backoff: Backoff strategy: "constant", "linear" (default), or "exponential"

            verbose: Print progress indicators every 10 polls (default: False)

            extra_headers: Send extra headers

            extra_query: Add additional query parameters to the request

            extra_body: Add additional JSON properties to the request

        Returns:
            The completed split job

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import AsyncLlamaCloud

            client = AsyncLlamaCloud(api_key="...")

            job = await client.split.create(file_input="dfl-...", configuration_id="cfg-...")
            completed_job = await client.split.wait_for_completion(job.id, verbose=True)
            print(completed_job.result)
            ```
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")

        async def get_status() -> SplitGetResponse:
            return await self.get(
                split_job_id,
                organization_id=organization_id,
                project_id=project_id,
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
            )

        async def long_poll(hold: float) -> SplitGetResponse:
            return await self._get(
                path_template("/api/v1/split/jobs/{split_job_id}/completion", split_job_id=split_job_id),
                options=long_poll_request_options(
                    hold,
                    query=await async_maybe_transform(
                        {"organization_id": organization_id, "project_id": project_id},
                        split_get_params.SplitGetParams,
                    ),
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                ),
                cast_to=SplitGetResponse,
            )

        def is_complete(job: SplitGetResponse) -> bool:
            return job.status == "completed"

        def is_error(job: SplitGetResponse) -> bool:
            return job.status in ("failed", "cancelled")

        def get_error_message(job: SplitGetResponse) -> str:
            error_parts = [f"Job {split_job_id} failed with status: {job.status}"]
            if job.error_message:
                error_parts.append(f"Error: {job.error_message}")
            return " | ".join(error_parts)

        return await poll_until_complete_async(
            get_status_fn=get_status,
            is_complete_fn=is_complete,
            is_error_fn=is_error,
            get_error_message_fn=get_error_message,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            long_poll_fn=long_poll,
        )

    async def run(
        self,
        *,
        file_input: str,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[split_create_params.Configuration] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Optional[Iterable[split_create_params.WebhookConfiguration]] | Omit = omit,
        # Polling parameters
        polling_interval: float = 1.0,
        max_interval: float = 5.0,
        polling_timeout: float = DEFAULT_TIMEOUT,
        backoff: BackoffStrategy = "linear",
        verbose: bool = False,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitGetResponse:
        """
        Create a split job, wait for it to complete, and return the result.

        This is a convenience method that combines create() and wait_for_completion()
        into a single call for the most common end-to-end workflow.

        Args:
            file_input: File ID or parse job ID (`pjb-...`) to split.

            configuration: Inline split configuration with categories and splitting strategy.

            configuration_id: Saved split configuration ID (mutually exclusive with configuration).

            transaction_id: Idempotency key scoped to the project.

            webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

            webhook_configurations: Outbound webhook endpoints to notify on job status changes.

            polling_interval: Initial polling interval in seconds (default: 1.0).

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0).

            polling_timeout: Maximum time to wait in seconds (default: 2 hours).

            backoff: Backoff strategy: "constant", "linear" (default), or "exponential".

            verbose: Print progress indicators every 10 polls (default: False).

        Example:
            ```python
            result = await client.split.run(
                file_input="dfl-aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
                configuration={"categories": [{"name": "invoice", "description": "..."}]},
                verbose=True,
            )
            print(result.result)
            ```
        """
        job = await self.create(
            file_input=file_input,
            organization_id=organization_id,
            project_id=project_id,
            configuration=configuration,
            configuration_id=configuration_id,
            transaction_id=transaction_id,
            webhook_configuration_ids=webhook_configuration_ids,
            webhook_configurations=webhook_configurations,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
            timeout=timeout,
        )

        return await self.wait_for_completion(
            job.id,
            organization_id=organization_id,
            project_id=project_id,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=polling_timeout,
            backoff=backoff,
            verbose=verbose,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )

    def list(
        self,
        *,
        created_at_on_or_after: Union[str, datetime, None] | Omit = omit,
        created_at_on_or_before: Union[str, datetime, None] | Omit = omit,
        job_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        status: Optional[Literal["cancelled", "completed", "failed", "pending", "processing"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[SplitListResponse, AsyncPaginatedCursor[SplitListResponse]]:
        """
        List document split jobs.

        Args:
          created_at_on_or_after: Include items created at or after this timestamp (inclusive)

          created_at_on_or_before: Include items created at or before this timestamp (inclusive)

          job_ids: Filter by specific job IDs

          status: Filter by job status (pending, processing, completed, failed, cancelled)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v1/split/jobs",
            page=AsyncPaginatedCursor[SplitListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "created_at_on_or_after": created_at_on_or_after,
                        "created_at_on_or_before": created_at_on_or_before,
                        "job_ids": job_ids,
                        "organization_id": organization_id,
                        "page_size": page_size,
                        "page_token": page_token,
                        "project_id": project_id,
                        "status": status,
                    },
                    split_list_params.SplitListParams,
                ),
            ),
            model=SplitListResponse,
        )

    async def delete(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> object:
        """Delete a split job and its results.

        A job that is not in a terminal state is
        refused with 409; cancel it first.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return await self._delete(
            path_template("/api/v1/split/jobs/{split_job_id}", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_delete_params.SplitDeleteParams,
                ),
            ),
            cast_to=object,
        )

    async def cancel(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitCancelResponse:
        """
        Cancel a running split job.

        Requests cancellation; the job transitions to CANCELLED asynchronously once
        processing stops. Returns the job, which may still be in its current
        non-terminal state. Jobs already in a terminal state (COMPLETED, FAILED,
        CANCELLED) cannot be cancelled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return await self._post(
            path_template("/api/v1/split/jobs/{split_job_id}/cancel", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_cancel_params.SplitCancelParams,
                ),
            ),
            cast_to=SplitCancelResponse,
        )

    async def get(
        self,
        split_job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitGetResponse:
        """
        Get a document split job.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return await self._get(
            path_template("/api/v1/split/jobs/{split_job_id}", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    split_get_params.SplitGetParams,
                ),
            ),
            cast_to=SplitGetResponse,
        )

    async def get_completion(
        self,
        split_job_id: str,
        *,
        condition: Literal["processing", "terminal"] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        timeout_seconds: Optional[float] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SplitGetCompletionResponse:
        """
        Get a split job once it reaches a status (long-polling).

        The request stays open until the job reaches `condition` or `timeout_seconds`
        passes, then returns the job as `GET /split/jobs/{split_job_id}` does.
        `terminal` (the default) waits for completed, failed or cancelled; `processing`
        returns once the job has started or finished.

        The `X-Wait-Outcome` header says why the request ended: `met` when the job
        reached the condition, `timeout` when the wait ended before the job got there
        (send the request again to keep waiting), and `skipped` when the server answered
        without waiting (pause a second or two before asking again).

        Args:
          condition: How far along the job must be for the request to answer.

          timeout_seconds: Longest time to hold the request, in seconds. The server may answer sooner.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not split_job_id:
            raise ValueError(f"Expected a non-empty value for `split_job_id` but received {split_job_id!r}")
        return await self._get(
            path_template("/api/v1/split/jobs/{split_job_id}/completion", split_job_id=split_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "condition": condition,
                        "organization_id": organization_id,
                        "project_id": project_id,
                        "timeout_seconds": timeout_seconds,
                    },
                    split_get_completion_params.SplitGetCompletionParams,
                ),
            ),
            cast_to=SplitGetCompletionResponse,
        )


class SplitResourceWithRawResponse:
    def __init__(self, split: SplitResource) -> None:
        self._split = split

        self.create = to_raw_response_wrapper(
            split.create,
        )
        self.list = to_raw_response_wrapper(
            split.list,
        )
        self.delete = to_raw_response_wrapper(
            split.delete,
        )
        self.cancel = to_raw_response_wrapper(
            split.cancel,
        )
        self.get = to_raw_response_wrapper(
            split.get,
        )
        self.get_completion = to_raw_response_wrapper(
            split.get_completion,
        )


class AsyncSplitResourceWithRawResponse:
    def __init__(self, split: AsyncSplitResource) -> None:
        self._split = split

        self.create = async_to_raw_response_wrapper(
            split.create,
        )
        self.list = async_to_raw_response_wrapper(
            split.list,
        )
        self.delete = async_to_raw_response_wrapper(
            split.delete,
        )
        self.cancel = async_to_raw_response_wrapper(
            split.cancel,
        )
        self.get = async_to_raw_response_wrapper(
            split.get,
        )
        self.get_completion = async_to_raw_response_wrapper(
            split.get_completion,
        )


class SplitResourceWithStreamingResponse:
    def __init__(self, split: SplitResource) -> None:
        self._split = split

        self.create = to_streamed_response_wrapper(
            split.create,
        )
        self.list = to_streamed_response_wrapper(
            split.list,
        )
        self.delete = to_streamed_response_wrapper(
            split.delete,
        )
        self.cancel = to_streamed_response_wrapper(
            split.cancel,
        )
        self.get = to_streamed_response_wrapper(
            split.get,
        )
        self.get_completion = to_streamed_response_wrapper(
            split.get_completion,
        )


class AsyncSplitResourceWithStreamingResponse:
    def __init__(self, split: AsyncSplitResource) -> None:
        self._split = split

        self.create = async_to_streamed_response_wrapper(
            split.create,
        )
        self.list = async_to_streamed_response_wrapper(
            split.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            split.delete,
        )
        self.cancel = async_to_streamed_response_wrapper(
            split.cancel,
        )
        self.get = async_to_streamed_response_wrapper(
            split.get,
        )
        self.get_completion = async_to_streamed_response_wrapper(
            split.get_completion,
        )
