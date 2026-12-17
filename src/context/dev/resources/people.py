# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable
from typing_extensions import Literal, overload

import httpx

from ..types import person_enrich_params, person_search_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import required_args, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.person_enrich_response import PersonEnrichResponse
from ..types.person_search_response import PersonSearchResponse

__all__ = ["PeopleResource", "AsyncPeopleResource"]


class PeopleResource(SyncAPIResource):
    """
    Search 1 billion people, or turn a work email or profile URL into a full professional profile.
    """

    @cached_property
    def with_raw_response(self) -> PeopleResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return PeopleResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PeopleResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return PeopleResourceWithStreamingResponse(self)

    def enrich(
        self,
        *,
        company: person_enrich_params.Company | Omit = omit,
        education: Iterable[person_enrich_params.Education] | Omit = omit,
        email: str | Omit = omit,
        location: person_enrich_params.Location | Omit = omit,
        name: person_enrich_params.Name | Omit = omit,
        social_urls: SequenceNotStr[str] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: person_enrich_params.TimeoutOpts | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonEnrichResponse:
        """
        Turn a work email, profile URL, or name into a full professional profile, with
        work history, education, and a match score from 0 to 100.

        You always get the best candidate, even a weak one, so set a score threshold.
        `not_found` results are free.

        Args:
          company: Company associated with the person. Send a `name`, a `domain`, or both.

          education: Education history to help distinguish people with similar names.

          email: Work email address of the person. Free and disposable email providers
              return 422.

          location: Location associated with the person. Send at least one of `city`, `region`, or
              `country`.

          name: Name of the person. Without an email or profile URL, send `first`, `last`, and
              `company`, `education`, or `location`.

          social_urls: Public profile URLs for the person. One is enough to identify them.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          timeout_opts: How long to wait, and what to return when time runs out.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/people/enrich",
            body=maybe_transform(
                {
                    "company": company,
                    "education": education,
                    "email": email,
                    "location": location,
                    "name": name,
                    "social_urls": social_urls,
                    "tags": tags,
                    "timeout_opts": timeout_opts,
                    "zdr": zdr,
                },
                person_enrich_params.PersonEnrichParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonEnrichResponse,
        )

    @overload
    def search(
        self,
        *,
        query: str,
        cursor: str | Omit = omit,
        filters: person_search_params.SemanticFilters | Omit = omit,
        mode: Literal["fast", "ultra"] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        type: Literal["semantic"] | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonSearchResponse:
        """
        Search 1 billion people in plain language, such as
        `VPs of sales at solar companies in California`, or with exact filters. Get
        their role, employer, skills, and profiles.

        Pages with no matches are free.

        Args:
          query: Describe the people you want, in plain language. Up to 500 characters in `fast`
              mode and 5000 in `ultra` mode.

          cursor: `next_cursor` from the previous page. Keep the same `query`, `mode`, and
              `filters`.

          filters: Filters every result must match.

          mode: `fast` (10 credits) matches role, location, and background. `ultra` (50 credits)
              checks every person against each part of your query and adds a `match` score. It
              can take up to 30 seconds, so set your client timeout to match.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          type: Search from a plain-language description.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def search(
        self,
        *,
        type: Literal["explicit"],
        cities: SequenceNotStr[str] | Omit = omit,
        company_domains: SequenceNotStr[str] | Omit = omit,
        countries: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        excluded_company_domains: SequenceNotStr[str] | Omit = omit,
        functions: List[
            Literal[
                "accounting",
                "administrative",
                "advertising",
                "analyst",
                "art_creative",
                "business_development",
                "consulting",
                "customer_service",
                "design",
                "distribution",
                "education",
                "engineering",
                "finance",
                "general_business",
                "health_care_provider",
                "human_resources",
                "information_technology",
                "legal",
                "management",
                "manufacturing",
                "marketing",
                "other",
                "product_management",
                "production",
                "project_management",
                "public_relations",
                "purchasing",
                "quality_assurance",
                "research",
                "sales",
                "science",
                "strategy_planning",
                "supply_chain",
                "training",
                "writing_editing",
            ]
        ]
        | Omit = omit,
        regions: SequenceNotStr[str] | Omit = omit,
        seniorities: List[
            Literal["internship", "entry_level", "associate", "mid_senior_level", "director", "executive"]
        ]
        | Omit = omit,
        skills: SequenceNotStr[str] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        titles: SequenceNotStr[str] | Omit = omit,
        years_of_experience_max: int | Omit = omit,
        years_of_experience_min: int | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonSearchResponse:
        """
        Search 1 billion people in plain language, such as
        `VPs of sales at solar companies in California`, or with exact filters. Get
        their role, employer, skills, and profiles.

        Pages with no matches are free.

        Args:
          type: Search with exact filters. Every result matches all of them.

          cities: Cities people live in.

          company_domains: Website domains of current employers to include, such as `stripe.com`.

          countries: Countries people live in, as ISO 3166-1 alpha-2 codes such as `US`.

          cursor: `next_cursor` from the previous page. Keep the same filters.

          excluded_company_domains: Website domains of current employers to exclude.

          functions: Job functions of the current role.

          regions: States or provinces people live in, by full name, such as `California`.

          seniorities: Seniority levels of the current role.

          skills: Skills listed on the profile; any one matches.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          titles: Current job titles. A title matches when it contains every word of an entry, so
              `vp sales` matches `VP of Sales, EMEA`.

          years_of_experience_max: Maximum years of professional experience.

          years_of_experience_min: Minimum years of professional experience.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["query"], ["type"])
    def search(
        self,
        *,
        query: str | Omit = omit,
        cursor: str | Omit = omit,
        filters: person_search_params.SemanticFilters | Omit = omit,
        mode: Literal["fast", "ultra"] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        type: Literal["semantic"] | Literal["explicit"] | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        cities: SequenceNotStr[str] | Omit = omit,
        company_domains: SequenceNotStr[str] | Omit = omit,
        countries: SequenceNotStr[str] | Omit = omit,
        excluded_company_domains: SequenceNotStr[str] | Omit = omit,
        functions: List[
            Literal[
                "accounting",
                "administrative",
                "advertising",
                "analyst",
                "art_creative",
                "business_development",
                "consulting",
                "customer_service",
                "design",
                "distribution",
                "education",
                "engineering",
                "finance",
                "general_business",
                "health_care_provider",
                "human_resources",
                "information_technology",
                "legal",
                "management",
                "manufacturing",
                "marketing",
                "other",
                "product_management",
                "production",
                "project_management",
                "public_relations",
                "purchasing",
                "quality_assurance",
                "research",
                "sales",
                "science",
                "strategy_planning",
                "supply_chain",
                "training",
                "writing_editing",
            ]
        ]
        | Omit = omit,
        regions: SequenceNotStr[str] | Omit = omit,
        seniorities: List[
            Literal["internship", "entry_level", "associate", "mid_senior_level", "director", "executive"]
        ]
        | Omit = omit,
        skills: SequenceNotStr[str] | Omit = omit,
        titles: SequenceNotStr[str] | Omit = omit,
        years_of_experience_max: int | Omit = omit,
        years_of_experience_min: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonSearchResponse:
        return self._post(
            "/people/search",
            body=maybe_transform(
                {
                    "query": query,
                    "cursor": cursor,
                    "filters": filters,
                    "mode": mode,
                    "tags": tags,
                    "type": type,
                    "zdr": zdr,
                    "cities": cities,
                    "company_domains": company_domains,
                    "countries": countries,
                    "excluded_company_domains": excluded_company_domains,
                    "functions": functions,
                    "regions": regions,
                    "seniorities": seniorities,
                    "skills": skills,
                    "titles": titles,
                    "years_of_experience_max": years_of_experience_max,
                    "years_of_experience_min": years_of_experience_min,
                },
                person_search_params.PersonSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonSearchResponse,
        )


class AsyncPeopleResource(AsyncAPIResource):
    """
    Search 1 billion people, or turn a work email or profile URL into a full professional profile.
    """

    @cached_property
    def with_raw_response(self) -> AsyncPeopleResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncPeopleResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPeopleResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/context-dot-dev/context-python-sdk#with_streaming_response
        """
        return AsyncPeopleResourceWithStreamingResponse(self)

    async def enrich(
        self,
        *,
        company: person_enrich_params.Company | Omit = omit,
        education: Iterable[person_enrich_params.Education] | Omit = omit,
        email: str | Omit = omit,
        location: person_enrich_params.Location | Omit = omit,
        name: person_enrich_params.Name | Omit = omit,
        social_urls: SequenceNotStr[str] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        timeout_opts: person_enrich_params.TimeoutOpts | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonEnrichResponse:
        """
        Turn a work email, profile URL, or name into a full professional profile, with
        work history, education, and a match score from 0 to 100.

        You always get the best candidate, even a weak one, so set a score threshold.
        `not_found` results are free.

        Args:
          company: Company associated with the person. Send a `name`, a `domain`, or both.

          education: Education history to help distinguish people with similar names.

          email: Work email address of the person. Free and disposable email providers
              return 422.

          location: Location associated with the person. Send at least one of `city`, `region`, or
              `country`.

          name: Name of the person. Without an email or profile URL, send `first`, `last`, and
              `company`, `education`, or `location`.

          social_urls: Public profile URLs for the person. One is enough to identify them.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          timeout_opts: How long to wait, and what to return when time runs out.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/people/enrich",
            body=await async_maybe_transform(
                {
                    "company": company,
                    "education": education,
                    "email": email,
                    "location": location,
                    "name": name,
                    "social_urls": social_urls,
                    "tags": tags,
                    "timeout_opts": timeout_opts,
                    "zdr": zdr,
                },
                person_enrich_params.PersonEnrichParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonEnrichResponse,
        )

    @overload
    async def search(
        self,
        *,
        query: str,
        cursor: str | Omit = omit,
        filters: person_search_params.SemanticFilters | Omit = omit,
        mode: Literal["fast", "ultra"] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        type: Literal["semantic"] | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonSearchResponse:
        """
        Search 1 billion people in plain language, such as
        `VPs of sales at solar companies in California`, or with exact filters. Get
        their role, employer, skills, and profiles.

        Pages with no matches are free.

        Args:
          query: Describe the people you want, in plain language. Up to 500 characters in `fast`
              mode and 5000 in `ultra` mode.

          cursor: `next_cursor` from the previous page. Keep the same `query`, `mode`, and
              `filters`.

          filters: Filters every result must match.

          mode: `fast` (10 credits) matches role, location, and background. `ultra` (50 credits)
              checks every person against each part of your query and adds a `match` score. It
              can take up to 30 seconds, so set your client timeout to match.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          type: Search from a plain-language description.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def search(
        self,
        *,
        type: Literal["explicit"],
        cities: SequenceNotStr[str] | Omit = omit,
        company_domains: SequenceNotStr[str] | Omit = omit,
        countries: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        excluded_company_domains: SequenceNotStr[str] | Omit = omit,
        functions: List[
            Literal[
                "accounting",
                "administrative",
                "advertising",
                "analyst",
                "art_creative",
                "business_development",
                "consulting",
                "customer_service",
                "design",
                "distribution",
                "education",
                "engineering",
                "finance",
                "general_business",
                "health_care_provider",
                "human_resources",
                "information_technology",
                "legal",
                "management",
                "manufacturing",
                "marketing",
                "other",
                "product_management",
                "production",
                "project_management",
                "public_relations",
                "purchasing",
                "quality_assurance",
                "research",
                "sales",
                "science",
                "strategy_planning",
                "supply_chain",
                "training",
                "writing_editing",
            ]
        ]
        | Omit = omit,
        regions: SequenceNotStr[str] | Omit = omit,
        seniorities: List[
            Literal["internship", "entry_level", "associate", "mid_senior_level", "director", "executive"]
        ]
        | Omit = omit,
        skills: SequenceNotStr[str] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        titles: SequenceNotStr[str] | Omit = omit,
        years_of_experience_max: int | Omit = omit,
        years_of_experience_min: int | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonSearchResponse:
        """
        Search 1 billion people in plain language, such as
        `VPs of sales at solar companies in California`, or with exact filters. Get
        their role, employer, skills, and profiles.

        Pages with no matches are free.

        Args:
          type: Search with exact filters. Every result matches all of them.

          cities: Cities people live in.

          company_domains: Website domains of current employers to include, such as `stripe.com`.

          countries: Countries people live in, as ISO 3166-1 alpha-2 codes such as `US`.

          cursor: `next_cursor` from the previous page. Keep the same filters.

          excluded_company_domains: Website domains of current employers to exclude.

          functions: Job functions of the current role.

          regions: States or provinces people live in, by full name, such as `California`.

          seniorities: Seniority levels of the current role.

          skills: Skills listed on the profile; any one matches.

          tags: Labels for this request. Filter usage and logs by them in the dashboard or with
              `GET /org/logs`.

          titles: Current job titles. A title matches when it contains every word of an entry, so
              `vp sales` matches `VP of Sales, EMEA`.

          years_of_experience_max: Maximum years of professional experience.

          years_of_experience_min: Minimum years of professional experience.

          zdr: `enabled` turns on zero data retention. Returns 403 `ZDR_NOT_ENABLED` unless
              your organization has ZDR.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["query"], ["type"])
    async def search(
        self,
        *,
        query: str | Omit = omit,
        cursor: str | Omit = omit,
        filters: person_search_params.SemanticFilters | Omit = omit,
        mode: Literal["fast", "ultra"] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        type: Literal["semantic"] | Literal["explicit"] | Omit = omit,
        zdr: Literal["enabled", "disabled"] | Omit = omit,
        cities: SequenceNotStr[str] | Omit = omit,
        company_domains: SequenceNotStr[str] | Omit = omit,
        countries: SequenceNotStr[str] | Omit = omit,
        excluded_company_domains: SequenceNotStr[str] | Omit = omit,
        functions: List[
            Literal[
                "accounting",
                "administrative",
                "advertising",
                "analyst",
                "art_creative",
                "business_development",
                "consulting",
                "customer_service",
                "design",
                "distribution",
                "education",
                "engineering",
                "finance",
                "general_business",
                "health_care_provider",
                "human_resources",
                "information_technology",
                "legal",
                "management",
                "manufacturing",
                "marketing",
                "other",
                "product_management",
                "production",
                "project_management",
                "public_relations",
                "purchasing",
                "quality_assurance",
                "research",
                "sales",
                "science",
                "strategy_planning",
                "supply_chain",
                "training",
                "writing_editing",
            ]
        ]
        | Omit = omit,
        regions: SequenceNotStr[str] | Omit = omit,
        seniorities: List[
            Literal["internship", "entry_level", "associate", "mid_senior_level", "director", "executive"]
        ]
        | Omit = omit,
        skills: SequenceNotStr[str] | Omit = omit,
        titles: SequenceNotStr[str] | Omit = omit,
        years_of_experience_max: int | Omit = omit,
        years_of_experience_min: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonSearchResponse:
        return await self._post(
            "/people/search",
            body=await async_maybe_transform(
                {
                    "query": query,
                    "cursor": cursor,
                    "filters": filters,
                    "mode": mode,
                    "tags": tags,
                    "type": type,
                    "zdr": zdr,
                    "cities": cities,
                    "company_domains": company_domains,
                    "countries": countries,
                    "excluded_company_domains": excluded_company_domains,
                    "functions": functions,
                    "regions": regions,
                    "seniorities": seniorities,
                    "skills": skills,
                    "titles": titles,
                    "years_of_experience_max": years_of_experience_max,
                    "years_of_experience_min": years_of_experience_min,
                },
                person_search_params.PersonSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonSearchResponse,
        )


class PeopleResourceWithRawResponse:
    def __init__(self, people: PeopleResource) -> None:
        self._people = people

        self.enrich = to_raw_response_wrapper(
            people.enrich,
        )
        self.search = to_raw_response_wrapper(
            people.search,
        )


class AsyncPeopleResourceWithRawResponse:
    def __init__(self, people: AsyncPeopleResource) -> None:
        self._people = people

        self.enrich = async_to_raw_response_wrapper(
            people.enrich,
        )
        self.search = async_to_raw_response_wrapper(
            people.search,
        )


class PeopleResourceWithStreamingResponse:
    def __init__(self, people: PeopleResource) -> None:
        self._people = people

        self.enrich = to_streamed_response_wrapper(
            people.enrich,
        )
        self.search = to_streamed_response_wrapper(
            people.search,
        )


class AsyncPeopleResourceWithStreamingResponse:
    def __init__(self, people: AsyncPeopleResource) -> None:
        self._people = people

        self.enrich = async_to_streamed_response_wrapper(
            people.enrich,
        )
        self.search = async_to_streamed_response_wrapper(
            people.search,
        )
