# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["ParseHandleResponse", "KeyMetadata"]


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


class ParseHandleResponse(BaseModel):
    markdown: str
    """The file content as GitHub Flavored Markdown."""

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    success: Literal[True]
    """Always `true` for a successful parse."""

    type: Literal[
        "warc",
        "text",
        "markdown",
        "html",
        "xml",
        "csv",
        "tsv",
        "yaml",
        "python",
        "java",
        "javascript",
        "json",
        "jsonl",
        "php",
        "shell",
        "ruby",
        "typescript",
        "rtf",
        "srt",
        "css",
        "scss",
        "less",
        "stylus",
        "sass",
        "svg",
        "pdf",
        "docx",
        "doc",
        "xlsx",
        "xls",
        "pptx",
        "ppt",
        "jpg",
        "png",
        "gif",
        "bmp",
        "tiff",
        "webp",
        "ppm",
        "pbm",
        "pgm",
        "pnm",
    ]
    """File type the input was parsed as."""

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""
