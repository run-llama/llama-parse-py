# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["ExtractV2ParametersParam"]


class ExtractV2ParametersParam(TypedDict, total=False):
    """Typed parameters for an *extract v2* product configuration."""

    data_schema: Required[Dict[str, Union[Dict[str, object], Iterable[object], str, float, bool, None]]]
    """JSON Schema defining the fields to extract.

    Validate with the /schema/validate endpoint first.
    """

    product_type: Required[Literal["extract_v2"]]
    """Product type."""

    advanced_citations: bool
    """More precise citation bounding boxes.

    Set to false for faster extraction with less precise boxes.
    """

    cite_sources: bool
    """Include citations in results.

    Returned under `extract_metadata` (auto-included when set). Text-level on
    `turbo` (no bounding boxes).
    """

    confidence_scores: bool
    """Include confidence scores in results.

    Returned under `extract_metadata` (auto-included when set).
    """

    disable_cache: bool
    """Disable reuse and storage of Extract results"""

    effort: Optional[Literal["max"]]
    """Use 'max' for additional processing effort on agentic_plus.

    Priced by the processing each document needs, with the page price as the
    minimum. Omit or set to null for the tier's default behavior.
    """

    extraction_target: Literal["per_doc", "per_page", "per_table_row"]
    """Deprecated.

    Define repeating items as an array in data_schema instead of using per_page or
    per_table_row.
    """

    max_credits_per_page: Optional[int]
    """The most Extract credits a Max effort job may bill per page, page price
    included.

    Requires effort 'max' on agentic_plus.
    """

    max_pages: Optional[int]
    """Maximum number of pages to process. Omit for no limit."""

    parse_config_id: Optional[str]
    """
    Saved parse configuration ID to control how the document is parsed before
    extraction. Turbo extract does not support parse configuration or produce a
    parse output; use another tier if your workflow requires parsed text.
    """

    parse_tier: Optional[Literal["agentic", "agentic_plus", "cost_effective", "fast"]]
    """Parse tier to use before extraction.

    Defaults to the extract tier if not specified. Turbo extract does not support
    parse configuration or produce a parse output; use another tier if your workflow
    requires parsed text.
    """

    sheet_names: Optional[SequenceNotStr[str]]
    """Optional worksheet names to extract when spreadsheet_mode is on.

    Overrides target_pages for spreadsheets; omit to extract every sheet. Names are
    matched exactly (case-sensitive) — pass them as a list, e.g. ["Sheet 1", "My
    Sheet"].
    """

    spreadsheet_mode: bool
    """Extract structured data directly from spreadsheet cells (.xlsx/.xls/.csv).

    Billed at the standard per-page Extract rate, with page count derived from
    workbook size.
    """

    system_prompt: Optional[str]
    """Custom system prompt to guide extraction behavior"""

    target_pages: Optional[str]
    """Comma-separated page numbers or ranges to process (1-based).

    Omit to process all pages.
    """

    tier: Literal["agentic", "agentic_plus", "cost_effective", "turbo"]
    """
    Extract tier: cost_effective (5 credits/page), agentic (15 credits/page),
    agentic_plus (50 credits/page), or turbo (10 credits/page)
    """

    version: str
    """Extract version name, such as '2.5'.

    Use 'latest' for the newest compatible release for the selected tier. Dates
    (YYYY-MM-DD) are also supported, which will use the latest version on or before
    the specified date.
    """
