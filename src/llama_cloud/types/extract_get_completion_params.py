# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["ExtractGetCompletionParams"]


class ExtractGetCompletionParams(TypedDict, total=False):
    condition: Literal["running", "terminal"]
    """How far along the job must be for the request to answer."""

    expand: SequenceNotStr[str]
    """Additional fields to include: configuration, extract_metadata, usage"""

    organization_id: Optional[str]

    project_id: Optional[str]

    timeout_seconds: Optional[float]
    """Longest time to hold the request, in seconds. The server may answer sooner."""
