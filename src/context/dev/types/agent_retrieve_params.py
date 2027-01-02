# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["AgentRetrieveParams"]


class AgentRetrieveParams(TypedDict, total=False):
    cursor: str
    """`next_cursor` from an earlier response, to get only the results after it.

    Omit to start from the first result.
    """

    include_inputs: bool
    """Include the original subjects to edit or repeat this run."""

    include_schema: bool
    """Include the original output schema for a structured run."""

    limit: int
    """Maximum number of results to return."""
