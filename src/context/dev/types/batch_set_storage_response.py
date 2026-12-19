# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .storage import Storage
from .._models import BaseModel

__all__ = ["BatchSetStorageResponse", "KeyMetadata"]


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


class BatchSetStorageResponse(BaseModel):
    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    storage: Storage
    """Amazon S3 destination for batch results.

    Allow the Context.dev delivery role to use `s3:PutObject` on the prefix only
    when `aws:PrincipalTag/organization_id` equals your Context.dev organization ID.
    Results remain available from `GET /batch/{batch_id}/results` even if an upload
    fails.
    """

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""
