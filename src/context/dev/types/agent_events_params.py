# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AgentEventsParamsBase", "AgentEventsParamsNonStreaming", "AgentEventsParamsStreaming"]


class AgentEventsParamsBase(TypedDict, total=False):
    cursor: str
    """Fetch activity after this event in the requested order."""

    limit: int
    """Maximum events per page. A stream can send multiple pages."""

    order: Literal["asc", "desc"]
    """Use desc for newest first. Streams use asc."""

    last_event_id: Annotated[str, PropertyInfo(alias="Last-Event-ID")]
    """Resume a stream after the last event you processed.

    This header takes precedence over `cursor` when streaming.
    """


class AgentEventsParamsNonStreaming(AgentEventsParamsBase, total=False):
    stream: Literal[False]
    """Stream activity as server-sent events. Reconnect with Last-Event-ID."""


class AgentEventsParamsStreaming(AgentEventsParamsBase):
    stream: Required[Literal[True]]
    """Stream activity as server-sent events. Reconnect with Last-Event-ID."""


AgentEventsParams = Union[AgentEventsParamsNonStreaming, AgentEventsParamsStreaming]
