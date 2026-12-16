# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["RetrieverListPaginatedParams"]


class RetrieverListPaginatedParams(TypedDict, total=False):
    include_total: bool
    """Include `total_size`, the count of matching items.

    Adds latency, so leave it off unless you need it.
    """

    name: Optional[str]

    organization_id: Optional[str]

    page_size: int
    """Number of items per page"""

    page_token: Optional[str]
    """Cursor from the previous page's `next_page_token`."""

    project_id: Optional[str]
