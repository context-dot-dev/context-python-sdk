# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "UtilityPrefetchParams",
    "Identifier",
    "IdentifierUtilityPrefetchDomainIdentifier",
    "IdentifierUtilityPrefetchEmailIdentifier",
    "TimeoutOpts",
]


class UtilityPrefetchParams(TypedDict, total=False):
    identifier: Required[Identifier]
    """Domain or work email to prefetch. Provide exactly one."""

    type: Required[Literal["brand", "styleguide"]]
    """What to prefetch.

    `brand` covers everything `POST /brand` returns; `styleguide` covers only the
    styleguide.
    """

    policies: SequenceNotStr[str]
    """IDs of access policies to apply.

    A URL must pass all of them. Access policies must be enabled for your
    organization.
    """

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and logs by them in the dashboard or with `GET /org/logs`.
    """

    timeout_opts: Annotated[TimeoutOpts, PropertyInfo(alias="timeoutOpts")]
    """Time limit for the request. It fails with 408 when time runs out."""


class IdentifierUtilityPrefetchDomainIdentifier(TypedDict, total=False):
    """Prefetch by domain."""

    domain: Required[str]
    """Domain to prefetch, such as `stripe.com`."""


class IdentifierUtilityPrefetchEmailIdentifier(TypedDict, total=False):
    """Prefetch by work email. Context.dev uses the email's domain."""

    email: Required[str]
    """Work email whose domain to prefetch.

    Free and disposable email providers return 422.
    """


Identifier: TypeAlias = Union[IdentifierUtilityPrefetchDomainIdentifier, IdentifierUtilityPrefetchEmailIdentifier]


class TimeoutOpts(TypedDict, total=False):
    """Time limit for the request. It fails with 408 when time runs out."""

    milliseconds: Required[int]
    """Time limit in milliseconds."""

    behavior: Literal["fail"]
    """Only `fail` is supported: the request returns 408 at the deadline."""
