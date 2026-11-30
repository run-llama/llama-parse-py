# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias, TypeAliasType

from pydantic import Field as FieldInfo

from .b_box import BBox
from .._utils import PropertyInfo
from .._compat import PYDANTIC_V1
from .._models import BaseModel
from .form_text import FormText

__all__ = [
    "FormField",
    "Grounding",
    "GroundingID",
    "GroundingIDLine",
    "GroundingIDLineWord",
    "GroundingIDLineWordChar",
    "GroundingLabel",
    "GroundingLabelLine",
    "GroundingLabelLineWord",
    "GroundingLabelLineWordChar",
    "GroundingValue",
    "GroundingValueLine",
    "GroundingValueLineWord",
    "GroundingValueLineWordChar",
    "ValueItem",
]


class GroundingIDLineWordChar(BaseModel):
    """One grounded character: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Character bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""


class GroundingIDLineWord(BaseModel):
    """One grounded word: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Word bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    char_geometry: Optional[Literal["glyph_advances"]] = None
    """
    Set to 'glyph_advances' when supplied glyph advances positioned every character
    box. An absent marker leaves the positioning method unknown. Older outputs can
    omit it, and joined words can combine glyph-positioned and interpolated boxes.
    """

    chars: Optional[List[GroundingIDLineWordChar]] = None
    """
    Per-character grounding within the word, present when `granular_bboxes` includes
    'char' (Agentic Plus only). Boxes follow the glyph advances when available,
    otherwise they divide the word box evenly.
    """


class GroundingIDLine(BaseModel):
    """One grounded line of text with an optional per-word breakdown."""

    bbox: BBox
    """Line bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    words: Optional[List[GroundingIDLineWord]] = None
    """Per-word grounding within the line, when available"""


class GroundingID(BaseModel):
    """
    Supported text with half-open UTF-8 byte spans into the complete property string.
    """

    lines: List[GroundingIDLine]
    """Supported lines.

    Word requests include supported words; gaps are valid. Boxes use final page
    coordinates and optional local rotation r.
    """

    bbox: Optional[BBox] = None
    """Bounding box with coordinates and optional metadata."""


class GroundingLabelLineWordChar(BaseModel):
    """One grounded character: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Character bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""


class GroundingLabelLineWord(BaseModel):
    """One grounded word: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Word bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    char_geometry: Optional[Literal["glyph_advances"]] = None
    """
    Set to 'glyph_advances' when supplied glyph advances positioned every character
    box. An absent marker leaves the positioning method unknown. Older outputs can
    omit it, and joined words can combine glyph-positioned and interpolated boxes.
    """

    chars: Optional[List[GroundingLabelLineWordChar]] = None
    """
    Per-character grounding within the word, present when `granular_bboxes` includes
    'char' (Agentic Plus only). Boxes follow the glyph advances when available,
    otherwise they divide the word box evenly.
    """


class GroundingLabelLine(BaseModel):
    """One grounded line of text with an optional per-word breakdown."""

    bbox: BBox
    """Line bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    words: Optional[List[GroundingLabelLineWord]] = None
    """Per-word grounding within the line, when available"""


class GroundingLabel(BaseModel):
    """
    Supported text with half-open UTF-8 byte spans into the complete property string.
    """

    lines: List[GroundingLabelLine]
    """Supported lines.

    Word requests include supported words; gaps are valid. Boxes use final page
    coordinates and optional local rotation r.
    """

    bbox: Optional[BBox] = None
    """Bounding box with coordinates and optional metadata."""


class GroundingValueLineWordChar(BaseModel):
    """One grounded character: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Character bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""


class GroundingValueLineWord(BaseModel):
    """One grounded word: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Word bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    char_geometry: Optional[Literal["glyph_advances"]] = None
    """
    Set to 'glyph_advances' when supplied glyph advances positioned every character
    box. An absent marker leaves the positioning method unknown. Older outputs can
    omit it, and joined words can combine glyph-positioned and interpolated boxes.
    """

    chars: Optional[List[GroundingValueLineWordChar]] = None
    """
    Per-character grounding within the word, present when `granular_bboxes` includes
    'char' (Agentic Plus only). Boxes follow the glyph advances when available,
    otherwise they divide the word box evenly.
    """


class GroundingValueLine(BaseModel):
    """One grounded line of text with an optional per-word breakdown."""

    bbox: BBox
    """Line bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    words: Optional[List[GroundingValueLineWord]] = None
    """Per-word grounding within the line, when available"""


class GroundingValue(BaseModel):
    """
    Supported text with half-open UTF-8 byte spans into the complete property string.
    """

    lines: List[GroundingValueLine]
    """Supported lines.

    Word requests include supported words; gaps are valid. Boxes use final page
    coordinates and optional local rotation r.
    """

    bbox: Optional[BBox] = None
    """Bounding box with coordinates and optional metadata."""


class Grounding(BaseModel):
    """
    Optional grounding for a field's printed text; boolean states have no text spans.
    """

    id: Optional[GroundingID] = None
    """
    Supported text with half-open UTF-8 byte spans into the complete property
    string.
    """

    label: Optional[GroundingLabel] = None
    """
    Supported text with half-open UTF-8 byte spans into the complete property
    string.
    """

    value: Optional[GroundingValue] = None
    """
    Supported text with half-open UTF-8 byte spans into the complete property
    string.
    """


if TYPE_CHECKING or not PYDANTIC_V1:
    ValueItem = TypeAliasType(
        "ValueItem",
        Annotated[Union["FormField", "FormSection", "FormTable", FormText], PropertyInfo(discriminator="type")],
    )
else:
    ValueItem: TypeAlias = Annotated[
        Union["FormField", "FormSection", "FormTable", FormText], PropertyInfo(discriminator="type")
    ]


class FormField(BaseModel):
    """
    One labeled form entry: a text input, checkbox, select group, or signature line.
    """

    field: Literal["checkbox", "multi_select", "signature", "single_select", "text"]
    """
    Kind of entry: text (any free-text input), checkbox, single_select,
    multi_select, or signature
    """

    id: Optional[str] = None
    """Field number/letter printed on the form (e.g. '1a'), if any"""

    bbox: Optional[List[BBox]] = None
    """Bounding boxes of the field's fillable area on the page."""

    grounding: Optional[Grounding] = None
    """
    Optional grounding for a field's printed text; boolean states have no text
    spans.
    """

    is_empty: Optional[bool] = FieldInfo(alias="isEmpty", default=None)
    """True for a printed-but-blank text field (mutually exclusive with value)"""

    label: Optional[str] = None
    """Printed field caption, if any"""

    label_markdown_span: Optional[List[object]] = None
    """
    `[start, end)` UTF-8 byte offsets of the field's printed caption (a table cell's
    column header) in its page's `markdown` string, on some Agentic Plus jobs from
    version 2026-11-19. Absent on other jobs and when it has no place in the
    markdown
    """

    markdown_span: Optional[List[object]] = None
    """
    `[start, end)` UTF-8 byte offsets of the field's value in its page's `markdown`
    string, on some Agentic Plus jobs from version 2026-11-19. A checkbox covers its
    `[x]` or `[ ]`, and a blank table cell covers the whole cell. Absent on other
    jobs and when the value has no place in the markdown
    """

    type: Optional[Literal["field"]] = None
    """Form field node"""

    value: Union[str, bool, None] = None
    """
    Entered content: verbatim text for text fields, or a boolean for checkbox
    (checked) and signature (signed). Absent on blank text fields and on select
    groups
    """

    value_items: Optional[List[ValueItem]] = FieldInfo(alias="valueItems", default=None)
    """Options of a single_select/multi_select group (only on select fields)"""


from .form_table import FormTable
from .form_section import FormSection
