# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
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

    error_code: Optional[str] = None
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
