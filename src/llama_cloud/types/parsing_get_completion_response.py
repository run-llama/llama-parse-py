# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel
from .code_item import CodeItem
from .link_item import LinkItem
from .text_item import TextItem
from .image_item import ImageItem
from .table_item import TableItem
from .heading_item import HeadingItem

__all__ = [
    "ParsingGetCompletionResponse",
    "Job",
    "JobUsage",
    "Forms",
    "FormsPage",
    "FormsPageFormsResultPage",
    "FormsPageFailedFormsPage",
    "ImagesContentMetadata",
    "ImagesContentMetadataImage",
    "ImagesContentMetadataImageBbox",
    "Items",
    "ItemsPage",
    "ItemsPageStructuredResultPage",
    "ItemsPageStructuredResultPageItem",
    "ItemsPageStructuredResultPageParseConcern",
    "ItemsPageStructuredResultPageRevision",
    "ItemsPageStructuredResultPageRevisionRevisionBbox",
    "ItemsPageStructuredResultPageRevisionTargetBbox",
    "ItemsPageStructuredResultPageRevisionTargetSpan",
    "ItemsPageStructuredResultPageRevisionTargetSpanTargetBbox",
    "ItemsPageFailedStructuredPage",
    "Markdown",
    "MarkdownPage",
    "MarkdownPageMarkdownResultPage",
    "MarkdownPageMarkdownResultPageLineNumber",
    "MarkdownPageFailedMarkdownPage",
    "Metadata",
    "MetadataPage",
    "MetadataDocument",
    "MetadataDocumentConfidenceBreakdown",
    "ResultContentMetadata",
    "Text",
    "TextPage",
]


class JobUsage(BaseModel):
    """Usage recorded against a job."""

    credits: Optional[float] = None
    """Total credits billed against this job. Null until billing has recorded it."""


class Job(BaseModel):
    """Parse job status and metadata"""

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

    usage: Optional[JobUsage] = None
    """Usage recorded against a job."""

    user_metadata: Optional[Dict[str, str]] = None
    """Key/value tags associated with this job."""


class FormsPageFormsResultPage(BaseModel):
    """Forms found on one page. Pages without form content have an empty forms list."""

    forms: List["Form"]
    """Forms detected on the page"""

    page_number: int
    """Page number of the document"""

    success: Literal[True]
    """Success indicator"""

    detected_form_types: Optional[List[str]] = None
    """Form types detected on the page (e.g. 'w2', 'other'), or null if not a form"""

    page_height: Optional[float] = None
    """Height of the page in points"""

    page_width: Optional[float] = None
    """Width of the page in points"""


class FormsPageFailedFormsPage(BaseModel):
    """A page whose processing failed."""

    error: str
    """Error message describing the failure"""

    page_number: int
    """Page number of the document"""

    success: Literal[False]
    """Failure indicator"""


FormsPage: TypeAlias = Union[FormsPageFormsResultPage, FormsPageFailedFormsPage]


class Forms(BaseModel):
    """
    Beta: per-page form analysis results; node types the calling SDK predates are left out.
    """

    pages: List[FormsPage]
    """List of form pages or failed page entries"""


class ImagesContentMetadataImageBbox(BaseModel):
    """Bounding box for an image on its page."""

    h: int
    """Height of the bounding box"""

    w: int
    """Width of the bounding box"""

    x: int
    """X coordinate of the bounding box"""

    y: int
    """Y coordinate of the bounding box"""


class ImagesContentMetadataImage(BaseModel):
    """Metadata for a single extracted image."""

    filename: str
    """Image filename (e.g., 'image_0.png')"""

    index: int
    """Index of the image in the extraction order"""

    bbox: Optional[ImagesContentMetadataImageBbox] = None
    """Bounding box for an image on its page."""

    category: Optional[Literal["embedded", "layout", "screenshot"]] = None
    """
    Image category: 'screenshot' (full page), 'embedded' (images in document), or
    'layout' (cropped from layout detection)
    """

    content_type: Optional[str] = None
    """MIME type of the image"""

    label: Optional[str] = None
    """
    Layout class of the region a layout image was cut from: 'chart', 'table',
    'image' or 'seal'. Null for other images.
    """

    presigned_url: Optional[str] = None
    """Presigned URL to download the image"""

    size_bytes: Optional[int] = None
    """Deprecated: always returns None. Will be removed in a future release."""

    sublabels: Optional[List[str]] = None
    """Figure classes of the region a layout image was cut from, e.g.

    ['line_chart'] or ['logo']; empty when the region has no figure classification.
    Null for other images.
    """


class ImagesContentMetadata(BaseModel):
    """Metadata for all extracted images."""

    images: List[ImagesContentMetadataImage]
    """List of image metadata with presigned URLs"""

    total_count: int
    """Total number of extracted images"""


ItemsPageStructuredResultPageItem: TypeAlias = Annotated[
    Union[CodeItem, "FooterItem", "HeaderItem", HeadingItem, ImageItem, LinkItem, "ListItem", TableItem, TextItem],
    PropertyInfo(discriminator="type"),
]


class ItemsPageStructuredResultPageParseConcern(BaseModel):
    details: str
    """Human-readable details about the concern"""

    type: str
    """Type of parse concern (e.g.

    header_value_type_mismatch, inconsistent_row_cell_count)
    """


class ItemsPageStructuredResultPageRevisionRevisionBbox(BaseModel):
    """Bounding box of the printed revision balloon"""

    h: float
    """Height of the bounding box"""

    w: float
    """Width of the bounding box"""

    x: float
    """X coordinate of the bounding box"""

    y: float
    """Y coordinate of the bounding box"""


class ItemsPageStructuredResultPageRevisionTargetBbox(BaseModel):
    """Union bounding box of the target spans"""

    h: float
    """Height of the bounding box"""

    w: float
    """Width of the bounding box"""

    x: float
    """X coordinate of the bounding box"""

    y: float
    """Y coordinate of the bounding box"""


class ItemsPageStructuredResultPageRevisionTargetSpanTargetBbox(BaseModel):
    """Bounding box of this target span"""

    h: float
    """Height of the bounding box"""

    w: float
    """Width of the bounding box"""

    x: float
    """X coordinate of the bounding box"""

    y: float
    """Y coordinate of the bounding box"""


class ItemsPageStructuredResultPageRevisionTargetSpan(BaseModel):
    """One contiguous target span linked to a document revision."""

    target: str
    """Text covered by this target span"""

    target_bbox: ItemsPageStructuredResultPageRevisionTargetSpanTargetBbox
    """Bounding box of this target span"""

    end_index: Optional[int] = None
    """Exclusive end offset in final page markdown"""

    start_index: Optional[int] = None
    """Inclusive start offset in final page markdown"""


class ItemsPageStructuredResultPageRevision(BaseModel):
    """One extracted document revision linked to page content."""

    content: str
    """Revision or comment content"""

    revision_bbox: ItemsPageStructuredResultPageRevisionRevisionBbox
    """Bounding box of the printed revision balloon"""

    target: str
    """Best available target text in the page content"""

    target_bbox: ItemsPageStructuredResultPageRevisionTargetBbox
    """Union bounding box of the target spans"""

    type: Literal["comment", "deleted", "formatted", "inserted", "moved_from", "moved_to"]
    """Type of revision"""

    author: Optional[str] = None
    """Revision author, when available"""

    end_index: Optional[int] = None
    """Exclusive end offset in final page markdown"""

    start_index: Optional[int] = None
    """Inclusive start offset in final page markdown"""

    target_spans: Optional[List[ItemsPageStructuredResultPageRevisionTargetSpan]] = None
    """Disconnected target spans, when present"""


class ItemsPageStructuredResultPage(BaseModel):
    """Successfully parsed page in structured items output."""

    items: List[ItemsPageStructuredResultPageItem]
    """List of structured items on the page"""

    page_height: float
    """Height of the page in points"""

    page_number: int
    """Page number of the document"""

    page_width: float
    """Width of the page in points"""

    success: Literal[True]
    """Success indicator"""

    parse_concerns: Optional[List[ItemsPageStructuredResultPageParseConcern]] = None
    """Quality concerns about page content outside any table (e.g.

    struck_text_not_marked, page_rows_not_in_output); absent when none were found
    """

    revisions: Optional[List[ItemsPageStructuredResultPageRevision]] = None
    """Extracted revisions and comments on the page"""


class ItemsPageFailedStructuredPage(BaseModel):
    error: str
    """Error message describing the failure"""

    page_number: int
    """Page number of the document"""

    success: Literal[False]
    """Failure indicator"""


ItemsPage: TypeAlias = Union[ItemsPageStructuredResultPage, ItemsPageFailedStructuredPage]


class Items(BaseModel):
    """Structured JSON result (if requested)"""

    pages: List[ItemsPage]
    """List of structured pages or failed page entries"""


class MarkdownPageMarkdownResultPageLineNumber(BaseModel):
    """Source line number linked to final page markdown."""

    end_index: int
    """Zero-based exclusive UTF-16 code-unit offset in final page markdown"""

    line_number: str
    """Printed source line number"""

    start_index: int
    """Zero-based inclusive UTF-16 code-unit offset in final page markdown"""


class MarkdownPageMarkdownResultPage(BaseModel):
    markdown: str
    """Markdown content of the page"""

    page_number: int
    """Page number of the document"""

    success: Literal[True]
    """Success indicator"""

    footer: Optional[str] = None
    """Footer of the page in markdown"""

    header: Optional[str] = None
    """Header of the page in markdown"""

    line_numbers: Optional[List[MarkdownPageMarkdownResultPageLineNumber]] = None
    """Printed line numbers linked to final page markdown"""


class MarkdownPageFailedMarkdownPage(BaseModel):
    error: str
    """Error message describing the failure"""

    page_number: int
    """Page number of the document"""

    success: Literal[False]
    """Failure indicator"""


MarkdownPage: TypeAlias = Union[MarkdownPageMarkdownResultPage, MarkdownPageFailedMarkdownPage]


class Markdown(BaseModel):
    """Markdown result (if requested)"""

    pages: List[MarkdownPage]
    """List of markdown pages or failed page entries"""


class MetadataPage(BaseModel):
    """Page-level metadata including confidence scores and presentation-specific data."""

    page_number: int
    """Page number of the document"""

    confidence: Optional[float] = None
    """Confidence score for the page parsing (0-1)"""

    cost_optimized: Optional[bool] = None
    """Whether cost-optimized parsing was used for the page"""

    original_orientation_angle: Optional[int] = None
    """Original orientation angle of the page in degrees"""

    printed_page_number: Optional[str] = None
    """Printed page number as it appears in the document"""

    slide_section_name: Optional[str] = None
    """Section name from presentation slides"""

    speaker_notes: Optional[str] = None
    """Speaker notes from presentation slides"""

    triggered_auto_mode: Optional[bool] = None
    """Whether auto mode was triggered for the page"""

    watermark: Optional[str] = None
    """Watermark text detected on the page (e.g., 'CONFIDENTIAL').

    Only reported on version 2026-09-28 or later of the cost_effective, agentic, and
    agentic_plus tiers
    """


class MetadataDocumentConfidenceBreakdown(BaseModel):
    """Coverage and worst-page details for document confidence."""

    min_page_score: float
    """Lowest confidence score among pages scored by the high-effort confidence judge"""

    scored_pages: int
    """Number of pages successfully scored by the high-effort confidence judge"""

    total_pages: int
    """Total number of pages in the parsed document"""


class MetadataDocument(BaseModel):
    """Document-level metadata information."""

    confidence: Optional[float] = None
    """
    Mean confidence score across pages scored by the high-effort confidence judge
    (0-1)
    """

    confidence_breakdown: Optional[MetadataDocumentConfidenceBreakdown] = None
    """Coverage and worst-page details for document confidence."""


class Metadata(BaseModel):
    """Result containing metadata (page level and general) for the parsed document."""

    pages: List[MetadataPage]
    """List of page metadata entries"""

    document: Optional[MetadataDocument] = None
    """Document-level metadata information."""


class ResultContentMetadata(BaseModel):
    """Metadata about a specific result type stored in S3."""

    size_bytes: int
    """Size of the result file in bytes"""

    exists: Optional[bool] = None
    """Whether the result file exists in S3"""

    presigned_url: Optional[str] = None
    """Presigned URL to download the result file"""


class TextPage(BaseModel):
    page_number: int
    """Page number of the document"""

    text: str
    """Plain text content of the page"""


class Text(BaseModel):
    """Plain text result (if requested)"""

    pages: List[TextPage]
    """List of text pages"""


class ParsingGetCompletionResponse(BaseModel):
    """Parse result response with job status and optional content or metadata.

    The job field is always included. Other fields are included based on expand parameters.
    """

    job: Job
    """Parse job status and metadata"""

    forms: Optional[Forms] = None
    """
    Beta: per-page form analysis results; node types the calling SDK predates are
    left out.
    """

    images_content_metadata: Optional[ImagesContentMetadata] = None
    """Metadata for all extracted images."""

    items: Optional[Items] = None
    """Structured JSON result (if requested)"""

    job_metadata: Optional[Dict[str, object]] = None
    """Job execution metadata (if requested)"""

    markdown: Optional[Markdown] = None
    """Markdown result (if requested)"""

    markdown_full: Optional[str] = None
    """Full raw markdown content (if requested)"""

    metadata: Optional[Metadata] = None
    """Result containing metadata (page level and general) for the parsed document."""

    raw_parameters: Optional[Dict[str, object]] = None

    result_content_metadata: Optional[Dict[str, ResultContentMetadata]] = None
    """Metadata including size, existence, and presigned URLs for result files"""

    text: Optional[Text] = None
    """Plain text result (if requested)"""

    text_full: Optional[str] = None
    """Full raw text content (if requested)"""


from .form import Form
from .list_item import ListItem
from .footer_item import FooterItem
from .header_item import HeaderItem
