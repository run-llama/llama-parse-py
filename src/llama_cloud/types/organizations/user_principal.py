# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["UserPrincipal"]


class UserPrincipal(BaseModel):
    """A user who holds a grant."""

    user_id: str
    """The user's ID."""

    email: Optional[str] = None
    """The user's email address, when known."""

    type: Optional[Literal["user"]] = None
    """Always `user`."""
