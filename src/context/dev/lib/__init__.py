"""Generator-safe extensions. Stainless does not overwrite this package."""

from .metadata import RateLimitInfo, ParsedAPIError, parse_api_error, parse_rate_limit_headers

__all__ = [
    "ParsedAPIError",
    "RateLimitInfo",
    "parse_api_error",
    "parse_rate_limit_headers",
]
