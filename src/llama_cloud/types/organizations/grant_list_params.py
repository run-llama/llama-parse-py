# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

__all__ = ["GrantListParams"]


class GrantListParams(TypedDict, total=False):
    email: Optional[str]
    """Only this pending invitation's grants."""

    include_total: bool
    """Include `total_size`, the count of matching items.

    Adds latency, so leave it off unless you need it.
    """

    page_size: int
    """Number of items per page"""

    page_token: Optional[str]
    """Cursor from the previous page's `next_page_token`."""

    project_id: Optional[str]
    """Only grants on this project."""

    scope_type: Optional[Literal["organization", "project"]]
    """Only grants on the organization, or only grants on its projects."""

    user_id: Optional[str]
    """Only this user's grants."""
