# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AgentPreviewResponse", "Output", "OutputField", "FollowUp", "KeyMetadata"]


class OutputField(BaseModel):
    description: Optional[str] = None

    name: str

    phrase: Optional[str] = None
    """The matching phrase in the task, if present."""

    required: bool

    type: str


class Output(BaseModel):
    count: Optional[int] = None

    entity: Optional[str] = None

    fields: List[OutputField]

    type: Literal["answer", "list"]

    schema_: Optional[Dict[str, object]] = FieldInfo(alias="schema", default=None)
    """JSON Schema for one result, omitted for prose.

    Inferred schemas include every field in each result. Unknown values are null
    where the schema allows it.
    """


class FollowUp(BaseModel):
    action: Literal["answer", "expand", "enrich"]

    run_id: str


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


class AgentPreviewResponse(BaseModel):
    credit_ceiling: int
    """
    Maximum credits for the proposed output, effort and result limit, capped by
    `max_credits` if set. Actual usage can be lower.
    """

    output: Output

    planned_results: int

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    follow_up: Optional[FollowUp] = None

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""
