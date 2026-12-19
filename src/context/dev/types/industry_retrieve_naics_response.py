# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["IndustryRetrieveNaicsResponse", "Code", "KeyMetadata"]


class Code(BaseModel):
    code: str
    """NAICS code."""

    confidence: Literal["high", "medium", "low"]
    """How well this code fits the company."""

    name: str
    """Title of the NAICS code."""


class KeyMetadata(BaseModel):
    """Credits this request used and your remaining balance."""

    credits_consumed: int
    """Credits charged for this request."""

    credits_remaining: int
    """Credits your organization has left after this request."""

    burst: Optional[bool] = None
    """
    True when this request ran above the normal concurrency limit at 2× the usual
    credit cost.
    """


class IndustryRetrieveNaicsResponse(BaseModel):
    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    codes: Optional[List[Code]] = None
    """NAICS codes for the company."""

    domain: Optional[str] = None
    """Domain of the company."""

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""

    partial: Optional[bool] = None
    """`true` when time ran out, so only the results that finished are included."""

    status: Optional[str] = None
    """Always `ok` on success."""

    type: Optional[str] = None
    """Always `naics`."""
