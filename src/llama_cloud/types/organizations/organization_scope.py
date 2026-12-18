# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["OrganizationScope"]


class OrganizationScope(BaseModel):
    """A grant held on an organization, which covers its projects as its role allows."""

    organization_id: str
    """The organization's ID."""

    type: Optional[Literal["organization"]] = None
    """Always `organization`."""
