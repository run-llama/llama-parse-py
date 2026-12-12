# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Union, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["ParsingCancelResponse", "Usage"]


class Usage(BaseModel):
    """Usage recorded against a job."""

    credits: Optional[float] = None
    """Total credits billed against this job. Null until billing has recorded it."""


class ParsingCancelResponse(BaseModel):
    """A parse job."""

    id: str
    """Unique parse job identifier"""

    project_id: str
    """Project this job belongs to"""

    status: Literal["CANCELLED", "COMPLETED", "FAILED", "PENDING", "RUNNING"]
    """Current job status: PENDING, RUNNING, COMPLETED, FAILED, or CANCELLED"""

    created_at: Optional[datetime] = None
    """Creation datetime"""

    error_code: Union[
        Literal[
            "AUTO_MODE_AND_COST_OPTIMIZER_CONFLICT",
            "CONTENT_POLICY_REFUSAL",
            "DOCUMENT_CONVERSION_ERROR",
            "DOCUMENT_CONVERSION_TIMEOUT",
            "DOCUMENT_TOO_LARGE",
            "FILE_IS_CORRUPT",
            "FILE_IS_EMPTY",
            "INPUT_FILE_NOT_FOUND",
            "INTERNAL_ERROR",
            "INVALID_PAGE_RANGE",
            "INVALID_TIER_VERSION_COMBINATION",
            "JOB_EXPIRE",
            "NO_DATA_FOUND_IN_FILE",
            "OFFICE_FILE_IS_BROKEN",
            "PAGE_FAILURE_TOLERANCE_EXCEEDED",
            "PDF_IS_BROKEN",
            "PDF_IS_PROTECTED",
            "PROCESSING_SIZE_LIMIT_EXCEEDED",
            "SPREADSHEET_PROCESSING_ERROR",
            "TIMEOUT",
            "UNSUPPORTED_FILE_TYPE",
            "UNSUPPORTED_IMAGE_FORMAT",
            "URL_ACCESS_FORBIDDEN",
            "URL_BAD_REQUEST",
            "URL_CLIENT_ERROR",
            "URL_CONNECTION_ERROR",
            "URL_DNS_ERROR",
            "URL_FETCH_TIMEOUT",
            "URL_GONE",
            "URL_NOT_FOUND",
            "URL_RATE_LIMITED",
            "URL_REQUIRES_AUTH",
            "URL_SERVER_ERROR",
            "URL_TLS_ERROR",
            "WORKER_CRASH",
        ],
        str,
        None,
    ] = None
    """Machine-readable failure reason when status is FAILED; null if it has no code"""

    error_message: Optional[str] = None
    """Error details when status is FAILED"""

    name: Optional[str] = None
    """Optional display name for this parse job"""

    tier: Optional[str] = None
    """Parsing tier used for this job"""

    updated_at: Optional[datetime] = None
    """Update datetime"""

    usage: Optional[Usage] = None
    """Usage recorded against a job."""

    user_metadata: Optional[Dict[str, str]] = None
    """Key/value tags associated with this job."""
