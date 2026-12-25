# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["UserSetAccessParams", "ProjectRole"]


class UserSetAccessParams(TypedDict, total=False):
    organization_id: Required[str]

    organization_role: Optional[Literal["admin", "viewer_v2"]]
    """
    The member's role on the organization, which covers its projects as the role
    allows. Omit it to give project roles only.
    """

    project_roles: Iterable[ProjectRole]
    """The member's role on each project, beside any organization role."""


class ProjectRole(TypedDict, total=False):
    """A member's role on one project."""

    project_id: Required[str]
    """The project's ID."""

    role: Required[Literal["admin", "viewer_v2"]]
    """The role on that project."""
