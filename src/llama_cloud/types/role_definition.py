# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["RoleDefinition"]


class RoleDefinition(BaseModel):
    """A role a grant can hold at one scope, and what it allows."""

    assignable: bool
    """Whether new grants may use this role.

    Older roles are reported but not assignable.
    """

    name: Literal["admin", "agent_viewer", "viewer", "viewer_v2"]
    """The role's name."""

    permissions: List[
        Literal[
            "org:member:manage",
            "org:read",
            "org:write",
            "project:api_key:manage",
            "project:create",
            "project:extract:manage",
            "project:job:write",
            "project:read",
            "project:write",
            "token_vault_app:manage",
        ]
    ]
    """What a holder of this role may do at this scope."""

    scope_type: Literal["organization", "project"]
    """Whether the role is held on an organization or a project."""
