# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import json
from typing import Dict, Union, Iterable, Optional, cast
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import (
    parsing_get_params,
    parsing_list_params,
    parsing_cancel_params,
    parsing_create_params,
    parsing_delete_params,
    parsing_get_completion_params,
)
from .._files import to_httpx_files, async_to_httpx_files
from .._types import Body, Omit, Query, Headers, NotGiven, FileTypes, SequenceNotStr, omit, not_given
from .._utils import transform, path_template, async_transform, maybe_transform, async_maybe_transform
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
from ..types.parsing_get_response import ParsingGetResponse
from ..types.parsing_list_response import ParsingListResponse
from ..types.parsing_cancel_response import ParsingCancelResponse
from ..types.parsing_create_response import ParsingCreateResponse
from ..types.parsing_delete_response import ParsingDeleteResponse
from ..types.parsing_upload_file_params import ParsingUploadFileParams
from ..types.parsing_list_versions_response import ParsingListVersionsResponse
from ..types.parsing_get_completion_response import ParsingGetCompletionResponse

__all__ = ["ParsingResource", "AsyncParsingResource"]

# The fields create() sends in the upload configuration: every create field except the two that
# go in the query string. Read from the generated params, so a field the API adds is included.
_UPLOAD_CONFIGURATION_FIELDS = (
    parsing_create_params.ParsingCreateParams.__required_keys__
    | parsing_create_params.ParsingCreateParams.__optional_keys__
) - {"organization_id", "project_id"}


def _job_of(response: ParsingGetResponse) -> ParsingCreateResponse:
    """The job part of a parse result, as `create()` returns it."""
    return ParsingCreateResponse(
        id=response.job.id,
        project_id=response.job.project_id,
        status=response.job.status,
        created_at=response.job.created_at,
        error_message=response.job.error_message,
        updated_at=response.job.updated_at,
    )


def _is_complete(response: ParsingGetResponse) -> bool:
    return response.job.status == "COMPLETED"


def _is_error(response: ParsingGetResponse) -> bool:
    return response.job.status in ("FAILED", "CANCELLED")


def _error_message(response: ParsingGetResponse) -> str:
    error_parts = [f"Job {response.job.id} failed with status: {response.job.status}"]
    if response.job.error_message:
        error_parts.append(f"Error: {response.job.error_message}")
    return " | ".join(error_parts)


class ParsingResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ParsingResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return ParsingResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ParsingResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return ParsingResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        tier: Union[Literal["fast", "cost_effective", "agentic", "agentic_plus"], str],
        version: Union[Literal["latest", "2026-12-15", "2026-12-14", "2026-11-30"], str],
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        agentic_options: Optional[parsing_create_params.AgenticOptions] | Omit = omit,
        client_name: Optional[str] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        crop_box: parsing_create_params.CropBox | Omit = omit,
        disable_cache: Optional[bool] | Omit = omit,
        fast_options: Optional[object] | Omit = omit,
        upload_file: Optional[FileTypes] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        http_proxy: Optional[str] | Omit = omit,
        input_options: parsing_create_params.InputOptions | Omit = omit,
        output_options: parsing_create_params.OutputOptions | Omit = omit,
        page_ranges: parsing_create_params.PageRanges | Omit = omit,
        processing_control: parsing_create_params.ProcessingControl | Omit = omit,
        processing_options: parsing_create_params.ProcessingOptions | Omit = omit,
        source_url: Optional[str] | Omit = omit,
        user_metadata: Optional[Dict[str, str]] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Iterable[parsing_create_params.WebhookConfiguration] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingCreateResponse:
        """
        Parse a file by file ID, URL, or direct file upload.

        Provide either `file_id` (a previously uploaded file) or `source_url` (a
        publicly accessible URL). Configure parsing with options like `tier`,
        `target_pages`, and `lang`.

        ## Tiers

        - `fast` — rule-based, cheapest, no AI
        - `cost_effective` — balanced speed and quality
        - `agentic` — full AI-powered parsing
        - `agentic_plus` — premium AI with specialized features

        The job runs asynchronously. Poll `GET /parse/{job_id}` with `expand=text` or
        `expand=markdown` to retrieve results.

        Args:
          tier: Parsing tier: 'fast' (rule-based, cheapest), 'cost_effective' (balanced),
              'agentic' (AI-powered with custom prompts), or 'agentic_plus' (premium AI with
              highest accuracy)

          version: Version for the selected tier. Use `latest`, or pin one of that tier's dated
              versions.

              Current `latest` by tier:

              - `fast`: `2026-11-30`
              - `cost_effective`: `2026-12-15`
              - `agentic`: `2026-12-15`
              - `agentic_plus`: `2026-12-14`

              Full list: `GET /api/v2/parse/versions`.

          agentic_options: Options for AI-powered parsing tiers (cost_effective, agentic, agentic_plus).

              These options customize how the AI processes and interprets document content.
              Only applicable when using non-fast tiers.

          client_name: Identifier for the client/application making the request. Used for analytics and
              debugging. Example: 'my-app-v2'

          configuration_id: ID of a saved parse configuration. When set, `tier` and `version` default to the
              saved configuration's values — omit them or pass `'configured'`.

          crop_box: Crop boundaries to process only a portion of each page. Values are ratios 0-1
              from page edges

          disable_cache: Bypass result caching and force re-parsing. Use when document content may have
              changed or you need fresh results

          upload_file: File to upload and parse (uses multipart/form-data upload endpoint)

          fast_options: Options for fast tier parsing (rule-based, no AI).

              Fast tier uses deterministic algorithms for text extraction without AI
              enhancement. It's the fastest and most cost-effective option, best suited for
              simple documents with standard layouts. Currently has no configurable options
              but reserved for future expansion.

          file_id: ID of an existing file in the project to parse. Mutually exclusive with
              source_url

          http_proxy: HTTP/HTTPS proxy for fetching source_url. Ignored if using file_id

          input_options: Format-specific options (HTML, PDF, spreadsheet, presentation). Applied based on
              detected input file type

          output_options: Output formatting options for markdown, text, and extracted images

          page_ranges: Page selection: limit total pages or specify exact pages to process

          processing_control: Job execution controls including timeouts and failure thresholds

          processing_options: Document processing options including OCR, table extraction, and chart parsing

          source_url: Public URL of the document to parse. Mutually exclusive with file_id

          user_metadata: Arbitrary key/value tags to attach to this job. Returned when retrieving the
              job. Not searchable. Limits apply to the number of entries and the length of
              keys and values; oversized metadata is rejected.

          webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

          webhook_configurations: Webhook endpoints for job notifications. Maximum 10 total, including
              webhook_configuration_ids.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        # If file is provided, use multipart upload endpoint
        if upload_file is not omit and upload_file is not None:
            # Every given create field goes in the configuration, as the TypeScript SDK sends it.
            # The upload endpoint answers a field it doesn't take (such as file_id) with a 422.
            arguments = locals()
            transformed = transform(
                {key: arguments.get(key, omit) for key in _UPLOAD_CONFIGURATION_FIELDS},
                parsing_create_params.ParsingCreateParams,
            )
            configuration = {key: value for key, value in transformed.items() if value is not None}

            # Convert file for upload
            httpx_files = to_httpx_files({"file": cast(FileTypes, upload_file)})

            extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
            return self._post(
                "/api/v2/parse/upload",
                body={"configuration": json.dumps(configuration)},
                files=httpx_files,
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
                        ParsingUploadFileParams,
                    ),
                ),
                cast_to=ParsingCreateResponse,
            )

        # Otherwise use regular JSON endpoint
        return self._post(
            "/api/v2/parse",
            body=maybe_transform(
                {
                    "tier": tier,
                    "version": version,
                    "agentic_options": agentic_options,
                    "client_name": client_name,
                    "configuration_id": configuration_id,
                    "crop_box": crop_box,
                    "disable_cache": disable_cache,
                    "fast_options": fast_options,
                    "file_id": file_id,
                    "http_proxy": http_proxy,
                    "input_options": input_options,
                    "output_options": output_options,
                    "page_ranges": page_ranges,
                    "processing_control": processing_control,
                    "processing_options": processing_options,
                    "source_url": source_url,
                    "user_metadata": user_metadata,
                    "webhook_configuration_ids": webhook_configuration_ids,
                    "webhook_configurations": webhook_configurations,
                },
                parsing_create_params.ParsingCreateParams,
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
                    parsing_create_params.ParsingCreateParams,
                ),
            ),
            cast_to=ParsingCreateResponse,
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
        status: Optional[Literal["CANCELLED", "COMPLETED", "FAILED", "PENDING", "RUNNING"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPaginatedCursor[ParsingListResponse]:
        """
        List parse jobs for the current project.

        Filter by `status` or creation date range. Results are paginated — use
        `page_token` from the response to fetch subsequent pages.

        Args:
          created_at_on_or_after: Include items created at or after this timestamp (inclusive)

          created_at_on_or_before: Include items created at or before this timestamp (inclusive)

          job_ids: Filter by specific job IDs

          page_size: Number of items per page

          page_token: Token for pagination

          status: Filter by job status (PENDING, RUNNING, COMPLETED, FAILED, CANCELLED)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v2/parse",
            page=SyncPaginatedCursor[ParsingListResponse],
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
                    parsing_list_params.ParsingListParams,
                ),
            ),
            model=ParsingListResponse,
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
    ) -> ParsingDeleteResponse:
        """
        Delete a parse job and its results.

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
            path_template("/api/v2/parse/{job_id}", job_id=job_id),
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
                    parsing_delete_params.ParsingDeleteParams,
                ),
            ),
            cast_to=ParsingDeleteResponse,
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
    ) -> ParsingCancelResponse:
        """Cancel a running parse job.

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
            path_template("/api/v2/parse/{job_id}/cancel", job_id=job_id),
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
                    parsing_cancel_params.ParsingCancelParams,
                ),
            ),
            cast_to=ParsingCancelResponse,
        )

    def get(
        self,
        job_id: str,
        *,
        expand: SequenceNotStr[str] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingGetResponse:
        """
        Retrieve a parse job with optional expanded content.

        By default returns job metadata only. Use `expand` to include parsed content:

        - `text` — plain text output
        - `markdown` — markdown output
        - `items` — structured page-by-page output
        - `job_metadata` — processing details
        - `usage` — credits billed against the job

        Content metadata fields (e.g. `text_content_metadata`) return presigned URLs for
        downloading large results.

        Args:
          expand: Fields to include: text, markdown, items, metadata, forms, job_metadata, usage,
              text_content_metadata, markdown_content_metadata, items_content_metadata,
              metadata_content_metadata, forms_content_metadata, raw_words_content_metadata,
              xlsx_content_metadata, output_pdf_content_metadata, images_content_metadata.
              Metadata fields include presigned URLs.

          image_filenames: Filter to specific image filenames (optional). Example: image_0.png,image_1.jpg

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            path_template("/api/v2/parse/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "expand": expand,
                        "image_filenames": image_filenames,
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    parsing_get_params.ParsingGetParams,
                ),
            ),
            cast_to=ParsingGetResponse,
        )

    def get_completion(
        self,
        job_id: str,
        *,
        condition: Literal["running", "terminal"] | Omit = omit,
        expand: SequenceNotStr[str] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        timeout_seconds: Optional[float] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingGetCompletionResponse:
        """
        Retrieve a parse job once it reaches a status (long-polling).

        The request stays open until the job reaches `condition` or `timeout_seconds`
        passes, then returns the job as `GET /parse/{job_id}` does, `expand` included.
        `terminal` (the default) waits for COMPLETED, FAILED or CANCELLED; `running`
        returns once the job has started or finished.

        The `X-Wait-Outcome` header says why the request ended: `met` when the job
        reached the condition, `timeout` when the wait ended before the job got there
        (send the request again to keep waiting), and `skipped` when the server answered
        without waiting (pause a second or two before asking again).

        Args:
          condition: How far along the job must be for the request to answer.

          expand: Fields to include: text, markdown, items, metadata, forms, job_metadata, usage,
              text_content_metadata, markdown_content_metadata, items_content_metadata,
              metadata_content_metadata, forms_content_metadata, raw_words_content_metadata,
              xlsx_content_metadata, output_pdf_content_metadata, images_content_metadata.
              Metadata fields include presigned URLs.

          image_filenames: Filter to specific image filenames (optional). Example: image_0.png,image_1.jpg

          timeout_seconds: Longest time to hold the request, in seconds. The server may answer sooner.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            path_template("/api/v2/parse/{job_id}/completion", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "condition": condition,
                        "expand": expand,
                        "image_filenames": image_filenames,
                        "organization_id": organization_id,
                        "project_id": project_id,
                        "timeout_seconds": timeout_seconds,
                    },
                    parsing_get_completion_params.ParsingGetCompletionParams,
                ),
            ),
            cast_to=ParsingGetCompletionResponse,
        )

    def list_versions(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingListVersionsResponse:
        """List the parse versions accepted by each tier and what `latest` resolves to."""
        return self._get(
            "/api/v2/parse/versions",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParsingListVersionsResponse,
        )

    def parse(
        self,
        *,
        tier: Union[Literal["fast", "cost_effective", "agentic", "agentic_plus"], str],
        version: Union[Literal["latest", "2026-07-24", "2026-07-23", "2026-07-08", "2026-06-15"], str],
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        agentic_options: Optional[parsing_create_params.AgenticOptions] | Omit = omit,
        client_name: Optional[str] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        crop_box: parsing_create_params.CropBox | Omit = omit,
        disable_cache: Optional[bool] | Omit = omit,
        expand: SequenceNotStr[str] | Omit = omit,
        fast_options: Optional[object] | Omit = omit,
        upload_file: Optional[FileTypes] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        http_proxy: Optional[str] | Omit = omit,
        input_options: parsing_create_params.InputOptions | Omit = omit,
        output_options: parsing_create_params.OutputOptions | Omit = omit,
        page_ranges: parsing_create_params.PageRanges | Omit = omit,
        processing_control: parsing_create_params.ProcessingControl | Omit = omit,
        processing_options: parsing_create_params.ProcessingOptions | Omit = omit,
        source_url: Optional[str] | Omit = omit,
        user_metadata: Optional[Dict[str, str]] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Iterable[parsing_create_params.WebhookConfiguration] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        # Polling parameters
        polling_interval: float = 1.0,
        max_interval: float = 5.0,
        timeout: float = DEFAULT_TIMEOUT,
        backoff: BackoffStrategy = "linear",
        verbose: bool = False,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
    ) -> ParsingGetResponse:
        """
        Parse a file and wait for it to complete, returning the result.

        This is a convenience method that combines create(), wait_for_completion(),
        and get() into a single call for the most common end-to-end workflow.

        Args:
            tier: The parsing tier to use

            version: Version of the tier configuration

            organization_id: Optional organization ID

            project_id: Optional project ID

            agentic_options: Options for agentic tier parsing (with AI agents).

            client_name: Name of the client making the parsing request

            configuration_id: ID of a saved parse configuration. When set, `tier` and `version` default to the
              saved configuration's values — omit them or pass `'configured'`.

            crop_box: Document crop box boundaries

            disable_cache: Whether to disable caching for this parsing job

            expand: Fields to include: text, markdown, items, text_content_metadata,
              markdown_content_metadata, items_content_metadata, xlsx_content_metadata,
              output_pdf_content_metadata, images_content_metadata. Metadata fields include
              presigned URLs.

            fast_options: Options for fast tier parsing (without AI).

            file: File to upload and parse

            file_id: ID of an existing file in the project to parse

            http_proxy: HTTP proxy URL for network requests (only used with source_url)

            input_options: Input format-specific parsing options

            output_options: Output format and styling options

            page_ranges: Page range selection options

            processing_control: Job processing control and failure handling

            processing_options: Processing options shared across all tiers

            source_url: Source URL to fetch document from

            user_metadata: Arbitrary key/value tags to attach to this job. Returned when retrieving the job.

            webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

            webhook_configurations: List of webhook configurations for notifications

            image_filenames: Comma-delimited list of image filenames to fetch.

            polling_interval: Initial polling interval in seconds (default: 1.0)

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0)

            timeout: Maximum time to wait in seconds (default: 300.0)

            backoff: Backoff strategy for polling intervals. Options:
                - "constant": Keep the same polling interval
                - "linear": Increase interval by 1 second each poll (default)
                - "exponential": Double the interval each poll

            verbose: Print progress indicators every 10 polls (default: False)

            extra_headers: Send extra headers

            extra_query: Add additional query parameters to the request

            extra_body: Add additional JSON properties to the request

        Returns:
            The parse result (ParsingGetResponse) with job status and optional result data

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import LlamaCloud

            client = LlamaCloud(api_key="...")

            # One-shot: parse, wait for completion, and get result
            result = client.parsing.parse(
                tier="fast",
                version="latest",
                source_url="https://example.com/document.pdf",
                expand=["text", "markdown"],
                verbose=True,
            )

            # Result is ready to use immediately
            print(result.text)
            print(result.markdown)
            ```
        """
        if isinstance(expand, Omit) or (not isinstance(expand, Omit) and len(expand) == 0):
            raise ValueError("You should provide a non-empty sequence for the `expand` parameter")
        # Create the parsing job
        job = self.create(
            tier=tier,
            version=version,
            organization_id=organization_id,
            project_id=project_id,
            agentic_options=agentic_options,
            client_name=client_name,
            configuration_id=configuration_id,
            crop_box=crop_box,
            disable_cache=disable_cache,
            fast_options=fast_options,
            upload_file=upload_file,
            file_id=file_id,
            http_proxy=http_proxy,
            input_options=input_options,
            output_options=output_options,
            page_ranges=page_ranges,
            processing_control=processing_control,
            processing_options=processing_options,
            source_url=source_url,
            user_metadata=user_metadata,
            webhook_configuration_ids=webhook_configuration_ids,
            webhook_configurations=webhook_configurations,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )

        # Wait for completion
        response, has_result = self._wait_for_job(
            job.id,
            expand=expand,
            image_filenames=image_filenames,
            organization_id=organization_id,
            project_id=project_id,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )
        if has_result:
            return response

        # Get and return the result
        return self.get(
            job.id,
            image_filenames=image_filenames,
            expand=expand,
            organization_id=organization_id,
            project_id=project_id,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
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
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
    ) -> ParsingCreateResponse:
        """
        Wait for a parse job to complete by polling until it reaches a terminal state.

        This method polls the job status at regular intervals until the job completes
        successfully or fails. It uses configurable backoff strategies to optimize
        polling behavior.

        Args:
            job_id: The ID of the parse job to wait for

            organization_id: Optional organization ID

            project_id: Optional project ID

            polling_interval: Initial polling interval in seconds (default: 1.0)

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0)

            timeout: Maximum time to wait in seconds (default: 300.0)

            backoff: Backoff strategy for polling intervals. Options:
                - "constant": Keep the same polling interval
                - "linear": Increase interval by 1 second each poll (default)
                - "exponential": Double the interval each poll

            verbose: Print progress indicators every 10 polls (default: False)

            extra_headers: Send extra headers

            extra_query: Add additional query parameters to the request

            extra_body: Add additional JSON properties to the request

        Returns:
            The completed parse job

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import LlamaCloud

            client = LlamaCloud(api_key="...")

            # Create a parse job
            job = client.parsing.create(tier="fast", version="latest", source_url="https://example.com/doc.pdf")

            # Wait for it to complete
            completed_job = client.parsing.wait_for_completion(job.id, verbose=True)

            # Get the result
            result = client.parsing.get(job.id, expand=["text"])
            ```
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")

        response, _ = self._wait_for_job(
            job_id,
            organization_id=organization_id,
            project_id=project_id,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )
        return _job_of(response)

    def _wait_for_job(
        self,
        job_id: str,
        *,
        expand: SequenceNotStr[str] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        organization_id: Optional[str] | Omit,
        project_id: Optional[str] | Omit,
        polling_interval: float,
        max_interval: float,
        timeout: float,
        backoff: BackoffStrategy,
        verbose: bool,
        extra_headers: Headers | None,
        extra_query: Query | None,
        extra_body: Body | None,
    ) -> tuple[ParsingGetResponse, bool]:
        """Wait until the job ends. The flag is true when the response already holds the `expand` content."""
        long_polled = False

        def get_status() -> ParsingGetResponse:
            nonlocal long_polled
            long_polled = False
            return self.get(
                job_id,
                organization_id=organization_id,
                project_id=project_id,
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
            )

        def long_poll(hold: float) -> ParsingGetResponse:
            nonlocal long_polled
            response = self._get(
                path_template("/api/v2/parse/{job_id}/completion", job_id=job_id),
                options=long_poll_request_options(
                    hold,
                    query=maybe_transform(
                        {
                            "expand": expand,
                            "image_filenames": image_filenames,
                            "organization_id": organization_id,
                            "project_id": project_id,
                        },
                        parsing_get_params.ParsingGetParams,
                    ),
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                ),
                cast_to=ParsingGetResponse,
            )
            long_polled = True
            return response

        response = poll_until_complete(
            get_status_fn=get_status,
            is_complete_fn=_is_complete,
            is_error_fn=_is_error,
            get_error_message_fn=_error_message,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            long_poll_fn=long_poll,
        )
        return response, long_polled and _is_complete(response)


class AsyncParsingResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncParsingResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/run-llama/llama-parse-py#accessing-raw-response-data-eg-headers
        """
        return AsyncParsingResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncParsingResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/run-llama/llama-parse-py#with_streaming_response
        """
        return AsyncParsingResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        tier: Union[Literal["fast", "cost_effective", "agentic", "agentic_plus"], str],
        version: Union[Literal["latest", "2026-12-15", "2026-12-14", "2026-11-30"], str],
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        agentic_options: Optional[parsing_create_params.AgenticOptions] | Omit = omit,
        client_name: Optional[str] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        crop_box: parsing_create_params.CropBox | Omit = omit,
        disable_cache: Optional[bool] | Omit = omit,
        fast_options: Optional[object] | Omit = omit,
        upload_file: Optional[FileTypes] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        http_proxy: Optional[str] | Omit = omit,
        input_options: parsing_create_params.InputOptions | Omit = omit,
        output_options: parsing_create_params.OutputOptions | Omit = omit,
        page_ranges: parsing_create_params.PageRanges | Omit = omit,
        processing_control: parsing_create_params.ProcessingControl | Omit = omit,
        processing_options: parsing_create_params.ProcessingOptions | Omit = omit,
        source_url: Optional[str] | Omit = omit,
        user_metadata: Optional[Dict[str, str]] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Iterable[parsing_create_params.WebhookConfiguration] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingCreateResponse:
        """
        Parse a file by file ID, URL, or direct file upload.

        Provide either `file_id` (a previously uploaded file) or `source_url` (a
        publicly accessible URL). Configure parsing with options like `tier`,
        `target_pages`, and `lang`.

        ## Tiers

        - `fast` — rule-based, cheapest, no AI
        - `cost_effective` — balanced speed and quality
        - `agentic` — full AI-powered parsing
        - `agentic_plus` — premium AI with specialized features

        The job runs asynchronously. Poll `GET /parse/{job_id}` with `expand=text` or
        `expand=markdown` to retrieve results.

        Args:
          tier: Parsing tier: 'fast' (rule-based, cheapest), 'cost_effective' (balanced),
              'agentic' (AI-powered with custom prompts), or 'agentic_plus' (premium AI with
              highest accuracy)

          version: Version for the selected tier. Use `latest`, or pin one of that tier's dated
              versions.

              Current `latest` by tier:

              - `fast`: `2026-11-30`
              - `cost_effective`: `2026-12-15`
              - `agentic`: `2026-12-15`
              - `agentic_plus`: `2026-12-14`

              Full list: `GET /api/v2/parse/versions`.

          agentic_options: Options for AI-powered parsing tiers (cost_effective, agentic, agentic_plus).

              These options customize how the AI processes and interprets document content.
              Only applicable when using non-fast tiers.

          client_name: Identifier for the client/application making the request. Used for analytics and
              debugging. Example: 'my-app-v2'

          configuration_id: ID of a saved parse configuration. When set, `tier` and `version` default to the
              saved configuration's values — omit them or pass `'configured'`.

          crop_box: Crop boundaries to process only a portion of each page. Values are ratios 0-1
              from page edges

          disable_cache: Bypass result caching and force re-parsing. Use when document content may have
              changed or you need fresh results

          upload_file: File to upload and parse (uses multipart/form-data upload endpoint)

          fast_options: Options for fast tier parsing (rule-based, no AI).

              Fast tier uses deterministic algorithms for text extraction without AI
              enhancement. It's the fastest and most cost-effective option, best suited for
              simple documents with standard layouts. Currently has no configurable options
              but reserved for future expansion.

          file_id: ID of an existing file in the project to parse. Mutually exclusive with
              source_url

          http_proxy: HTTP/HTTPS proxy for fetching source_url. Ignored if using file_id

          input_options: Format-specific options (HTML, PDF, spreadsheet, presentation). Applied based on
              detected input file type

          output_options: Output formatting options for markdown, text, and extracted images

          page_ranges: Page selection: limit total pages or specify exact pages to process

          processing_control: Job execution controls including timeouts and failure thresholds

          processing_options: Document processing options including OCR, table extraction, and chart parsing

          source_url: Public URL of the document to parse. Mutually exclusive with file_id

          user_metadata: Arbitrary key/value tags to attach to this job. Returned when retrieving the
              job. Not searchable. Limits apply to the number of entries and the length of
              keys and values; oversized metadata is rejected.

          webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

          webhook_configurations: Webhook endpoints for job notifications. Maximum 10 total, including
              webhook_configuration_ids.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        # If upload_file is provided, use multipart upload endpoint
        if upload_file is not omit and upload_file is not None:
            # Every given create field goes in the configuration, as the TypeScript SDK sends it.
            # The upload endpoint answers a field it doesn't take (such as file_id) with a 422.
            arguments = locals()
            transformed = await async_transform(
                {key: arguments.get(key, omit) for key in _UPLOAD_CONFIGURATION_FIELDS},
                parsing_create_params.ParsingCreateParams,
            )
            configuration = {key: value for key, value in transformed.items() if value is not None}

            # Convert file for upload
            httpx_files = await async_to_httpx_files({"file": cast(FileTypes, upload_file)})

            extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
            return await self._post(
                "/api/v2/parse/upload",
                body={"configuration": json.dumps(configuration)},
                files=httpx_files,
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
                        ParsingUploadFileParams,
                    ),
                ),
                cast_to=ParsingCreateResponse,
            )

        # Otherwise use regular JSON endpoint
        return await self._post(
            "/api/v2/parse",
            body=await async_maybe_transform(
                {
                    "tier": tier,
                    "version": version,
                    "agentic_options": agentic_options,
                    "client_name": client_name,
                    "configuration_id": configuration_id,
                    "crop_box": crop_box,
                    "disable_cache": disable_cache,
                    "fast_options": fast_options,
                    "file_id": file_id,
                    "http_proxy": http_proxy,
                    "input_options": input_options,
                    "output_options": output_options,
                    "page_ranges": page_ranges,
                    "processing_control": processing_control,
                    "processing_options": processing_options,
                    "source_url": source_url,
                    "user_metadata": user_metadata,
                    "webhook_configuration_ids": webhook_configuration_ids,
                    "webhook_configurations": webhook_configurations,
                },
                parsing_create_params.ParsingCreateParams,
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
                    parsing_create_params.ParsingCreateParams,
                ),
            ),
            cast_to=ParsingCreateResponse,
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
        status: Optional[Literal["CANCELLED", "COMPLETED", "FAILED", "PENDING", "RUNNING"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ParsingListResponse, AsyncPaginatedCursor[ParsingListResponse]]:
        """
        List parse jobs for the current project.

        Filter by `status` or creation date range. Results are paginated — use
        `page_token` from the response to fetch subsequent pages.

        Args:
          created_at_on_or_after: Include items created at or after this timestamp (inclusive)

          created_at_on_or_before: Include items created at or before this timestamp (inclusive)

          job_ids: Filter by specific job IDs

          page_size: Number of items per page

          page_token: Token for pagination

          status: Filter by job status (PENDING, RUNNING, COMPLETED, FAILED, CANCELLED)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/v2/parse",
            page=AsyncPaginatedCursor[ParsingListResponse],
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
                    parsing_list_params.ParsingListParams,
                ),
            ),
            model=ParsingListResponse,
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
    ) -> ParsingDeleteResponse:
        """
        Delete a parse job and its results.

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
            path_template("/api/v2/parse/{job_id}", job_id=job_id),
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
                    parsing_delete_params.ParsingDeleteParams,
                ),
            ),
            cast_to=ParsingDeleteResponse,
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
    ) -> ParsingCancelResponse:
        """Cancel a running parse job.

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
            path_template("/api/v2/parse/{job_id}/cancel", job_id=job_id),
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
                    parsing_cancel_params.ParsingCancelParams,
                ),
            ),
            cast_to=ParsingCancelResponse,
        )

    async def get(
        self,
        job_id: str,
        *,
        expand: SequenceNotStr[str] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingGetResponse:
        """
        Retrieve a parse job with optional expanded content.

        By default returns job metadata only. Use `expand` to include parsed content:

        - `text` — plain text output
        - `markdown` — markdown output
        - `items` — structured page-by-page output
        - `job_metadata` — processing details
        - `usage` — credits billed against the job

        Content metadata fields (e.g. `text_content_metadata`) return presigned URLs for
        downloading large results.

        Args:
          expand: Fields to include: text, markdown, items, metadata, forms, job_metadata, usage,
              text_content_metadata, markdown_content_metadata, items_content_metadata,
              metadata_content_metadata, forms_content_metadata, raw_words_content_metadata,
              xlsx_content_metadata, output_pdf_content_metadata, images_content_metadata.
              Metadata fields include presigned URLs.

          image_filenames: Filter to specific image filenames (optional). Example: image_0.png,image_1.jpg

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            path_template("/api/v2/parse/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "expand": expand,
                        "image_filenames": image_filenames,
                        "organization_id": organization_id,
                        "project_id": project_id,
                    },
                    parsing_get_params.ParsingGetParams,
                ),
            ),
            cast_to=ParsingGetResponse,
        )

    async def get_completion(
        self,
        job_id: str,
        *,
        condition: Literal["running", "terminal"] | Omit = omit,
        expand: SequenceNotStr[str] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        timeout_seconds: Optional[float] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingGetCompletionResponse:
        """
        Retrieve a parse job once it reaches a status (long-polling).

        The request stays open until the job reaches `condition` or `timeout_seconds`
        passes, then returns the job as `GET /parse/{job_id}` does, `expand` included.
        `terminal` (the default) waits for COMPLETED, FAILED or CANCELLED; `running`
        returns once the job has started or finished.

        The `X-Wait-Outcome` header says why the request ended: `met` when the job
        reached the condition, `timeout` when the wait ended before the job got there
        (send the request again to keep waiting), and `skipped` when the server answered
        without waiting (pause a second or two before asking again).

        Args:
          condition: How far along the job must be for the request to answer.

          expand: Fields to include: text, markdown, items, metadata, forms, job_metadata, usage,
              text_content_metadata, markdown_content_metadata, items_content_metadata,
              metadata_content_metadata, forms_content_metadata, raw_words_content_metadata,
              xlsx_content_metadata, output_pdf_content_metadata, images_content_metadata.
              Metadata fields include presigned URLs.

          image_filenames: Filter to specific image filenames (optional). Example: image_0.png,image_1.jpg

          timeout_seconds: Longest time to hold the request, in seconds. The server may answer sooner.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            path_template("/api/v2/parse/{job_id}/completion", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "condition": condition,
                        "expand": expand,
                        "image_filenames": image_filenames,
                        "organization_id": organization_id,
                        "project_id": project_id,
                        "timeout_seconds": timeout_seconds,
                    },
                    parsing_get_completion_params.ParsingGetCompletionParams,
                ),
            ),
            cast_to=ParsingGetCompletionResponse,
        )

    async def list_versions(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParsingListVersionsResponse:
        """List the parse versions accepted by each tier and what `latest` resolves to."""
        return await self._get(
            "/api/v2/parse/versions",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParsingListVersionsResponse,
        )

    async def parse(
        self,
        *,
        tier: Union[Literal["fast", "cost_effective", "agentic", "agentic_plus"], str],
        version: Union[Literal["latest", "2026-07-24", "2026-07-23", "2026-07-08", "2026-06-15"], str],
        organization_id: Optional[str] | Omit = omit,
        project_id: Optional[str] | Omit = omit,
        agentic_options: Optional[parsing_create_params.AgenticOptions] | Omit = omit,
        client_name: Optional[str] | Omit = omit,
        configuration_id: Optional[str] | Omit = omit,
        crop_box: parsing_create_params.CropBox | Omit = omit,
        disable_cache: Optional[bool] | Omit = omit,
        expand: SequenceNotStr[str] | Omit = omit,
        fast_options: Optional[object] | Omit = omit,
        upload_file: Optional[FileTypes] | Omit = omit,
        file_id: Optional[str] | Omit = omit,
        http_proxy: Optional[str] | Omit = omit,
        input_options: parsing_create_params.InputOptions | Omit = omit,
        output_options: parsing_create_params.OutputOptions | Omit = omit,
        page_ranges: parsing_create_params.PageRanges | Omit = omit,
        processing_control: parsing_create_params.ProcessingControl | Omit = omit,
        processing_options: parsing_create_params.ProcessingOptions | Omit = omit,
        source_url: Optional[str] | Omit = omit,
        user_metadata: Optional[Dict[str, str]] | Omit = omit,
        webhook_configuration_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        webhook_configurations: Iterable[parsing_create_params.WebhookConfiguration] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        # Polling parameters
        polling_interval: float = 1.0,
        max_interval: float = 5.0,
        timeout: float = DEFAULT_TIMEOUT,
        backoff: BackoffStrategy = "linear",
        verbose: bool = False,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
    ) -> ParsingGetResponse:
        """
        Parse a file and wait for it to complete, returning the result.

        This is a convenience method that combines create(), wait_for_completion(),
        and get() into a single call for the most common end-to-end workflow.

        Args:
            tier: The parsing tier to use

            version: Version of the tier configuration

            organization_id: Optional organization ID

            project_id: Optional project ID

            agentic_options: Options for agentic tier parsing (with AI agents).

            client_name: Name of the client making the parsing request

            configuration_id: ID of a saved parse configuration. When set, `tier` and `version` default to the
              saved configuration's values — omit them or pass `'configured'`.

            crop_box: Document crop box boundaries

            disable_cache: Whether to disable caching for this parsing job

            expand: Fields to include: text, markdown, items, text_content_metadata,
              markdown_content_metadata, items_content_metadata, xlsx_content_metadata,
              output_pdf_content_metadata, images_content_metadata. Metadata fields include
              presigned URLs.

            fast_options: Options for fast tier parsing (without AI).

            upload_file: File to upload and parse

            file_id: ID of an existing file in the project to parse

            http_proxy: HTTP proxy URL for network requests (only used with source_url)

            input_options: Input format-specific parsing options

            output_options: Output format and styling options

            page_ranges: Page range selection options

            processing_control: Job processing control and failure handling

            processing_options: Processing options shared across all tiers

            source_url: Source URL to fetch document from

            user_metadata: Arbitrary key/value tags to attach to this job. Returned when retrieving the job.

            webhook_configuration_ids: IDs of saved webhook configurations to notify for this job.

            webhook_configurations: List of webhook configurations for notifications

            image_filenames: Comma-delimited list of image filenames to fetch.

            polling_interval: Initial polling interval in seconds (default: 1.0)

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0)

            timeout: Maximum time to wait in seconds (default: 300.0)

            backoff: Backoff strategy for polling intervals. Options:
                - "constant": Keep the same polling interval
                - "linear": Increase interval by 1 second each poll (default)
                - "exponential": Double the interval each poll

            verbose: Print progress indicators every 10 polls (default: False)

            extra_headers: Send extra headers

            extra_query: Add additional query parameters to the request

            extra_body: Add additional JSON properties to the request

        Returns:
            The parse result (ParsingGetResponse) with job status and optional result data

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import AsyncLlamaCloud

            client = AsyncLlamaCloud(api_key="...")

            # One-shot: parse, wait for completion, and get result
            result = await client.parsing.parse(
                tier="cost_effective",
                version="latest",
                source_url="https://example.com/document.pdf",
                expand=["text", "markdown"],
                verbose=True,
            )

            # Result is ready to use immediately
            print(result.text)
            print(result.markdown)
            ```
        """
        if isinstance(expand, Omit) or (not isinstance(expand, Omit) and len(expand) == 0):
            raise ValueError("You should provide a non-empty sequence for the `expand` parameter")
        # Create the parsing job
        job = await self.create(
            tier=tier,
            organization_id=organization_id,
            project_id=project_id,
            agentic_options=agentic_options,
            client_name=client_name,
            configuration_id=configuration_id,
            crop_box=crop_box,
            disable_cache=disable_cache,
            fast_options=fast_options,
            upload_file=upload_file,
            file_id=file_id,
            http_proxy=http_proxy,
            input_options=input_options,
            output_options=output_options,
            page_ranges=page_ranges,
            processing_control=processing_control,
            processing_options=processing_options,
            source_url=source_url,
            version=version,
            user_metadata=user_metadata,
            webhook_configuration_ids=webhook_configuration_ids,
            webhook_configurations=webhook_configurations,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )

        # Wait for completion
        response, has_result = await self._wait_for_job(
            job.id,
            expand=expand,
            image_filenames=image_filenames,
            organization_id=organization_id,
            project_id=project_id,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )
        if has_result:
            return response

        # Get and return the result
        return await self.get(
            job.id,
            image_filenames=image_filenames,
            expand=expand,
            organization_id=organization_id,
            project_id=project_id,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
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
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
    ) -> ParsingCreateResponse:
        """
        Wait for a parse job to complete by polling until it reaches a terminal state.

        This method polls the job status at regular intervals until the job completes
        successfully or fails. It uses configurable backoff strategies to optimize
        polling behavior.

        Args:
            job_id: The ID of the parse job to wait for

            organization_id: Optional organization ID

            project_id: Optional project ID

            polling_interval: Initial polling interval in seconds (default: 1.0)

            max_interval: Maximum polling interval for backoff in seconds (default: 5.0)

            timeout: Maximum time to wait in seconds (default: 300.0)

            backoff: Backoff strategy for polling intervals. Options:
                - "constant": Keep the same polling interval
                - "linear": Increase interval by 1 second each poll (default)
                - "exponential": Double the interval each poll

            verbose: Print progress indicators every 10 polls (default: False)

            extra_headers: Send extra headers

            extra_query: Add additional query parameters to the request

            extra_body: Add additional JSON properties to the request

        Returns:
            The completed parse job

        Raises:
            PollingTimeoutError: If the job doesn't complete within the timeout period

            PollingError: If the job fails or is cancelled

        Example:
            ```python
            from llama_cloud import AsyncLlamaCloud

            client = AsyncLlamaCloud(api_key="...")

            # Create a parse job
            job = await client.parsing.create(tier="fast", version="latest", source_url="https://example.com/doc.pdf")

            # Wait for it to complete
            completed_job = await client.parsing.wait_for_completion(job.id, verbose=True)

            # Get the result
            result = await client.parsing.get(job.id, expand=["text"])
            ```
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")

        response, _ = await self._wait_for_job(
            job_id,
            organization_id=organization_id,
            project_id=project_id,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            extra_headers=extra_headers,
            extra_query=extra_query,
            extra_body=extra_body,
        )
        return _job_of(response)

    async def _wait_for_job(
        self,
        job_id: str,
        *,
        expand: SequenceNotStr[str] | Omit = omit,
        image_filenames: Optional[str] | Omit = omit,
        organization_id: Optional[str] | Omit,
        project_id: Optional[str] | Omit,
        polling_interval: float,
        max_interval: float,
        timeout: float,
        backoff: BackoffStrategy,
        verbose: bool,
        extra_headers: Headers | None,
        extra_query: Query | None,
        extra_body: Body | None,
    ) -> tuple[ParsingGetResponse, bool]:
        """Wait until the job ends. The flag is true when the response already holds the `expand` content."""
        long_polled = False

        async def get_status() -> ParsingGetResponse:
            nonlocal long_polled
            long_polled = False
            return await self.get(
                job_id,
                organization_id=organization_id,
                project_id=project_id,
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
            )

        async def long_poll(hold: float) -> ParsingGetResponse:
            nonlocal long_polled
            response = await self._get(
                path_template("/api/v2/parse/{job_id}/completion", job_id=job_id),
                options=long_poll_request_options(
                    hold,
                    query=await async_maybe_transform(
                        {
                            "expand": expand,
                            "image_filenames": image_filenames,
                            "organization_id": organization_id,
                            "project_id": project_id,
                        },
                        parsing_get_params.ParsingGetParams,
                    ),
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                ),
                cast_to=ParsingGetResponse,
            )
            long_polled = True
            return response

        response = await poll_until_complete_async(
            get_status_fn=get_status,
            is_complete_fn=_is_complete,
            is_error_fn=_is_error,
            get_error_message_fn=_error_message,
            polling_interval=polling_interval,
            max_interval=max_interval,
            timeout=timeout,
            backoff=backoff,
            verbose=verbose,
            long_poll_fn=long_poll,
        )
        return response, long_polled and _is_complete(response)


class ParsingResourceWithRawResponse:
    def __init__(self, parsing: ParsingResource) -> None:
        self._parsing = parsing

        self.create = to_raw_response_wrapper(
            parsing.create,
        )
        self.list = to_raw_response_wrapper(
            parsing.list,
        )
        self.delete = to_raw_response_wrapper(
            parsing.delete,
        )
        self.cancel = to_raw_response_wrapper(
            parsing.cancel,
        )
        self.get = to_raw_response_wrapper(
            parsing.get,
        )
        self.get_completion = to_raw_response_wrapper(
            parsing.get_completion,
        )
        self.list_versions = to_raw_response_wrapper(
            parsing.list_versions,
        )


class AsyncParsingResourceWithRawResponse:
    def __init__(self, parsing: AsyncParsingResource) -> None:
        self._parsing = parsing

        self.create = async_to_raw_response_wrapper(
            parsing.create,
        )
        self.list = async_to_raw_response_wrapper(
            parsing.list,
        )
        self.delete = async_to_raw_response_wrapper(
            parsing.delete,
        )
        self.cancel = async_to_raw_response_wrapper(
            parsing.cancel,
        )
        self.get = async_to_raw_response_wrapper(
            parsing.get,
        )
        self.get_completion = async_to_raw_response_wrapper(
            parsing.get_completion,
        )
        self.list_versions = async_to_raw_response_wrapper(
            parsing.list_versions,
        )


class ParsingResourceWithStreamingResponse:
    def __init__(self, parsing: ParsingResource) -> None:
        self._parsing = parsing

        self.create = to_streamed_response_wrapper(
            parsing.create,
        )
        self.list = to_streamed_response_wrapper(
            parsing.list,
        )
        self.delete = to_streamed_response_wrapper(
            parsing.delete,
        )
        self.cancel = to_streamed_response_wrapper(
            parsing.cancel,
        )
        self.get = to_streamed_response_wrapper(
            parsing.get,
        )
        self.get_completion = to_streamed_response_wrapper(
            parsing.get_completion,
        )
        self.list_versions = to_streamed_response_wrapper(
            parsing.list_versions,
        )


class AsyncParsingResourceWithStreamingResponse:
    def __init__(self, parsing: AsyncParsingResource) -> None:
        self._parsing = parsing

        self.create = async_to_streamed_response_wrapper(
            parsing.create,
        )
        self.list = async_to_streamed_response_wrapper(
            parsing.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            parsing.delete,
        )
        self.cancel = async_to_streamed_response_wrapper(
            parsing.cancel,
        )
        self.get = async_to_streamed_response_wrapper(
            parsing.get,
        )
        self.get_completion = async_to_streamed_response_wrapper(
            parsing.get_completion,
        )
        self.list_versions = async_to_streamed_response_wrapper(
            parsing.list_versions,
        )
