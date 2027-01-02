# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "AgentEvent",
    "UnionMember0",
    "UnionMember1",
    "UnionMember2",
    "UnionMember3",
    "UnionMember4",
    "UnionMember5",
    "UnionMember6",
    "UnionMember7",
    "UnionMember8",
    "UnionMember9",
]


class UnionMember0(BaseModel):
    id: str

    created_at: datetime

    type: Literal["run.queued"]


class UnionMember1(BaseModel):
    id: str

    created_at: datetime

    type: Literal["run.started"]


class UnionMember2(BaseModel):
    id: str

    created_at: datetime

    type: Literal["run.cancelling"]


class UnionMember3(BaseModel):
    id: str

    created_at: datetime

    scope: Literal["web", "companies", "people"]

    type: Literal["search.started"]


class UnionMember4(BaseModel):
    id: str

    candidates: int

    created_at: datetime

    scope: Literal["web", "companies", "people"]

    type: Literal["search.completed"]


class UnionMember5(BaseModel):
    id: str

    created_at: datetime

    domain: str

    type: Literal["source.read"]


class UnionMember6(BaseModel):
    id: str

    created_at: datetime

    type: Literal["research.started"]


class UnionMember7(BaseModel):
    id: str

    count: int

    created_at: datetime

    type: Literal["results.checking"]


class UnionMember8(BaseModel):
    id: str

    added: int

    created_at: datetime

    credits_used: int

    duplicates: int

    result_count: int

    type: Literal["results.updated"]


class UnionMember9(BaseModel):
    id: str

    created_at: datetime

    credits_used: int

    result_count: int

    status: Literal["completed", "incomplete", "cancelled", "failed"]

    type: Literal["run.finished"]

    incomplete_reason: Optional[Literal["credit_limit", "insufficient_results"]] = None


AgentEvent: TypeAlias = Union[
    UnionMember0,
    UnionMember1,
    UnionMember2,
    UnionMember3,
    UnionMember4,
    UnionMember5,
    UnionMember6,
    UnionMember7,
    UnionMember8,
    UnionMember9,
]
