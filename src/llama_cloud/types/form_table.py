# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, List, Union, Optional
from typing_extensions import Literal, TypeAlias, TypeAliasType

from .b_box import BBox
from .._compat import PYDANTIC_V1
from .._models import BaseModel

__all__ = [
    "FormTable",
    "Row",
    "Grounding",
    "GroundingID",
    "GroundingIDLine",
    "GroundingIDLineWord",
    "GroundingIDLineWordChar",
    "GroundingColumn",
    "GroundingColumnLine",
    "GroundingColumnLineWord",
    "GroundingColumnLineWordChar",
    "GroundingLabel",
    "GroundingLabelLine",
    "GroundingLabelLineWord",
    "GroundingLabelLineWordChar",
    "GroundingRow",
    "GroundingRowLine",
    "GroundingRowLineWord",
    "GroundingRowLineWordChar",
]

if TYPE_CHECKING or not PYDANTIC_V1:
    Row = TypeAliasType("Row", Union[str, "FormTableCellItems", None])
else:
    Row: TypeAlias = Union[str, "FormTableCellItems", None]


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


class GroundingColumnLineWordChar(BaseModel):
    """One grounded character: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Character bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""


class GroundingColumnLineWord(BaseModel):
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

    chars: Optional[List[GroundingColumnLineWordChar]] = None
    """
    Per-character grounding within the word, present when `granular_bboxes` includes
    'char' (Agentic Plus only). Boxes follow the glyph advances when available,
    otherwise they divide the word box evenly.
    """


class GroundingColumnLine(BaseModel):
    """One grounded line of text with an optional per-word breakdown."""

    bbox: BBox
    """Line bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    words: Optional[List[GroundingColumnLineWord]] = None
    """Per-word grounding within the line, when available"""


class GroundingColumn(BaseModel):
    """
    Supported text with half-open UTF-8 byte spans into the complete property string.
    """

    lines: List[GroundingColumnLine]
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


class GroundingRowLineWordChar(BaseModel):
    """One grounded character: a `[start, end)` span in the source text and its bbox."""

    bbox: BBox
    """Character bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""


class GroundingRowLineWord(BaseModel):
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

    chars: Optional[List[GroundingRowLineWordChar]] = None
    """
    Per-character grounding within the word, present when `granular_bboxes` includes
    'char' (Agentic Plus only). Boxes follow the glyph advances when available,
    otherwise they divide the word box evenly.
    """


class GroundingRowLine(BaseModel):
    """One grounded line of text with an optional per-word breakdown."""

    bbox: BBox
    """Line bounding box"""

    span: List[object]
    """`[start, end)` UTF-8 byte span in the complete source property string"""

    words: Optional[List[GroundingRowLineWord]] = None
    """Per-word grounding within the line, when available"""


class GroundingRow(BaseModel):
    """
    Supported text with half-open UTF-8 byte spans into the complete property string.
    """

    lines: List[GroundingRowLine]
    """Supported lines.

    Word requests include supported words; gaps are valid. Boxes use final page
    coordinates and optional local rotation r.
    """

    bbox: Optional[BBox] = None
    """Bounding box with coordinates and optional metadata."""


class Grounding(BaseModel):
    """Scalar text grounding aligned with the table's columns and ragged rows."""

    id: Optional[GroundingID] = None
    """
    Supported text with half-open UTF-8 byte spans into the complete property
    string.
    """

    columns: Optional[List[GroundingColumn]] = None
    """Column text grounding in source order; blank slots have empty lines"""

    label: Optional[GroundingLabel] = None
    """
    Supported text with half-open UTF-8 byte spans into the complete property
    string.
    """

    rows: Optional[List[List[GroundingRow]]] = None
    """
    Scalar cell text grounding aligned with rows; blank and structured slots have
    empty lines. Structured children carry their own grounding.
    """


class FormTable(BaseModel):
    """
    A fillable grid printed on the form: repeating records or a row-by-column matrix.
    """

    rows: List[List[Optional[Row]]]
    """
    Table cells: a verbatim string, null for a printed-but-blank cell, or an object
    holding the cell's own form nodes
    """

    id: Optional[str] = None
    """Identifier printed on the form, if any"""

    bbox: Optional[List[BBox]] = None
    """Bounding boxes of the table's fillable regions on the page."""

    columns: Optional[List[str]] = None
    """Printed column headers in order, if any"""

    grounding: Optional[Grounding] = None
    """Scalar text grounding aligned with the table's columns and ragged rows."""

    html: Optional[str] = None
    """HTML representation of the table, as a regular table item has."""

    label: Optional[str] = None
    """Printed table caption, if any"""

    markdown_span: Optional[List[object]] = None
    """
    `[start, end)` UTF-8 byte offsets of the table caption in its page's `markdown`
    string, on some Agentic Plus jobs from version 2026-11-19. Absent on other jobs
    and when it has no place in the markdown
    """

    type: Optional[Literal["table"]] = None
    """Form table node"""


from .form_table_cell_items import FormTableCellItems
