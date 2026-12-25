# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .classify_result import ClassifyResult
from .classify_configuration import ClassifyConfiguration

__all__ = ["ClassifyGetCompletionResponse", "Usage", "Warning"]


class Usage(BaseModel):
    """Usage recorded against a classify job.

    A job on a file input totals the classification and the parse job Classify
    ran; ``credits`` stays null until both are recorded. A job run on a parse job
    you created bills only the classification: ``parse_credits`` is null.
    """

    classify_credits: Optional[float] = None
    """Credits billed for the classification itself.

    0 when not charged; null until recorded.
    """

    credits: Optional[float] = None
    """Total credits billed against this job. Null until billing has recorded it."""

    parse_credits: Optional[float] = None
    """Credits billed against the parse job Classify ran on the input file"""


class Warning(BaseModel):
    """Advisory finding about classify rules; the job still runs."""

    code: Literal["catch_all_rule", "near_duplicate_description", "near_duplicate_type"]
    """Rule that produced the warning."""

    message: str
    """What is ambiguous and how to fix it."""

    rule_types: List[str]
    """Types of the classify rules the warning concerns."""


class ClassifyGetCompletionResponse(BaseModel):
    """Response for a classify job."""

    id: str
    """Unique identifier"""

    configuration: ClassifyConfiguration
    """Classify configuration used for this job"""

    document_input_type: Literal["file_id", "parse_job_id", "url"]
    """Whether the input was a file or parse job (FILE or PARSE_JOB)"""

    file_input: str
    """ID of the input file or parse job"""

    project_id: str
    """Project this job belongs to"""

    status: Literal["CANCELLED", "COMPLETED", "FAILED", "PENDING", "RUNNING"]
    """Current job status: PENDING, RUNNING, COMPLETED, FAILED, or CANCELLED"""

    user_id: str
    """User who created this job"""

    configuration_id: Optional[str] = None
    """Product configuration ID"""

    created_at: Optional[datetime] = None
    """Creation datetime"""

    error_message: Optional[str] = None
    """Error message if job failed"""

    parse_job_id: Optional[str] = None
    """Associated parse job ID"""

    result: Optional[ClassifyResult] = None
    """Result of classifying a document."""

    transaction_id: Optional[str] = None
    """Idempotency key"""

    updated_at: Optional[datetime] = None
    """Update datetime"""

    usage: Optional[Usage] = None
    """Usage recorded against a classify job.

    A job on a file input totals the classification and the parse job Classify ran;
    `credits` stays null until both are recorded. A job run on a parse job you
    created bills only the classification: `parse_credits` is null.
    """

    warnings: Optional[List[Warning]] = None
    """Advisory findings about the rules this job uses; empty when none."""
