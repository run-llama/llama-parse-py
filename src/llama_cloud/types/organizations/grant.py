# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from ..._utils import PropertyInfo
from ..._models import BaseModel
from .project_scope import ProjectScope
from .user_principal import UserPrincipal
from .invite_principal import InvitePrincipal
from .organization_scope import OrganizationScope

__all__ = ["Grant", "Principal", "Scope"]

Principal: TypeAlias = Annotated[Union[InvitePrincipal, UserPrincipal], PropertyInfo(discriminator="type")]

Scope: TypeAlias = Annotated[Union[OrganizationScope, ProjectScope], PropertyInfo(discriminator="type")]


class Grant(BaseModel):
    """A role one principal holds on an organization or one of its projects."""

    id: str
    """The grant's ID."""

    created_at: datetime
    """When the grant was created."""

    principal: Principal
    """Who holds the role."""

    role: Literal["admin", "agent_viewer", "viewer", "viewer_v2"]
    """The role held."""

    scope: Scope
    """Where the role is held."""

    updated_at: datetime
    """When the grant last changed."""
