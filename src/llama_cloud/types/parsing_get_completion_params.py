# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["ParsingGetCompletionParams"]


class ParsingGetCompletionParams(TypedDict, total=False):
    condition: Literal["running", "terminal"]
    """How far along the job must be for the request to answer."""

    expand: SequenceNotStr[str]
    """
    Fields to include: text, markdown, items, metadata, forms, job_metadata, usage,
    text_content_metadata, markdown_content_metadata, items_content_metadata,
    metadata_content_metadata, forms_content_metadata, raw_words_content_metadata,
    xlsx_content_metadata, output_pdf_content_metadata, images_content_metadata.
    Metadata fields include presigned URLs.
    """

    image_filenames: Optional[str]
    """Filter to specific image filenames (optional). Example: image_0.png,image_1.jpg"""

    organization_id: Optional[str]

    project_id: Optional[str]

    timeout_seconds: Optional[float]
    """Longest time to hold the request, in seconds. The server may answer sooner."""
