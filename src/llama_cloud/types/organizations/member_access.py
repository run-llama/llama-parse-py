# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .grant import Grant
from ..._models import BaseModel

__all__ = ["MemberAccess"]


class MemberAccess(BaseModel):
    """The grants a member holds in an organization after their access was set."""

    grants: List[Grant]
    """
    The member's grants, newest first: one per role in the request, so at most 1001.
    """

    user_id: str
    """The member's user ID."""
