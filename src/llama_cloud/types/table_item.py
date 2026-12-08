# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal

from .b_box import BBox
from .._models import BaseModel

__all__ = ["TableItem", "CellStyle", "CellStyleRun", "ParseConcern"]


class CellStyleRun(BaseModel):
    """One run of a rich-text spreadsheet cell: its text and the font it shows."""

    text: str
    """The run's text"""

    bold: Optional[bool] = None
    """Bold text"""

    color: Optional[str] = None
    """Text color as lowercase #rrggbb, when not the default black"""

    italic: Optional[bool] = None
    """Italic text"""

    strikethrough: Optional[bool] = None
    """Struck-through text"""

    underline: Optional[bool] = None
    """Underlined text"""


class CellStyle(BaseModel):
    """A styled spreadsheet cell: the facts that differ from Excel's default look."""

    cell: str
    """Cell address in the sheet, e.g. 'B3'"""

    background_color: Optional[str] = None
    """Cell fill color as lowercase #rrggbb, when the cell is filled"""

    bold: Optional[bool] = None
    """Bold text"""

    color: Optional[str] = None
    """Text color as lowercase #rrggbb, when not the default black"""

    italic: Optional[bool] = None
    """Italic text"""

    runs: Optional[List[CellStyleRun]] = None
    """A rich-text cell's runs, in order, when parts of its text differ in look"""

    strikethrough: Optional[bool] = None
    """Struck-through text"""

    underline: Optional[bool] = None
    """Underlined text"""


class ParseConcern(BaseModel):
    details: str
    """Human-readable details about the concern"""

    type: str
    """Type of parse concern (e.g.

    header_value_type_mismatch, inconsistent_row_cell_count)
    """


class TableItem(BaseModel):
    csv: str
    """CSV representation of the table"""

    html: str
    """HTML representation of the table"""

    md: str
    """Markdown representation preserving formatting"""

    rows: List[List[Union[str, float, None]]]
    """Table data as array of arrays (string, number, or null)"""

    bbox: Optional[List[BBox]] = None
    """List of bounding boxes"""

    cell_styles: Optional[List[CellStyle]] = None
    """
    Spreadsheet tables with input_options.spreadsheet.extract_cell_styles: each
    styled cell by address, with its text and background colors
    """

    description: Optional[str] = None
    """
    Agentic Max: a short generated description of the table or of the chart it was
    transcribed from. Model-written, not printed on the page; absent when not
    generated
    """

    merged_from_pages: Optional[List[int]] = None
    """
    List of page numbers with tables that were merged into this table (e.g., [1, 2,
    3, 4])
    """

    merged_into_page: Optional[int] = None
    """Populated when merged into another table.

    Page number where the full merged table begins (used on empty tables).
    """

    parse_concerns: Optional[List[ParseConcern]] = None
    """
    Quality concerns detected during table extraction, indicating the table may have
    issues
    """

    type: Optional[Literal["table"]] = None
    """Table item type"""
