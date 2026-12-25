# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["InvitePrincipal"]


class InvitePrincipal(BaseModel):
    """A pending invitation that holds a grant until someone accepts it."""

    email: str
    """The email address the invitation was sent to."""

    type: Optional[Literal["invite"]] = None
    """Always `invite`."""
