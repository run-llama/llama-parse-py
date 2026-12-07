# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .beta.split_category import SplitCategory
from .beta.split_result_response import SplitResultResponse

__all__ = ["SplitGetCompletionResponse", "SplittingStrategy", "Warning"]


class SplittingStrategy(BaseModel):
    """Strategy used for splitting."""

    allow_uncategorized: Optional[Literal["forbid", "include", "omit"]] = None
    """Controls handling of pages that don't match any category.

    'include': pages can be grouped as 'uncategorized' and included in results.
    'forbid': all pages must be assigned to a defined category. 'omit': pages can be
    classified as 'uncategorized' but are excluded from results.
    """

    custom_instructions: Optional[str] = None
    """Free-form guidance for where segment boundaries are placed."""

    min_pages_per_split: Optional[int] = None
    """Minimum pages per segment.

    Shorter segments are merged into an adjacent segment; 1 disables merging.
    """

    segment_boundary: Optional[Literal["category", "document"]] = None
    """
    Where a new segment starts: document at each new document, category wherever the
    category changes. Unset means document. category requires version 1.3.0 or
    later.
    """


class Warning(BaseModel):
    """Advisory finding about split categories; the job still runs."""

    category_names: List[str]
    """Names of the categories the warning concerns."""

    code: Literal["catch_all_category", "missing_description", "near_duplicate_description", "near_duplicate_name"]
    """Rule that produced the warning."""

    message: str
    """What is ambiguous and how to fix it."""


class SplitGetCompletionResponse(BaseModel):
    """A split job."""

    id: str
    """Unique identifier for the split job."""

    categories: List[SplitCategory]
    """Categories used for splitting."""

    document_input_type: Literal["file_id", "parse_job_id", "url"]
    """Whether the input was a file or parse job"""

    file_input: str
    """File ID or parse job ID"""

    project_id: str
    """Project this job belongs to."""

    status: str
    """Current job status.

    Valid values are: pending, processing, completed, failed, cancelled.
    """

    user_id: str
    """User who created this job."""

    version: str
    """Split version used for this job."""

    configuration_id: Optional[str] = None
    """Split configuration ID used for this job."""

    created_at: Optional[datetime] = None
    """Creation datetime"""

    error_message: Optional[str] = None
    """Error message if the job failed."""

    parse_config_id: Optional[str] = None
    """Saved parse configuration ID requested for this job, if any."""

    parse_tier: Optional[str] = None
    """Parse tier requested for this job, if any."""

    result: Optional[SplitResultResponse] = None
    """Result of a completed split job."""

    splitting_strategy: Optional[SplittingStrategy] = None
    """Strategy used for splitting."""

    target_pages: Optional[str] = None
    """Page selection requested for this job, if any."""

    transaction_id: Optional[str] = None
    """Idempotency key scoped to the project, if one was provided."""

    updated_at: Optional[datetime] = None
    """Update datetime"""

    warnings: Optional[List[Warning]] = None
    """Advisory findings about the categories this job uses; empty when none."""
