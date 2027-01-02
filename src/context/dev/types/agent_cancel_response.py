# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel

__all__ = [
    "AgentCancelResponse",
    "Failure",
    "Output",
    "OutputAgentPendingOutput",
    "OutputAgentAnswerSummary",
    "OutputAgentListSummary",
    "Progress",
    "Usage",
    "FollowUp",
    "KeyMetadata",
]


class Failure(BaseModel):
    """Why the run failed. `null` unless `status` is `failed`."""

    code: str
    """Machine-readable failure code."""

    message: str
    """Human-readable explanation of the failure."""


class OutputAgentPendingOutput(BaseModel):
    """The workflow has not resolved the output yet.

    Check run status for cancellation or planning failure.
    """

    type: Literal["auto"]


class OutputAgentAnswerSummary(BaseModel):
    type: Literal["answer"]


class OutputAgentListSummary(BaseModel):
    count: Optional[int] = None
    """
    Discovery target, or null for open-ended lists, supplied inputs and enrichments.
    """

    type: Literal["list"]

    coverage_warning: Optional[str] = None
    """
    Present when a completed list is empty or more than half of requested detail
    cells are missing across published rows.
    """

    entity: Optional[str] = None
    """The subject of one list row.

    Pass the entity from preview to keep the same grouping. Use company for one row
    per organization.
    """


Output: TypeAlias = Annotated[
    Union[OutputAgentPendingOutput, OutputAgentAnswerSummary, OutputAgentListSummary],
    PropertyInfo(discriminator="type"),
]


class Progress(BaseModel):
    completed: int
    """Number of available results, including unresolved input positions."""

    total: Optional[int] = None
    """Planned result limit, or null if automatic planning has not completed."""


class Usage(BaseModel):
    credits: int
    """Credits charged so far, including metered research on unresolved inputs."""

    max_credits: Optional[int] = None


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


class AgentCancelResponse(BaseModel):
    id: str
    """Unique ID of the run."""

    completed_at: Optional[datetime] = None
    """When the run reached a final status. `null` until then."""

    created_at: datetime
    """When the run was created."""

    effort: Literal["fast", "ultra", "max"]

    failure: Optional[Failure] = None
    """Why the run failed. `null` unless `status` is `failed`."""

    output: Output
    """The workflow has not resolved the output yet.

    Check run status for cancellation or planning failure.
    """

    progress: Progress

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    status: Literal["queued", "running", "cancelling", "completed", "incomplete", "cancelled", "failed"]
    """`queued` and `running` are in progress, and `cancelling` is stopping.

    `completed` finished, `incomplete` ran out of credits or fell short of the
    requested count, and `cancelled` and `failed` ended early. A run keeps its
    results however it ends.
    """

    tags: List[str]
    """Tags set when the run was started."""

    task: str
    """The task as submitted."""

    usage: Usage

    follow_up: Optional[FollowUp] = None

    incomplete_reason: Optional[Literal["credit_limit", "insufficient_results"]] = None
    """
    For incomplete runs, `credit_limit` means the credit cap or available balance
    stopped the run. `insufficient_results` means the agent could not find enough
    supported matches for the requested list size.
    """

    input_count: Optional[int] = None
    """Number of subjects supplied by the caller."""

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""
