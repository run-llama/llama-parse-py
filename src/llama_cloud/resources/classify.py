# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import (
    classify_get_params,
    classify_list_params,
    classify_cancel_params,
    classify_create_params,
    classify_delete_params,
    classify_get_completion_params,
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
from ..types.classify_get_response import ClassifyGetResponse
from ..types.classify_list_response import ClassifyListResponse
from ..types.classify_cancel_response import ClassifyCancelResponse
from ..types.classify_create_response import ClassifyCreateResponse
from ..types.classify_delete_response import ClassifyDeleteResponse
from ..types.classify_configuration_param import ClassifyConfigurationParam
from ..types.classify_get_completion_response import ClassifyGetCompletionResponse

__all__ = ["ClassifyResource", "AsyncClassifyResource"]


class ClassifyResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ClassifyResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return ClassifyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ClassifyResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return ClassifyResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[ClassifyConfigurationParam] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        file_input: Optional[str] | Omit = omit,
        parse_job_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Optional[Iterable[classify_create_params.WebhookConfiguration]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyCreateResponse:
        """Create a classify job.

        Classifies a document against a set of rules.

        Set `file_input` to a file ID
        (`dfl-...`) or a completed parse job ID (`pjb-...`), and provide either inline
        `configuration` with rules or a `configuration_id` referencing a saved preset.

        Each rule has a `type` (the label to assign) and a `description` (natural
        language criteria). The classifier returns the best matching rule with a
        confidence score.

        The job runs asynchronously. Poll `GET /classify/{job_id}` to check status and
        retrieve results.

        Args:
          configuration: Configuration for a classify job.

          configuration_id: Saved configuration ID

          file_id: Deprecated: use file_input instead

          file_input: File ID or parse job ID to classify

          parse_job_id: Deprecated: use file_input instead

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
            "/api/v2/classify",
            body=maybe_transform(
                {
                    "configuration": configuration,
                    "configuration_id": configuration_id,
                    "file_id": file_id,
                    "file_input": file_input,
                    "parse_job_id": parse_job_id,
                    "transaction_id": transaction_id,
                    "webhook_configuration_ids": webhook_configuration_ids,
                    "webhook_configurations": webhook_configurations,
                },
                classify_create_params.ClassifyCreateParams,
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
                    classify_create_params.ClassifyCreateParams,
                ),
            ),
            cast_to=ClassifyCreateResponse,
        )

    def wait_for_completion(
        self,
        job_id: str,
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
    ) -> ClassifyGetResponse:
        """
        Wait for a classify job to complete by polling until it reaches a terminal state.

        Args:
            job_id: The ID of the classify job to wait for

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
            The completed classify job

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import LlamaCloud

            client = LlamaCloud(api_key="...")

            job = client.classify.create(file_input="file-abc123", configuration_id="cfg-...")
            completed_job = client.classify.wait_for_completion(job.id, verbose=True)
            print(completed_job.result)
            ```
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")

        def get_status() -> ClassifyGetResponse:
            return self.get(
                job_id,
                organization_id=organization_id,
                project_id=project_id,
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
            )

        def long_poll(hold: float) -> ClassifyGetResponse:
            return self._get(
                path_template("/api/v2/classify/{job_id}/completion", job_id=job_id),
                options=long_poll_request_options(
                    hold,
                    query=maybe_transform(
                        {"organization_id": organization_id, "project_id": project_id},
                        classify_get_params.ClassifyGetParams,
                    ),
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                ),
                cast_to=ClassifyGetResponse,
            )

        def is_complete(job: ClassifyGetResponse) -> bool:
            return job.status == "COMPLETED"

        def is_error(job: ClassifyGetResponse) -> bool:
            return job.status in ("FAILED", "CANCELLED")

        def get_error_message(job: ClassifyGetResponse) -> str:
            error_parts = [f"Job {job_id} failed with status: {job.status}"]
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
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[ClassifyConfigurationParam] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        file_input: Optional[str] | Omit = omit,
        parse_job_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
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
    ) -> ClassifyGetResponse:
        """
        Create a classify job, wait for it to complete, and return the result.

        This is a convenience method that combines create() and wait_for_completion()
        into a single call for the most common end-to-end workflow.

        Args:
            configuration: Inline classify configuration with rules.

            configuration_id: Saved classify configuration ID (mutually exclusive with configuration).

            file_input: File ID (`dfl-...`) or parse job ID (`pjb-...`) to classify.

            transaction_id: Idempotency key scoped to the project.

            polling_interval: Initial polling interval in seconds (default: 1.0).

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0).

            polling_timeout: Maximum time to wait in seconds (default: 2 hours).

            backoff: Backoff strategy: "constant", "linear" (default), or "exponential".

            verbose: Print progress indicators every 10 polls (default: False).

        Example:
            ```python
            result = client.classify.run(
                file_input="dfl-aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
                configuration={"rules": [{"type": "invoice", "description": "..."}]},
                verbose=True,
            )
            print(result.result)
            ```
        """
        job = self.create(
            organization_id=organization_id,
            project_id=project_id,
            configuration=configuration,
            configuration_id=configuration_id,
            file_id=file_id,
            file_input=file_input,
            parse_job_id=parse_job_id,
            transaction_id=transaction_id,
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
        configuration_id: Optional[str] | Omit = omit,
        created_at_on_or_after: Union[str, datetime, None] | Omit = omit,
        created_at_on_or_before: Union[str, datetime, None] | Omit = omit,
        job_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        status: Optional[Literal["CANCELLED", "COMPLETED", "FAILED", "PENDING", "RUNNING"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPaginatedCursor[ClassifyListResponse]:
        """
        List classify jobs with optional filtering and pagination.

        Filter by `status`, `configuration_id`, specific `job_ids`, or creation date
        range.

        Args:
          configuration_id: Filter by configuration ID

          created_at_on_or_after: Include items created at or after this timestamp (inclusive)

          created_at_on_or_before: Include items created at or before this timestamp (inclusive)

          job_ids: Filter by specific job IDs

          page_size: Number of items per page

          page_token: Token for pagination

          status: Filter by job status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v2/classify",
            page=SyncPaginatedCursor[ClassifyListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "configuration_id": configuration_id,
                        "created_at_on_or_after": created_at_on_or_after,
                        "created_at_on_or_before": created_at_on_or_before,
                        "job_ids": job_ids,
                        "organization_id": organization_id,
                        "page_size": page_size,
                        "page_token": page_token,
                        "project_id": project_id,
                        "status": status,
                    },
                    classify_list_params.ClassifyListParams,
                ),
            ),
            model=ClassifyListResponse,
        )

    def delete(
        self,
        job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyDeleteResponse:
        """
        Delete a classify job and its result.

        The job must be in a terminal state (COMPLETED, FAILED, CANCELLED). Cancel a job
        that is still running before deleting it.

        Returns the identifiers of the deleted job.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._delete(
            path_template("/api/v2/classify/{job_id}", job_id=job_id),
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
                    classify_delete_params.ClassifyDeleteParams,
                ),
            ),
            cast_to=ClassifyDeleteResponse,
        )

    def cancel(
        self,
        job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyCancelResponse:
        """Cancel a running classify job.

        Stops processing and marks the job as CANCELLED.

        Returns the updated job. Jobs
        already in a terminal state (COMPLETED, FAILED, CANCELLED) cannot be cancelled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._post(
            path_template("/api/v2/classify/{job_id}/cancel", job_id=job_id),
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
                    classify_cancel_params.ClassifyCancelParams,
                ),
            ),
            cast_to=ClassifyCancelResponse,
        )

    def get(
        self,
        job_id: str,
        *,
        expand: SequenceNotStr[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyGetResponse:
        """
        Get a classify job by ID.

        Returns the job status, configuration, and classify result when complete. The
        result includes the matched document type, confidence score, and reasoning. Use
        `expand=usage` for credits billed against the job.

        Args:
          expand: Additional fields to include: usage

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            path_template("/api/v2/classify/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "expand": expand,
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    classify_get_params.ClassifyGetParams,
                ),
            ),
            cast_to=ClassifyGetResponse,
        )

    def get_completion(
        self,
        job_id: str,
        *,
        condition: Literal["running", "terminal"] | Omit = omit,
        expand: SequenceNotStr[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        timeout_seconds: Optional[float] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyGetCompletionResponse:
        """
        Get a classify job once it reaches a status (long-polling).

        The request stays open until the job reaches `condition` or `timeout_seconds`
        passes, then returns the job as `GET /classify/{job_id}` does, `expand`
        included. `terminal` (the default) waits for COMPLETED, FAILED or CANCELLED;
        `running` returns once the job has started or finished.

        The `X-Wait-Outcome` header says why the request ended: `met` when the job
        reached the condition, `timeout` when the wait ended before the job got there
        (send the request again to keep waiting), and `skipped` when the server answered
        without waiting (pause a second or two before asking again).

        Args:
          condition: How far along the job must be for the request to answer.

          expand: Additional fields to include: usage

          timeout_seconds: Longest time to hold the request, in seconds. The server may answer sooner.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            path_template("/api/v2/classify/{job_id}/completion", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "condition": condition,
                        "expand": expand,
                        "organization_id": organization_id,
                        "project_id": project_id,
                        "timeout_seconds": timeout_seconds,
                    },
                    classify_get_completion_params.ClassifyGetCompletionParams,
                ),
            ),
            cast_to=ClassifyGetCompletionResponse,
        )


class AsyncClassifyResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClassifyResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return AsyncClassifyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClassifyResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return AsyncClassifyResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[ClassifyConfigurationParam] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        file_input: Optional[str] | Omit = omit,
        parse_job_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Optional[Iterable[classify_create_params.WebhookConfiguration]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyCreateResponse:
        """Create a classify job.

        Classifies a document against a set of rules.

        Set `file_input` to a file ID
        (`dfl-...`) or a completed parse job ID (`pjb-...`), and provide either inline
        `configuration` with rules or a `configuration_id` referencing a saved preset.

        Each rule has a `type` (the label to assign) and a `description` (natural
        language criteria). The classifier returns the best matching rule with a
        confidence score.

        The job runs asynchronously. Poll `GET /classify/{job_id}` to check status and
        retrieve results.

        Args:
          configuration: Configuration for a classify job.

          configuration_id: Saved configuration ID

          file_id: Deprecated: use file_input instead

          file_input: File ID or parse job ID to classify

          parse_job_id: Deprecated: use file_input instead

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
            "/api/v2/classify",
            body=await async_maybe_transform(
                {
                    "configuration": configuration,
                    "configuration_id": configuration_id,
                    "file_id": file_id,
                    "file_input": file_input,
                    "parse_job_id": parse_job_id,
                    "transaction_id": transaction_id,
                    "webhook_configuration_ids": webhook_configuration_ids,
                    "webhook_configurations": webhook_configurations,
                },
                classify_create_params.ClassifyCreateParams,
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
                    classify_create_params.ClassifyCreateParams,
                ),
            ),
            cast_to=ClassifyCreateResponse,
        )

    async def wait_for_completion(
        self,
        job_id: str,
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
    ) -> ClassifyGetResponse:
        """
        Wait for a classify job to complete by polling until it reaches a terminal state.

        Args:
            job_id: The ID of the classify job to wait for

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
            The completed classify job

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import AsyncLlamaCloud

            client = AsyncLlamaCloud(api_key="...")

            job = await client.classify.create(file_input="file-abc123", configuration_id="cfg-...")
            completed_job = await client.classify.wait_for_completion(job.id, verbose=True)
            print(completed_job.result)
            ```
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")

        async def get_status() -> ClassifyGetResponse:
            return await self.get(
                job_id,
                organization_id=organization_id,
                project_id=project_id,
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
            )

        async def long_poll(hold: float) -> ClassifyGetResponse:
            return await self._get(
                path_template("/api/v2/classify/{job_id}/completion", job_id=job_id),
                options=long_poll_request_options(
                    hold,
                    query=await async_maybe_transform(
                        {"organization_id": organization_id, "project_id": project_id},
                        classify_get_params.ClassifyGetParams,
                    ),
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                ),
                cast_to=ClassifyGetResponse,
            )

        def is_complete(job: ClassifyGetResponse) -> bool:
            return job.status == "COMPLETED"

        def is_error(job: ClassifyGetResponse) -> bool:
            return job.status in ("FAILED", "CANCELLED")

        def get_error_message(job: ClassifyGetResponse) -> str:
            error_parts = [f"Job {job_id} failed with status: {job.status}"]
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
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        configuration: Optional[ClassifyConfigurationParam] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        file_input: Optional[str] | Omit = omit,
        parse_job_id: Optional[str] | Omit = omit,
        transaction_id: Optional[str] | Omit = omit,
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
    ) -> ClassifyGetResponse:
        """
        Create a classify job, wait for it to complete, and return the result.

        This is a convenience method that combines create() and wait_for_completion()
        into a single call for the most common end-to-end workflow.

        Args:
            configuration: Inline classify configuration with rules.

            configuration_id: Saved classify configuration ID (mutually exclusive with configuration).

            file_input: File ID (`dfl-...`) or parse job ID (`pjb-...`) to classify.

            transaction_id: Idempotency key scoped to the project.

            polling_interval: Initial polling interval in seconds (default: 1.0).

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0).

            polling_timeout: Maximum time to wait in seconds (default: 2 hours).

            backoff: Backoff strategy: "constant", "linear" (default), or "exponential".

            verbose: Print progress indicators every 10 polls (default: False).

        Example:
            ```python
            result = await client.classify.run(
                file_input="dfl-aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
                configuration={"rules": [{"type": "invoice", "description": "..."}]},
                verbose=True,
            )
            print(result.result)
            ```
        """
        job = await self.create(
            organization_id=organization_id,
            project_id=project_id,
            configuration=configuration,
            configuration_id=configuration_id,
            file_id=file_id,
            file_input=file_input,
            parse_job_id=parse_job_id,
            transaction_id=transaction_id,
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
        configuration_id: Optional[str] | Omit = omit,
        created_at_on_or_after: Union[str, datetime, None] | Omit = omit,
        created_at_on_or_before: Union[str, datetime, None] | Omit = omit,
        job_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        page_size: Optional[int] | Omit = omit,
        page_token: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        status: Optional[Literal["CANCELLED", "COMPLETED", "FAILED", "PENDING", "RUNNING"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ClassifyListResponse, AsyncPaginatedCursor[ClassifyListResponse]]:
        """
        List classify jobs with optional filtering and pagination.

        Filter by `status`, `configuration_id`, specific `job_ids`, or creation date
        range.

        Args:
          configuration_id: Filter by configuration ID

          created_at_on_or_after: Include items created at or after this timestamp (inclusive)

          created_at_on_or_before: Include items created at or before this timestamp (inclusive)

          job_ids: Filter by specific job IDs

          page_size: Number of items per page

          page_token: Token for pagination

          status: Filter by job status

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v2/classify",
            page=AsyncPaginatedCursor[ClassifyListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "configuration_id": configuration_id,
                        "created_at_on_or_after": created_at_on_or_after,
                        "created_at_on_or_before": created_at_on_or_before,
                        "job_ids": job_ids,
                        "organization_id": organization_id,
                        "page_size": page_size,
                        "page_token": page_token,
                        "project_id": project_id,
                        "status": status,
                    },
                    classify_list_params.ClassifyListParams,
                ),
            ),
            model=ClassifyListResponse,
        )

    async def delete(
        self,
        job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyDeleteResponse:
        """
        Delete a classify job and its result.

        The job must be in a terminal state (COMPLETED, FAILED, CANCELLED). Cancel a job
        that is still running before deleting it.

        Returns the identifiers of the deleted job.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._delete(
            path_template("/api/v2/classify/{job_id}", job_id=job_id),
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
                    classify_delete_params.ClassifyDeleteParams,
                ),
            ),
            cast_to=ClassifyDeleteResponse,
        )

    async def cancel(
        self,
        job_id: str,
        *,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyCancelResponse:
        """Cancel a running classify job.

        Stops processing and marks the job as CANCELLED.

        Returns the updated job. Jobs
        already in a terminal state (COMPLETED, FAILED, CANCELLED) cannot be cancelled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._post(
            path_template("/api/v2/classify/{job_id}/cancel", job_id=job_id),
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
                    classify_cancel_params.ClassifyCancelParams,
                ),
            ),
            cast_to=ClassifyCancelResponse,
        )

    async def get(
        self,
        job_id: str,
        *,
        expand: SequenceNotStr[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyGetResponse:
        """
        Get a classify job by ID.

        Returns the job status, configuration, and classify result when complete. The
        result includes the matched document type, confidence score, and reasoning. Use
        `expand=usage` for credits billed against the job.

        Args:
          expand: Additional fields to include: usage

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            path_template("/api/v2/classify/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "expand": expand,
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    classify_get_params.ClassifyGetParams,
                ),
            ),
            cast_to=ClassifyGetResponse,
        )

    async def get_completion(
        self,
        job_id: str,
        *,
        condition: Literal["running", "terminal"] | Omit = omit,
        expand: SequenceNotStr[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        timeout_seconds: Optional[float] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ClassifyGetCompletionResponse:
        """
        Get a classify job once it reaches a status (long-polling).

        The request stays open until the job reaches `condition` or `timeout_seconds`
        passes, then returns the job as `GET /classify/{job_id}` does, `expand`
        included. `terminal` (the default) waits for COMPLETED, FAILED or CANCELLED;
        `running` returns once the job has started or finished.

        The `X-Wait-Outcome` header says why the request ended: `met` when the job
        reached the condition, `timeout` when the wait ended before the job got there
        (send the request again to keep waiting), and `skipped` when the server answered
        without waiting (pause a second or two before asking again).

        Args:
          condition: How far along the job must be for the request to answer.

          expand: Additional fields to include: usage

          timeout_seconds: Longest time to hold the request, in seconds. The server may answer sooner.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            path_template("/api/v2/classify/{job_id}/completion", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "condition": condition,
                        "expand": expand,
                        "organization_id": organization_id,
                        "project_id": project_id,
                        "timeout_seconds": timeout_seconds,
                    },
                    classify_get_completion_params.ClassifyGetCompletionParams,
                ),
            ),
            cast_to=ClassifyGetCompletionResponse,
        )


class ClassifyResourceWithRawResponse:
    def __init__(self, classify: ClassifyResource) -> None:
        self._classify = classify

        self.create = to_raw_response_wrapper(
            classify.create,
        )
        self.list = to_raw_response_wrapper(
            classify.list,
        )
        self.delete = to_raw_response_wrapper(
            classify.delete,
        )
        self.cancel = to_raw_response_wrapper(
            classify.cancel,
        )
        self.get = to_raw_response_wrapper(
            classify.get,
        )
        self.get_completion = to_raw_response_wrapper(
            classify.get_completion,
        )


class AsyncClassifyResourceWithRawResponse:
    def __init__(self, classify: AsyncClassifyResource) -> None:
        self._classify = classify

        self.create = async_to_raw_response_wrapper(
            classify.create,
        )
        self.list = async_to_raw_response_wrapper(
            classify.list,
        )
        self.delete = async_to_raw_response_wrapper(
            classify.delete,
        )
        self.cancel = async_to_raw_response_wrapper(
            classify.cancel,
        )
        self.get = async_to_raw_response_wrapper(
            classify.get,
        )
        self.get_completion = async_to_raw_response_wrapper(
            classify.get_completion,
        )


class ClassifyResourceWithStreamingResponse:
    def __init__(self, classify: ClassifyResource) -> None:
        self._classify = classify

        self.create = to_streamed_response_wrapper(
            classify.create,
        )
        self.list = to_streamed_response_wrapper(
            classify.list,
        )
        self.delete = to_streamed_response_wrapper(
            classify.delete,
        )
        self.cancel = to_streamed_response_wrapper(
            classify.cancel,
        )
        self.get = to_streamed_response_wrapper(
            classify.get,
        )
        self.get_completion = to_streamed_response_wrapper(
            classify.get_completion,
        )


class AsyncClassifyResourceWithStreamingResponse:
    def __init__(self, classify: AsyncClassifyResource) -> None:
        self._classify = classify

        self.create = async_to_streamed_response_wrapper(
            classify.create,
        )
        self.list = async_to_streamed_response_wrapper(
            classify.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            classify.delete,
        )
        self.cancel = async_to_streamed_response_wrapper(
            classify.cancel,
        )
        self.get = async_to_streamed_response_wrapper(
            classify.get,
        )
        self.get_completion = async_to_streamed_response_wrapper(
            classify.get_completion,
        )
