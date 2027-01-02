# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from .._utils import PropertyInfo
from .._models import BaseModel

__all__ = [
    "AgentCreateResponse",
    "Failure",
    "Output",
    "OutputAgentPendingOutput",
    "OutputAgentAnswerOutput",
    "OutputAgentListOutput",
    "OutputAgentListOutputItem",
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


class OutputAgentAnswerOutput(BaseModel):
    data: Union[str, Dict[str, object], None] = None
    """The answer, or null when no answer is available."""

    sources: List[str]
    """
    URLs this result came from: the pages it was read on, or the website and
    profiles of the company or person it describes.
    """

    type: Literal["answer"]

    coverage_warning: Optional[str] = None
    """
    Warns about missing details for a named subject or limited coverage in a
    follow-up, including sampled or shortened rows.
    """

    schema_: Optional[Dict[str, object]] = FieldInfo(alias="schema", default=None)
    """Stored schema when include_schema=true."""


class OutputAgentListOutputItem(BaseModel):
    data: Union[str, Dict[str, object], None] = None
    """
    An object matching the supplied or inferred schema, or Markdown for unstructured
    results.
    """

    sources: List[str]
    """
    URLs this result came from: the pages it was read on, or the website and
    profiles of the company or person it describes.
    """

    coverage_warning: Optional[str] = None
    """
    Warns about missing details for a named subject or limited coverage in a
    follow-up, including sampled or shortened rows.
    """

    input_index: Optional[int] = None
    """
    Zero-based position in inputs, or in the previous run’s results for an
    enrichment.
    """

    reason: Optional[Literal["unverified", "research_failed"]] = None
    """Why a subject or enrichment returned null.

    Unverified results lack sufficient evidence. Research failures can be retried.
    """


class OutputAgentListOutput(BaseModel):
    count: Optional[int] = None
    """
    Discovery target, or null for open-ended lists, supplied inputs and enrichments.
    """

    has_more: bool
    """Whether more results are available now."""

    items: List[OutputAgentListOutputItem]
    """
    Results in input order for supplied subjects, previous result order for
    enrichment, or discovery order for matches. Additional source links can be added
    as research continues.
    """

    next_cursor: Optional[str] = None
    """Pass as `cursor` to get the results after this page.

    `null` once the run has ended and none remain.
    """

    total: int
    """Available rows across all pages, including unresolved positions."""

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

    schema_: Optional[Dict[str, object]] = FieldInfo(alias="schema", default=None)
    """Stored schema when include_schema=true."""


Output: TypeAlias = Annotated[
    Union[OutputAgentPendingOutput, OutputAgentAnswerOutput, OutputAgentListOutput], PropertyInfo(discriminator="type")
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


class AgentCreateResponse(BaseModel):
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

    webhook_secret: Optional[str] = None
    """Secret for verifying `X-Context-Signature` on this run's webhook.

    Returned only here and only when a webhook is set, so store it.
    """
