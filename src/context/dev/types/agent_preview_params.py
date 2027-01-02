# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["AgentPreviewParams", "FollowUp", "Output"]


class AgentPreviewParams(TypedDict, total=False):
    task: Required[str]
    """What to find or answer, in plain language, up to 10,000 characters."""

    effort: Literal["fast", "ultra", "max"]
    """How much work goes into each result.

    Choose `fast` for speed and lower cost or `max` for deeper research.
    """

    follow_up: FollowUp
    """Continue a finished run in this workspace.

    Ask a question, find more matches or enrich each prior result.
    """

    inputs: SequenceNotStr[Union[str, Dict[str, Union[str, float, bool, None]]]]
    """Research each supplied name, URL or flat object independently, in order.

    Provide up to 100 subjects, 4 KiB each and 64 KiB total. Omit output.count.
    """

    max_credits: int
    """Maximum credits for the run.

    Each verified result costs at least one credit. If this cap stops the run before
    it finishes, its status is `incomplete`.
    """

    output: Output
    """Choose an answer or list and define the fields of each result.

    Omit to infer from the task. A count or entity implies a list.
    """


class FollowUp(TypedDict, total=False):
    """Continue a finished run in this workspace.

    Ask a question, find more matches or enrich each prior result.
    """

    run_id: Required[str]
    """Finished run in this organization with verified results.

    Each follow-up starts a new run with an independent spending limit.
    """

    action: Literal["answer", "expand", "enrich"]
    """Inferred by default.

    Ask one question, expand a discovery list with additional matches, or enrich
    every previous row. Enriching more than 50 rows requires max_credits.
    """


class Output(TypedDict, total=False):
    """Choose an answer or list and define the fields of each result.

    Omit to infer from the task. A count or entity implies a list.
    """

    count: int
    """Number of distinct matches to discover.

    A short run returns incomplete. Without a requested count, complete lists use an
    estimated limit (1000 if unknown) and other lists default to 10. These limits
    are ceilings, not targets.
    """

    entity: str
    """The subject of one list row.

    Pass the entity from preview to keep the same grouping. Use company for one row
    per organization.
    """

    schema: Dict[str, object]
    """JSON Schema for one result’s `data`.

    Use a top-level object even for lists. Explicit answer and list runs without a
    schema return Markdown.
    """

    type: Literal["auto", "answer", "list"]
    """Defaults to `auto`, which infers the output and fields from the task.

    Set `answer` for one response or `list` for separate records.
    """
