# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ProjectScope"]


class ProjectScope(BaseModel):
    """A grant held on one project."""

    project_id: str
    """The project's ID."""

    type: Optional[Literal["project"]] = None
    """Always `project`."""
