# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["GrantCreateParams"]


class GrantCreateParams(TypedDict, total=False):
    role: Required[Literal["admin", "viewer_v2"]]
    """The role to grant."""

    email: Optional[str]
    """A pending invitation's email address. Set this or `user_id`."""

    project_id: Optional[str]
    """The project to grant the role on.

    Omit it to grant the role on the organization.
    """

    user_id: Optional[str]
    """The member to grant the role to. Set this or `email`."""
