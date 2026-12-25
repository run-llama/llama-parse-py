# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["PipelineListPaginatedResponse", "DeletionStatus"]


class DeletionStatus(BaseModel):
    """Progress of the current deletion while the pipeline still exists."""

    state: Literal["DELETING", "FAILED", "RETRYING"]
    """Deletion is in progress, retrying automatically, or blocked."""

    reason: Optional[Literal["STORE_ACCESS", "STORE_CONNECTION", "UNKNOWN"]] = None
    """Why deletion stopped, or null while deletion is in progress."""


class PipelineListPaginatedResponse(BaseModel):
    """A pipeline in a project."""

    id: str
    """The pipeline's unique identifier."""

    name: str
    """The pipeline's display name."""

    pipeline_type: Literal["MANAGED", "PLAYGROUND"]
    """The pipeline's type."""

    project_id: str
    """The project the pipeline belongs to."""

    created_at: Optional[datetime] = None
    """Creation datetime"""

    deletion_status: Optional[DeletionStatus] = None
    """Progress of the current deletion while the pipeline still exists."""

    status: Optional[Literal["CREATED", "DELETING"]] = None
    """The pipeline's current status."""

    updated_at: Optional[datetime] = None
    """Update datetime"""
