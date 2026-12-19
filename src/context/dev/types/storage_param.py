# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["StorageParam"]


class StorageParam(TypedDict, total=False):
    """Amazon S3 destination for batch results.

    Allow the Context.dev delivery role to use `s3:PutObject` on the prefix only when `aws:PrincipalTag/organization_id` equals your Context.dev organization ID. Results remain available from `GET /batch/{batch_id}/results` even if an upload fails.
    """

    type: Required[Literal["s3"]]
    """Destination service for batch result files."""

    url: Required[str]
    """S3 bucket and optional prefix.

    Each gzipped NDJSON file is written under the batch ID, for example
    `s3://my-bucket/context-dev/batch_9f2c8a/part-0.ndjson.gz`.
    """
