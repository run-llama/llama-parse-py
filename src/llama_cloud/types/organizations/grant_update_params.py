# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["GrantUpdateParams"]


class GrantUpdateParams(TypedDict, total=False):
    organization_id: Required[str]

    role: Required[Literal["admin", "viewer_v2"]]
    """The new role."""
