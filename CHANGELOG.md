# Changelog

## [2.73.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.72.0...v2.73.0) (2027-01-02)


### Features

* **agent:** publish the Agent API in OpenAPI and five SDKs ([#4912](https://github.com/context-dot-dev/context-python-sdk/issues/4912)) ([592c47c](https://github.com/context-dot-dev/context-python-sdk/commit/592c47c58eeb1fcd619465c84b5aedf9287e232c))
* **scrape:** bill failed and timed-out requests whose perform action ran ([#5263](https://github.com/context-dot-dev/context-python-sdk/issues/5263)) ([592c47c](https://github.com/context-dot-dev/context-python-sdk/commit/592c47c58eeb1fcd619465c84b5aedf9287e232c))


### Bug Fixes

* **scrape:** bill failed scrapes whose cancelled browser attempt contained a perform ([#5283](https://github.com/context-dot-dev/context-python-sdk/issues/5283)) ([592c47c](https://github.com/context-dot-dev/context-python-sdk/commit/592c47c58eeb1fcd619465c84b5aedf9287e232c))

## [2.72.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.71.2...v2.72.0) (2026-12-31)


### Features

* **scrape:** add opt-in Amazon product ad retries and a search keyword ([#5138](https://github.com/context-dot-dev/context-python-sdk/issues/5138)) ([54e7346](https://github.com/context-dot-dev/context-python-sdk/commit/54e734651d9c5cad98ba674efbe1a13af54aeef9))

## [2.71.2](https://github.com/context-dot-dev/context-python-sdk/compare/v2.71.1...v2.71.2) (2026-12-29)


### Bug Fixes

* **amazon:** fetch product pages on Amazon's mobile path and keep ZIP retries localized ([#4926](https://github.com/context-dot-dev/context-python-sdk/issues/4926)) ([db7784e](https://github.com/context-dot-dev/context-python-sdk/commit/db7784e8c2b369917ba3a0331839e24f663882b5))

## [2.71.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.71.0...v2.71.1) (2026-12-28)


### Bug Fixes

* **scrape:** report ShopGoodwill shipping quoted at checkout as null ([cdfd342](https://github.com/context-dot-dev/context-python-sdk/commit/cdfd34221728013bc3f2130bfe90225d9b213c91))


### Refactors

* **scrape:** reuse positiveOrNull for ShopGoodwill shipping ([cdfd342](https://github.com/context-dot-dev/context-python-sdk/commit/cdfd34221728013bc3f2130bfe90225d9b213c91))

## [2.71.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.70.0...v2.71.0) (2026-12-28)


### Features

* **scrape:** return and bill requested captures after failed actions ([#4862](https://github.com/context-dot-dev/context-python-sdk/issues/4862)) ([78d1022](https://github.com/context-dot-dev/context-python-sdk/commit/78d102283a51e357e66e329c05d3dc5369cc5d02))


### Bug Fixes

* **crawler:** apply split bandwidth bounds only to parallel Dev releases ([187462f](https://github.com/context-dot-dev/context-python-sdk/commit/187462f7ad074dc30b5b8c5b5afd8701368eacba))


### Chores

* **crawler:** integrate playback state changes from main ([187462f](https://github.com/context-dot-dev/context-python-sdk/commit/187462f7ad074dc30b5b8c5b5afd8701368eacba))

## [2.70.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.69.0...v2.70.0) (2026-12-27)


### Features

* **scrape:** add farfetch-product and farfetch-search prebuilt parsers ([29e5304](https://github.com/context-dot-dev/context-python-sdk/commit/29e5304f231c1af8ea91d7fd110b09515249af05))
* **scrape:** add goat-product and goat-search prebuilt parsers ([bcd68be](https://github.com/context-dot-dev/context-python-sdk/commit/bcd68befba0c9297bc3e15cc76841b90016872be))
* **scrape:** add poshmark-listing and poshmark-search prebuilt parsers ([4a273d4](https://github.com/context-dot-dev/context-python-sdk/commit/4a273d4699f4a25aab9b0061a122b5ea46b1de54))
* **scrape:** add shopgoodwill-item and shopgoodwill-search prebuilt parsers ([bcd68be](https://github.com/context-dot-dev/context-python-sdk/commit/bcd68befba0c9297bc3e15cc76841b90016872be))
* **scrape:** add stockx-product and stockx-search prebuilt parsers ([29e5304](https://github.com/context-dot-dev/context-python-sdk/commit/29e5304f231c1af8ea91d7fd110b09515249af05))
* **scrape:** add the eBay listing parser after the other marketplace parsers ([29e5304](https://github.com/context-dot-dev/context-python-sdk/commit/29e5304f231c1af8ea91d7fd110b09515249af05))
* **scrape:** add the ebay-search parser for eBay result pages ([1e3e3ef](https://github.com/context-dot-dev/context-python-sdk/commit/1e3e3efd2bcb2a06a6c15dedbb063893d53db2c4))
* **scrape:** support amazon.co.jp in the Amazon search and product parsers ([#4823](https://github.com/context-dot-dev/context-python-sdk/issues/4823)) ([8d168b2](https://github.com/context-dot-dev/context-python-sdk/commit/8d168b2832b8f7e834265baeef37be287376afd7))


### Refactors

* **crawler:** preserve external link admission across scheduler partitions ([8d168b2](https://github.com/context-dot-dev/context-python-sdk/commit/8d168b2832b8f7e834265baeef37be287376afd7))
* **crawler:** retain scheduler limits with playback transitions ([8d168b2](https://github.com/context-dot-dev/context-python-sdk/commit/8d168b2832b8f7e834265baeef37be287376afd7))
* **infra:** integrate the crawler external link changes ([8d168b2](https://github.com/context-dot-dev/context-python-sdk/commit/8d168b2832b8f7e834265baeef37be287376afd7))
* **infra:** read scheduler runs from the selected workload ([8d168b2](https://github.com/context-dot-dev/context-python-sdk/commit/8d168b2832b8f7e834265baeef37be287376afd7))

## [2.69.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.68.0...v2.69.0) (2026-12-25)


### Features

* **web-search:** return each result's publication date as published_at ([#4468](https://github.com/context-dot-dev/context-python-sdk/issues/4468)) ([530d8dd](https://github.com/context-dot-dev/context-python-sdk/commit/530d8ddda778a669f779fac28e82d11dcbc40040))


### Documentation

* **scholar:** name the sources searched by abstract only ([#4031](https://github.com/context-dot-dev/context-python-sdk/issues/4031)) ([e53a9ca](https://github.com/context-dot-dev/context-python-sdk/commit/e53a9ca7080a3d490337fa040f3ae14f0b0d41c1))

## [2.68.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.67.0...v2.68.0) (2026-12-23)


### Features

* **swarm:** distribute search results and reuse equivalent scrapes across agents ([#4245](https://github.com/context-dot-dev/context-python-sdk/issues/4245)) ([6bc9332](https://github.com/context-dot-dev/context-python-sdk/commit/6bc93321b50dfe4413d41f08f0d18f1cdb547206))

## [2.67.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.66.0...v2.67.0) (2026-12-22)


### Features

* **scrape:** return supported keyless formats on opt-in mixed requests ([c984b57](https://github.com/context-dot-dev/context-python-sdk/commit/c984b57bc4ebb4c15be5ecea8cec2ecdc1272a35))


### Bug Fixes

* **api:** keep keyless guidance additive for existing error clients ([c984b57](https://github.com/context-dot-dev/context-python-sdk/commit/c984b57bc4ebb4c15be5ecea8cec2ecdc1272a35))
* **keyless:** distinguish daily exhaustion from temporary 429s across the API and edge ([c984b57](https://github.com/context-dot-dev/context-python-sdk/commit/c984b57bc4ebb4c15be5ecea8cec2ecdc1272a35))

## [2.66.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.65.1...v2.66.0) (2026-12-22)


### Features

* **api:** allow browser actions, login profiles and prefetch on PAYG ([#4349](https://github.com/context-dot-dev/context-python-sdk/issues/4349)) ([d59f93a](https://github.com/context-dot-dev/context-python-sdk/commit/d59f93a90e05c236ecdf10b35c7810e63f96c325))
* **api:** allow browser actions, login profiles and prefetch on PAYG ([#4349](https://github.com/context-dot-dev/context-python-sdk/issues/4349)) ([e4c1f93](https://github.com/context-dot-dev/context-python-sdk/commit/e4c1f93273fcfaea32e1a3a1eb3f88a125246b13))
* **batch:** add scraped_at to every batch result row ([#4388](https://github.com/context-dot-dev/context-python-sdk/issues/4388)) ([d59f93a](https://github.com/context-dot-dev/context-python-sdk/commit/d59f93a90e05c236ecdf10b35c7810e63f96c325))


### Chores

* **crawler:** reconcile worker writes with shared Parquet rules ([d59f93a](https://github.com/context-dot-dev/context-python-sdk/commit/d59f93a90e05c236ecdf10b35c7810e63f96c325))

## [2.65.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.65.0...v2.65.1) (2026-12-19)


### Documentation

* center README badges and reorder social links ([bff2f7e](https://github.com/context-dot-dev/context-python-sdk/commit/bff2f7e2dd141c2d4a399c7ed1d0f4176227567d))
* fit all three README links on narrow mobile screens ([2a66428](https://github.com/context-dot-dev/context-python-sdk/commit/2a66428bd825a9a469c01e6e1a7d3e1f63b4947e))
* refresh README badges and add Context.dev and social links ([bb06dd7](https://github.com/context-dot-dev/context-python-sdk/commit/bb06dd7d50ab2330355d660dc391ac1925690945))

## [2.65.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.64.2...v2.65.0) (2026-12-19)


### Features

* **batch:** publish S3 delivery and organization defaults in OpenAPI and SDKs ([#4265](https://github.com/context-dot-dev/context-python-sdk/issues/4265)) ([6c41258](https://github.com/context-dot-dev/context-python-sdk/commit/6c41258970ddfad33407461612856576107547a3))
* **scrape:** return every ad on amazon search pages with Amazon's ad, campaign and advertiser IDs ([#4246](https://github.com/context-dot-dev/context-python-sdk/issues/4246)) ([6c41258](https://github.com/context-dot-dev/context-python-sdk/commit/6c41258970ddfad33407461612856576107547a3))

## [2.64.2](https://github.com/context-dot-dev/context-python-sdk/compare/v2.64.1...v2.64.2) (2026-12-19)


### Documentation

* adopt the TypeScript README format and license the SDK under MIT ([cb34cd1](https://github.com/context-dot-dev/context-python-sdk/commit/cb34cd1ffd8b449b012d8107892a2dd8950c33ee))
* direct security reports to security@context.dev ([50f6a5a](https://github.com/context-dot-dev/context-python-sdk/commit/50f6a5a21d5164f613b074ff270fcd2fb912bdb6))
* restore asyncio and aiohttp examples with Python client guidance ([dd7889f](https://github.com/context-dot-dev/context-python-sdk/commit/dd7889fa34c581895105b85283c732f2c54889da))

## [2.64.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.64.0...v2.64.1) (2026-12-19)


### Documentation

* update the Context.dev Python SDK README banner ([5e4ec46](https://github.com/context-dot-dev/context-python-sdk/commit/5e4ec4660f3428ec3fa741d9181d43d16e619265))

## [2.64.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.63.1...v2.64.0) (2026-12-19)


### Features

* **api:** enable burst concurrency at signup and charge 2× for burst requests ([#4243](https://github.com/context-dot-dev/context-python-sdk/issues/4243)) ([7e018fa](https://github.com/context-dot-dev/context-python-sdk/commit/7e018fa0f3af8f0f3b88335db78e5b4f7c5b53bf))
* **scrape:** support amazon.ca, amazon.co.uk, and amazon.de on amazon-bestsellers ([#4170](https://github.com/context-dot-dev/context-python-sdk/issues/4170)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))
* **scrape:** support amazon.ca, amazon.co.uk, and amazon.de on amazon-pricing ([#4167](https://github.com/context-dot-dev/context-python-sdk/issues/4167)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))
* **scrape:** support amazon.ca, amazon.co.uk, and amazon.de on amazon-product ([#4161](https://github.com/context-dot-dev/context-python-sdk/issues/4161)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))
* **scrape:** support amazon.ca, amazon.co.uk, and amazon.de on amazon-reviews ([#4171](https://github.com/context-dot-dev/context-python-sdk/issues/4171)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))
* **scrape:** support amazon.ca, amazon.co.uk, and amazon.de on amazon-search ([#4160](https://github.com/context-dot-dev/context-python-sdk/issues/4160)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))
* **scrape:** support amazon.ca, amazon.co.uk, and amazon.de on amazon-seller ([#4172](https://github.com/context-dot-dev/context-python-sdk/issues/4172)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))


### Bug Fixes

* **reddit:** build reddit-user profiles without the about endpoint Reddit now refuses ([#4155](https://github.com/context-dot-dev/context-python-sdk/issues/4155)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))
* **scrape:** read google play apps missing from the requested storefront from another one ([#4156](https://github.com/context-dot-dev/context-python-sdk/issues/4156)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))
* **scrape:** return amazon search html, report ads from paid results, and rotate checkpointed sessions ([#4148](https://github.com/context-dot-dev/context-python-sdk/issues/4148)) ([d54d952](https://github.com/context-dot-dev/context-python-sdk/commit/d54d952b5727780d56d4a4cdd36181a15a0ef8da))

## [2.63.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.63.0...v2.63.1) (2026-12-18)


### Bug Fixes

* **search:** improve quoted and OR queries, publication dates and company news ([#4190](https://github.com/context-dot-dev/context-python-sdk/issues/4190)) ([4eabdfd](https://github.com/context-dot-dev/context-python-sdk/commit/4eabdfd4440cfaa7a47a95fdbd8f99d94a9243f2))

## [2.63.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.62.1...v2.63.0) (2026-12-17)


### Features

* **news:** allow seven more publisher countries in search ([#4134](https://github.com/context-dot-dev/context-python-sdk/issues/4134)) ([652fead](https://github.com/context-dot-dev/context-python-sdk/commit/652fead25bebcd15e1d07dbc76664a55b0da5871))


### Chores

* **ml:** merge main and use shared TEI authentication for Modal ingestion ([652fead](https://github.com/context-dot-dev/context-python-sdk/commit/652fead25bebcd15e1d07dbc76664a55b0da5871))


### Refactors

* **scholar:** keep the ingestion deployment separate in the shared Modal script ([652fead](https://github.com/context-dot-dev/context-python-sdk/commit/652fead25bebcd15e1d07dbc76664a55b0da5871))

## [2.62.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.62.0...v2.62.1) (2026-12-17)


### Bug Fixes

* **scrape:** compare short Doxygen pages beside large menus ([#4126](https://github.com/context-dot-dev/context-python-sdk/issues/4126)) ([875aa1f](https://github.com/context-dot-dev/context-python-sdk/commit/875aa1ff5f3819dd775dbea530259a25c192b1d8))

## [2.62.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.61.0...v2.62.0) (2026-12-17)


### Features

* **scrape:** add amazon-bestsellers parser for ranked category lists ([#4108](https://github.com/context-dot-dev/context-python-sdk/issues/4108)) ([950a979](https://github.com/context-dot-dev/context-python-sdk/commit/950a979e5b432a858edcbd5eb59c242be78f3627))
* **scrape:** add amazon-pricing parser for every seller offer on a product ([#4087](https://github.com/context-dot-dev/context-python-sdk/issues/4087)) ([950a979](https://github.com/context-dot-dev/context-python-sdk/commit/950a979e5b432a858edcbd5eb59c242be78f3627))
* **scrape:** add amazon-product parser with ZIP-localized delivery ([#4084](https://github.com/context-dot-dev/context-python-sdk/issues/4084)) ([950a979](https://github.com/context-dot-dev/context-python-sdk/commit/950a979e5b432a858edcbd5eb59c242be78f3627))
* **scrape:** add amazon-reviews parser for rating histogram and review insights ([#4110](https://github.com/context-dot-dev/context-python-sdk/issues/4110)) ([950a979](https://github.com/context-dot-dev/context-python-sdk/commit/950a979e5b432a858edcbd5eb59c242be78f3627))
* **scrape:** add amazon-search parser with ZIP targeting and full sponsored results ([#4083](https://github.com/context-dot-dev/context-python-sdk/issues/4083)) ([950a979](https://github.com/context-dot-dev/context-python-sdk/commit/950a979e5b432a858edcbd5eb59c242be78f3627))
* **scrape:** add amazon-seller parser for seller profiles ([#4109](https://github.com/context-dot-dev/context-python-sdk/issues/4109)) ([950a979](https://github.com/context-dot-dev/context-python-sdk/commit/950a979e5b432a858edcbd5eb59c242be78f3627))

## [2.61.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.60.0...v2.61.0) (2026-12-17)


### Features

* **brand:** return the site's favicon from POST /v1/brand ([#4088](https://github.com/context-dot-dev/context-python-sdk/issues/4088)) ([1ace2d8](https://github.com/context-dot-dev/context-python-sdk/commit/1ace2d88e1907e57dbf9b669f8bb3997ff926663))


### Documentation

* **openapi:** rewrite public API descriptions for customers ([#4092](https://github.com/context-dot-dev/context-python-sdk/issues/4092)) ([7464d2e](https://github.com/context-dot-dev/context-python-sdk/commit/7464d2efe99987aa5a3982031a4bf89172baae13))

## [2.60.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.59.0...v2.60.0) (2026-12-16)


### Features

* **brand:** add POST /brand returning a brand with its styleguide ([#4038](https://github.com/context-dot-dev/context-python-sdk/issues/4038)) ([1bc42d2](https://github.com/context-dot-dev/context-python-sdk/commit/1bc42d266a56d3b0dbf70627b885f70a2f9a35a4))

## [2.59.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.58.1...v2.59.0) (2026-12-15)


### Features

* **search:** add POST /search for web, news, scholar, people and companies ([#4024](https://github.com/context-dot-dev/context-python-sdk/issues/4024)) ([10fcedc](https://github.com/context-dot-dev/context-python-sdk/commit/10fcedcf595ff842c612074935dc792d1e8bf5f6))

## [2.58.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.58.0...v2.58.1) (2026-12-15)


### Refactors

* **parse:** declare each parse format once and derive the extension, MIME and response-type tables from it ([#4007](https://github.com/context-dot-dev/context-python-sdk/issues/4007)) ([bad46a2](https://github.com/context-dot-dev/context-python-sdk/commit/bad46a24f33ff1e46fc52da26df98992d95343e6))

## [2.58.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.57.2...v2.58.0) (2026-12-14)


### Features

* **web-urls:** serve a site's URL list from a shared cache with maxAgeMs ([#3965](https://github.com/context-dot-dev/context-python-sdk/issues/3965)) ([e756136](https://github.com/context-dot-dev/context-python-sdk/commit/e756136b33521987cc51257ea0c1ec1dcaf630fa))

## [2.57.2](https://github.com/context-dot-dev/context-python-sdk/compare/v2.57.1...v2.57.2) (2026-12-13)


### Bug Fixes

* **news:** reject probable epoch-second date filters ([#3912](https://github.com/context-dot-dev/context-python-sdk/issues/3912)) ([c215edb](https://github.com/context-dot-dev/context-python-sdk/commit/c215edb5aa2dbba75f5f149215ada47717ee1320))


### Documentation

* **web-search:** clarify highlights use the search query ([#3925](https://github.com/context-dot-dev/context-python-sdk/issues/3925)) ([e1669de](https://github.com/context-dot-dev/context-python-sdk/commit/e1669de8faebadff32da962d70f4ce74bf754de5))

## [2.57.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.57.0...v2.57.1) (2026-12-12)


### Bug Fixes

* **web-extract:** fetch crawled pages with their trailing slash and default to return-partial ([#3901](https://github.com/context-dot-dev/context-python-sdk/issues/3901)) ([b55c892](https://github.com/context-dot-dev/context-python-sdk/commit/b55c89207360592ff5d50aeb151f1bee2e7dd07f))

## [2.57.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.56.0...v2.57.0) (2026-12-12)


### Features

* **scrape:** choose which checks decide whether a page changed ([#3891](https://github.com/context-dot-dev/context-python-sdk/issues/3891)) ([820901d](https://github.com/context-dot-dev/context-python-sdk/commit/820901dc6043c5ffb9ec9d1d2ba639ce528dafc3))

## [2.56.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.55.0...v2.56.0) (2026-12-11)


### Features

* **scrape:** report whether a page changed since the last scrape ([#3867](https://github.com/context-dot-dev/context-python-sdk/issues/3867)) ([ba2096a](https://github.com/context-dot-dev/context-python-sdk/commit/ba2096abcb06771e65a8d7f3146e7b245e023091))

## [2.55.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.54.0...v2.55.0) (2026-12-11)


### Features

* **scrape:** return background network responses matching URL patterns ([#3859](https://github.com/context-dot-dev/context-python-sdk/issues/3859)) ([6ffce28](https://github.com/context-dot-dev/context-python-sdk/commit/6ffce28e723b4f8a4d6ac8a82ae3118e9c9f4584))

## [2.54.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.53.0...v2.54.0) (2026-12-11)


### Features

* **scrape:** report whether markdown was published by the site or converted from html ([#3819](https://github.com/context-dot-dev/context-python-sdk/issues/3819)) ([c65e74c](https://github.com/context-dot-dev/context-python-sdk/commit/c65e74cbb403e9e2b10115dc44177a9e8eb7aeda))

## [2.53.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.52.2...v2.53.0) (2026-12-09)


### Features

* **parse:** describe pdf charts, diagrams and pictures with a vision model on request ([#3806](https://github.com/context-dot-dev/context-python-sdk/issues/3806)) ([f0eecb0](https://github.com/context-dot-dev/context-python-sdk/commit/f0eecb0ec032bf317382dfccf758065c1b3b03c4))

## [2.52.2](https://github.com/context-dot-dev/context-python-sdk/compare/v2.52.1...v2.52.2) (2026-12-09)


### Bug Fixes

* **parse:** ocr pdf pages whose text layer is garbage and add forceOcr ([#3766](https://github.com/context-dot-dev/context-python-sdk/issues/3766)) ([655e2b1](https://github.com/context-dot-dev/context-python-sdk/commit/655e2b1dca271b63dfb0941070302184817cbfbe))

## [2.52.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.52.0...v2.52.1) (2026-12-08)


### Bug Fixes

* **scrape:** fail and stop billing scrapes whose browser actions did not apply ([#3721](https://github.com/context-dot-dev/context-python-sdk/issues/3721)) ([ca7cc94](https://github.com/context-dot-dev/context-python-sdk/commit/ca7cc943879907fc7957f0f1feeca9c7222a4e4f))

## [2.52.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.51.0...v2.52.0) (2026-12-07)


### Features

* agent-friendly keyless refusals, default scrape formats, optional auth in the spec ([#3529](https://github.com/context-dot-dev/context-python-sdk/issues/3529)) ([e524dcd](https://github.com/context-dot-dev/context-python-sdk/commit/e524dcde57d82f0ca95732f24602fd4fa02caedf))
* **answers:** limit research to listed sources with controls ([#3252](https://github.com/context-dot-dev/context-python-sdk/issues/3252)) ([cf73377](https://github.com/context-dot-dev/context-python-sdk/commit/cf733776bfa3f1839b5dd400b3358f845de645df))
* **batch:** add follow, scrape and exclude crawl rules ([#3244](https://github.com/context-dot-dev/context-python-sdk/issues/3244)) ([a16c2ec](https://github.com/context-dot-dev/context-python-sdk/commit/a16c2ec6b62aed65c831ba4a507a04d18ce219cd))
* **crawl:** say why a crawled page failed ([#3130](https://github.com/context-dot-dev/context-python-sdk/issues/3130)) ([c6bb00f](https://github.com/context-dot-dev/context-python-sdk/commit/c6bb00ffb4f2757af477910c7029042e151eb8bc))
* **feedback:** add bad_brand feedback category ([#3136](https://github.com/context-dot-dev/context-python-sdk/issues/3136)) ([c1b0475](https://github.com/context-dot-dev/context-python-sdk/commit/c1b04750b6604fb245c8368111cfb34f0c682bf4))
* let the SDK clients run without an API key ([#3530](https://github.com/context-dot-dev/context-python-sdk/issues/3530)) ([c9987eb](https://github.com/context-dot-dev/context-python-sdk/commit/c9987eb0ee9a388aa2759c0b130c527cf6bb2d1c))
* **monitors:** filter monitor credit usage by tag ([#3077](https://github.com/context-dot-dev/context-python-sdk/issues/3077)) ([3c04c5d](https://github.com/context-dot-dev/context-python-sdk/commit/3c04c5dfcb28e4f4fb1c6a2e1ad7f515e42353b4))
* **people:** add explicit filter search to people search ([#3354](https://github.com/context-dot-dev/context-python-sdk/issues/3354)) ([e1e236b](https://github.com/context-dot-dev/context-python-sdk/commit/e1e236bc25d44ddcbd67300b2e914178d5673d01))
* **scholar:** add POST /scholar/search endpoint ([#2997](https://github.com/context-dot-dev/context-python-sdk/issues/2997)) ([a0d0dad](https://github.com/context-dot-dev/context-python-sdk/commit/a0d0dad7db5fc91132b79200e0e6f95c45d7bdf4))
* **scrape:** accept includeFrames auto and make it the default ([#3280](https://github.com/context-dot-dev/context-python-sdk/issues/3280)) ([455e11f](https://github.com/context-dot-dev/context-python-sdk/commit/455e11f618435665b8cabbe9988ee27b012a300a))
* **scrape:** accept the caller's own proxy as customProxy ([#3356](https://github.com/context-dot-dev/context-python-sdk/issues/3356)) ([a39cb8a](https://github.com/context-dot-dev/context-python-sdk/commit/a39cb8a6182269fec34a4e38a9d6d78f0891bfa3))
* **scrape:** add a car-rental-locations parser for avis and budget branches ([#3021](https://github.com/context-dot-dev/context-python-sdk/issues/3021)) ([8b18f71](https://github.com/context-dot-dev/context-python-sdk/commit/8b18f71fdec85e7aa57be377cc9667dd3a336af2))
* **scrape:** default /web/scrape and SDK timeouts to 2 minutes ([#3513](https://github.com/context-dot-dev/context-python-sdk/issues/3513)) ([0be1715](https://github.com/context-dot-dev/context-python-sdk/commit/0be1715aebc69e99998a5cb73b02ab0b4d2c266b))
* **scrape:** fetch through customProxy on map URLs, crawl and unified batches ([#3407](https://github.com/context-dot-dev/context-python-sdk/issues/3407)) ([050a18b](https://github.com/context-dot-dev/context-python-sdk/commit/050a18b55204f049e644771c2bd6577c4c165d67))
* **scrape:** include price and availability on product variants ([#3113](https://github.com/context-dot-dev/context-python-sdk/issues/3113)) ([c6bb00f](https://github.com/context-dot-dev/context-python-sdk/commit/c6bb00ffb4f2757af477910c7029042e151eb8bc))
* **scrape:** return the URL a blocked scrape reached ([#3365](https://github.com/context-dot-dev/context-python-sdk/issues/3365)) ([ae8f37f](https://github.com/context-dot-dev/context-python-sdk/commit/ae8f37f48a5f95a1d752e552cb8fea643c12f370))


### Bug Fixes

* **access-policies:** tell callers to drop `policies` when the feature is off ([#3090](https://github.com/context-dot-dev/context-python-sdk/issues/3090)) ([4be4f7f](https://github.com/context-dot-dev/context-python-sdk/commit/4be4f7f0760e04c142f102bc13063d7483120d7c))
* **answers:** flag list items that came back unresearched and send incomplete answers back once ([#3145](https://github.com/context-dot-dev/context-python-sdk/issues/3145)) ([ea31dd3](https://github.com/context-dot-dev/context-python-sdk/commit/ea31dd3c016191c77b6e119bd2bb0e44d5858d9b))
* **batch:** list every batch and remove shouldIncludeUnified ([#3322](https://github.com/context-dot-dev/context-python-sdk/issues/3322)) ([2f9a565](https://github.com/context-dot-dev/context-python-sdk/commit/2f9a5653ed9d972aca56fbb307a072a57fc3e156))
* **brand:** rename country_gl to country and CountryGL to LowercaseCountryCode ([#3326](https://github.com/context-dot-dev/context-python-sdk/issues/3326)) ([d241292](https://github.com/context-dot-dev/context-python-sdk/commit/d241292c5788745955d05a94433ccefca4febeae))
* **google-maps:** search from the URL's country, merge two draws, and read the real primary category ([#3158](https://github.com/context-dot-dev/context-python-sdk/issues/3158)) ([99eba83](https://github.com/context-dot-dev/context-python-sdk/commit/99eba832c5225a3851bde52dbb153d3698f84f16))
* **instagram:** stop reporting the embed's view count as a reel's plays ([#3638](https://github.com/context-dot-dev/context-python-sdk/issues/3638)) ([8d2ea7c](https://github.com/context-dot-dev/context-python-sdk/commit/8d2ea7c777db5865081407be338d0f219aa9c996))
* **monitors:** report when an extract baseline's data was extracted as its captured_at ([#3617](https://github.com/context-dot-dev/context-python-sdk/issues/3617)) ([24db457](https://github.com/context-dot-dev/context-python-sdk/commit/24db4570cff3dda76fcc19420449d0d2a054bfdd))
* **scrape:** read google play ratings from the storefront that offers the app ([#3084](https://github.com/context-dot-dev/context-python-sdk/issues/3084)) ([3c04c5d](https://github.com/context-dot-dev/context-python-sdk/commit/3c04c5dfcb28e4f4fb1c6a2e1ad7f515e42353b4))
* **scrape:** stop publishing parser-specific sort and limit defaults ([#3598](https://github.com/context-dot-dev/context-python-sdk/issues/3598)) ([a47c216](https://github.com/context-dot-dev/context-python-sdk/commit/a47c21635d9dcd9e2c3a4f7b0ff6c4972ecc7d2b))
* **web-search:** explain why a result's page content is missing ([#3074](https://github.com/context-dot-dev/context-python-sdk/issues/3074)) ([6c9c2e4](https://github.com/context-dot-dev/context-python-sdk/commit/6c9c2e4dbb6cb5d27109f00e45f1efb8ad0696c4))


### Chores

* **scrape:** describe customProxy port, username and password ([#3375](https://github.com/context-dot-dev/context-python-sdk/issues/3375)) ([1729154](https://github.com/context-dot-dev/context-python-sdk/commit/17291546cb444f8b3e318c50c7a19be810b49d28))
* **scrape:** remove the car-rental parsers ([#3681](https://github.com/context-dot-dev/context-python-sdk/issues/3681)) ([e110ffa](https://github.com/context-dot-dev/context-python-sdk/commit/e110ffa25123450c12b1c363910690873f1b9c34))


### Documentation

* **answers:** state the 2000-character task limit in its description ([#3137](https://github.com/context-dot-dev/context-python-sdk/issues/3137)) ([c1b0475](https://github.com/context-dot-dev/context-python-sdk/commit/c1b04750b6604fb245c8368111cfb34f0c682bf4))
* **openapi:** hide superseded inputs and document missing 403 and 402 responses ([#3323](https://github.com/context-dot-dev/context-python-sdk/issues/3323)) ([7e99da3](https://github.com/context-dot-dev/context-python-sdk/commit/7e99da3f3d03de6fcaecd48dcb7bc6721c666ddb))
* **openapi:** rewrite public reference copy and normalize field order ([#3325](https://github.com/context-dot-dev/context-python-sdk/issues/3325)) ([270c862](https://github.com/context-dot-dev/context-python-sdk/commit/270c86242101211d19015cc6442c01bcfc250358))
* **scrape:** describe how many places a google-maps search returns ([#3603](https://github.com/context-dot-dev/context-python-sdk/issues/3603)) ([76eda11](https://github.com/context-dot-dev/context-python-sdk/commit/76eda11be98167c600a490e1fb24ffc6396fb7b9))
* **scrape:** describe late scrape outputs as per-output REQUEST_TIMEOUT in a 200 ([#3080](https://github.com/context-dot-dev/context-python-sdk/issues/3080)) ([fac696f](https://github.com/context-dot-dev/context-python-sdk/commit/fac696f02a8380fc28950ea0fa838b0ff52385cc))
* **scrape:** say instagram-profile business fields are null signed out ([#3640](https://github.com/context-dot-dev/context-python-sdk/issues/3640)) ([527d537](https://github.com/context-dot-dev/context-python-sdk/commit/527d537d6b49a03a649df2c5ec510a569db50b2c))
* **scrape:** stop promising tiktok-feed search URLs and exact video counts ([#3633](https://github.com/context-dot-dev/context-python-sdk/issues/3633)) ([e426fa1](https://github.com/context-dot-dev/context-python-sdk/commit/e426fa1e5c450fcc95f207e9c1c2465dd46ed6b3))

## [2.51.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.50.0...v2.51.0) (2026-11-17)


### Features

* **billing:** report plan facts in usage and limit errors ([#2897](https://github.com/context-dot-dev/context-python-sdk/issues/2897)) ([9dce738](https://github.com/context-dot-dev/context-python-sdk/commit/9dce7389c698b8fb1faa0e238422ba703e2d0be6))


### Chores

* run release-please centrally from brand-dev-server ([3b526d0](https://github.com/context-dot-dev/context-python-sdk/commit/3b526d0acfa6c7a4419b1114b2c5ae32f71619d7))


### Documentation

* **scrape:** mention transcripts on the Markdown format ([#2903](https://github.com/context-dot-dev/context-python-sdk/issues/2903)) ([9dce738](https://github.com/context-dot-dev/context-python-sdk/commit/9dce7389c698b8fb1faa0e238422ba703e2d0be6))

## [2.50.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.49.0...v2.50.0) (2026-11-12)


### Features

* **parse:** support WARC archives in parsing and scraping ([#2761](https://github.com/context-dot-dev/context-python-sdk/issues/2761)) ([d4d77b3](https://github.com/context-dot-dev/context-python-sdk/commit/d4d77b3945221d90836dc3063548ad26ab9073eb))
* **zdr:** accept zero data retention on people search and company search ([#2852](https://github.com/context-dot-dev/context-python-sdk/issues/2852)) ([0cc760d](https://github.com/context-dot-dev/context-python-sdk/commit/0cc760d45dd45993ad895b75661c6037598a6897))

## [2.49.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.48.0...v2.49.0) (2026-11-09)


### Features

* **batches:** let sitemap crawls choose which paths count as non-pages ([#2796](https://github.com/context-dot-dev/context-python-sdk/issues/2796)) ([83d96d1](https://github.com/context-dot-dev/context-python-sdk/commit/83d96d1fbe1f10c3e9dfa56ef15470fd1936b8f8))

## [2.48.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.47.0...v2.48.0) (2026-11-08)


### Features

* **batch:** raise batch submissions to 2,500 per minute per organization ([#2734](https://github.com/context-dot-dev/context-python-sdk/issues/2734)) ([62a1c82](https://github.com/context-dot-dev/context-python-sdk/commit/62a1c82b89c32dd2d0dae55a9c8351e79ca08349))

## [2.47.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.46.1...v2.47.0) (2026-11-07)


### Features

* **batch:** accept lightweight submissions and queue pending work ([#2683](https://github.com/context-dot-dev/context-python-sdk/issues/2683)) ([334f2f8](https://github.com/context-dot-dev/context-python-sdk/commit/334f2f89afcf647adb4482715b8153d4db3bd1b0))

## [2.46.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.46.0...v2.46.1) (2026-11-05)


### Documentation

* **logs:** say that a request log appears a few seconds after the request ([#2564](https://github.com/context-dot-dev/context-python-sdk/issues/2564)) ([199e36c](https://github.com/context-dot-dev/context-python-sdk/commit/199e36cc95572c3b7f2f1d06e15d6cbade080509))

## [2.46.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.45.1...v2.46.0) (2026-11-05)


### Features

* **scrape:** add Tripadvisor reviews parser ([#2508](https://github.com/context-dot-dev/context-python-sdk/issues/2508)) ([8251b05](https://github.com/context-dot-dev/context-python-sdk/commit/8251b05c84a761273ed9fc8d49e50fbd77c3d7c1))

## [2.45.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.45.0...v2.45.1) (2026-11-04)


### Refactors

* **fonts:** share font link schemas and inferred types ([899059e](https://github.com/context-dot-dev/context-python-sdk/commit/899059ec5b875faf148153daa2087f477b8725f8))

## [2.45.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.44.0...v2.45.0) (2026-11-02)


### Features

* **scrape:** read framework-embedded page data in the json format ([#2405](https://github.com/context-dot-dev/context-python-sdk/issues/2405)) ([f29b1f8](https://github.com/context-dot-dev/context-python-sdk/commit/f29b1f89280a78e01c57e9b583402fa5984cf928))

## [2.44.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.43.0...v2.44.0) (2026-11-01)


### Features

* **scrape:** return Yelp reviewer id and profile url in yelp-reviews ([#2402](https://github.com/context-dot-dev/context-python-sdk/issues/2402)) ([d030032](https://github.com/context-dot-dev/context-python-sdk/commit/d03003251219f888a00f0375e57d0449095ea518))

## [2.43.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.42.0...v2.43.0) (2026-10-31)


### Features

* **scrape:** add reddit-post prebuilt parser with full comment trees ([#2217](https://github.com/context-dot-dev/context-python-sdk/issues/2217)) ([fdbfb37](https://github.com/context-dot-dev/context-python-sdk/commit/fdbfb37e87536ac9d8e7533a93a46897bd003d3d))

## [2.42.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.41.1...v2.42.0) (2026-10-30)


### Features

* **scrape:** add Yelp reviews parser ([54d8fb4](https://github.com/context-dot-dev/context-python-sdk/commit/54d8fb46d52d5627b7b793d53fd54e11117f7f79))
* **scrape:** add Yelp search parser ([3d8428b](https://github.com/context-dot-dev/context-python-sdk/commit/3d8428bcf66793d9a2fbe5b3b8549143d9b71e53))

## [2.41.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.41.0...v2.41.1) (2026-10-29)


### Bug Fixes

* **scrape:** derive the /web/scrape request spec from its zod schema ([#2044](https://github.com/context-dot-dev/context-python-sdk/issues/2044)) ([27fa631](https://github.com/context-dot-dev/context-python-sdk/commit/27fa631a1f3dcb9b9a030cf87eb88f6d6b8370e1))

## [2.41.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.40.0...v2.41.0) (2026-10-28)


### Features

* **access-policies:** limit which websites API requests can reach ([#2213](https://github.com/context-dot-dev/context-python-sdk/issues/2213)) ([7d2cf48](https://github.com/context-dot-dev/context-python-sdk/commit/7d2cf482b8d06d5c20393693fca257ead637d0b5))
* **access-policies:** limit which websites API requests can reach ([#2213](https://github.com/context-dot-dev/context-python-sdk/issues/2213)) ([d2a0ffb](https://github.com/context-dot-dev/context-python-sdk/commit/d2a0ffb7e85adc6cf56252649b09825698541752))
* **access-policies:** limit which websites API requests can reach ([#2213](https://github.com/context-dot-dev/context-python-sdk/issues/2213)) ([5daf298](https://github.com/context-dot-dev/context-python-sdk/commit/5daf2980675ec760539ecd8729274340a0fb139e))
* **access-policies:** limit which websites API requests can reach ([#2213](https://github.com/context-dot-dev/context-python-sdk/issues/2213)) ([03a296d](https://github.com/context-dot-dev/context-python-sdk/commit/03a296d0a2ebc8dd34e73cf75ec262ad8e2eeb66))
* **access-policies:** limit which websites API requests can reach ([#2213](https://github.com/context-dot-dev/context-python-sdk/issues/2213)) ([e1fc5b0](https://github.com/context-dot-dev/context-python-sdk/commit/e1fc5b07bf4ac753af0bf5f512f0cc8bed2fa405))
* **brand:** support log-free brand and styleguide requests ([#2231](https://github.com/context-dot-dev/context-python-sdk/issues/2231)) ([7d2cf48](https://github.com/context-dot-dev/context-python-sdk/commit/7d2cf482b8d06d5c20393693fca257ead637d0b5))
* **brand:** support log-free brand and styleguide requests ([#2231](https://github.com/context-dot-dev/context-python-sdk/issues/2231)) ([d2a0ffb](https://github.com/context-dot-dev/context-python-sdk/commit/d2a0ffb7e85adc6cf56252649b09825698541752))
* **brand:** support log-free brand and styleguide requests ([#2231](https://github.com/context-dot-dev/context-python-sdk/issues/2231)) ([5daf298](https://github.com/context-dot-dev/context-python-sdk/commit/5daf2980675ec760539ecd8729274340a0fb139e))
* **brand:** support log-free brand and styleguide requests ([#2231](https://github.com/context-dot-dev/context-python-sdk/issues/2231)) ([03a296d](https://github.com/context-dot-dev/context-python-sdk/commit/03a296d0a2ebc8dd34e73cf75ec262ad8e2eeb66))
* **monitors:** add search target to watch the web for new developments ([#2215](https://github.com/context-dot-dev/context-python-sdk/issues/2215)) ([7d2cf48](https://github.com/context-dot-dev/context-python-sdk/commit/7d2cf482b8d06d5c20393693fca257ead637d0b5))
* **monitors:** add search target to watch the web for new developments ([#2215](https://github.com/context-dot-dev/context-python-sdk/issues/2215)) ([d2a0ffb](https://github.com/context-dot-dev/context-python-sdk/commit/d2a0ffb7e85adc6cf56252649b09825698541752))


### Bug Fixes

* **brand:** keep metadata-only usage logs for ZDR brand requests ([#2234](https://github.com/context-dot-dev/context-python-sdk/issues/2234)) ([7d2cf48](https://github.com/context-dot-dev/context-python-sdk/commit/7d2cf482b8d06d5c20393693fca257ead637d0b5))
* **brand:** keep metadata-only usage logs for ZDR brand requests ([#2234](https://github.com/context-dot-dev/context-python-sdk/issues/2234)) ([d2a0ffb](https://github.com/context-dot-dev/context-python-sdk/commit/d2a0ffb7e85adc6cf56252649b09825698541752))
* **brand:** keep metadata-only usage logs for ZDR brand requests ([#2234](https://github.com/context-dot-dev/context-python-sdk/issues/2234)) ([5daf298](https://github.com/context-dot-dev/context-python-sdk/commit/5daf2980675ec760539ecd8729274340a0fb139e))
* **openapi:** keep legacy batch inputs in the spec as deprecated ([#2225](https://github.com/context-dot-dev/context-python-sdk/issues/2225)) ([7d2cf48](https://github.com/context-dot-dev/context-python-sdk/commit/7d2cf482b8d06d5c20393693fca257ead637d0b5))
* **openapi:** keep legacy batch inputs in the spec as deprecated ([#2225](https://github.com/context-dot-dev/context-python-sdk/issues/2225)) ([d2a0ffb](https://github.com/context-dot-dev/context-python-sdk/commit/d2a0ffb7e85adc6cf56252649b09825698541752))
* **openapi:** keep legacy batch inputs in the spec as deprecated ([#2225](https://github.com/context-dot-dev/context-python-sdk/issues/2225)) ([5daf298](https://github.com/context-dot-dev/context-python-sdk/commit/5daf2980675ec760539ecd8729274340a0fb139e))
* **openapi:** keep legacy batch inputs in the spec as deprecated ([#2225](https://github.com/context-dot-dev/context-python-sdk/issues/2225)) ([03a296d](https://github.com/context-dot-dev/context-python-sdk/commit/03a296d0a2ebc8dd34e73cf75ec262ad8e2eeb66))
* **openapi:** keep legacy batch inputs in the spec as deprecated ([#2225](https://github.com/context-dot-dev/context-python-sdk/issues/2225)) ([e1fc5b0](https://github.com/context-dot-dev/context-python-sdk/commit/e1fc5b07bf4ac753af0bf5f512f0cc8bed2fa405))
* **openapi:** keep legacy batch inputs in the spec as deprecated ([#2225](https://github.com/context-dot-dev/context-python-sdk/issues/2225)) ([1e9f41e](https://github.com/context-dot-dev/context-python-sdk/commit/1e9f41edbdc2cc118b566921f543e72db281b7c3))
* **scrape:** restore Instagram profile posts from public pages ([#2233](https://github.com/context-dot-dev/context-python-sdk/issues/2233)) ([7d2cf48](https://github.com/context-dot-dev/context-python-sdk/commit/7d2cf482b8d06d5c20393693fca257ead637d0b5))

## [2.40.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.39.0...v2.40.0) (2026-10-27)


### Features

* **parse:** mark PDF page numbers inline in Markdown with includeNumberedPages ([#2110](https://github.com/context-dot-dev/context-python-sdk/issues/2110)) ([5cec8f8](https://github.com/context-dot-dev/context-python-sdk/commit/5cec8f8e05efba76b96456a811359d2df321040c))


### Bug Fixes

* **people:** split ultra people ranking on its strongest phrase signals ([#2209](https://github.com/context-dot-dev/context-python-sdk/issues/2209)) ([ac222a3](https://github.com/context-dot-dev/context-python-sdk/commit/ac222a384deaa45a459894556ae0cfc70ec21a5a))

## [2.39.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.38.0...v2.39.0) (2026-10-27)


### Features

* **people:** add ultra mode to people search ([#2149](https://github.com/context-dot-dev/context-python-sdk/issues/2149)) ([b7e350b](https://github.com/context-dot-dev/context-python-sdk/commit/b7e350be744bd50743dc693c2de6d69ff56a662a))


### Documentation

* **people:** note that complex ultra people searches can take up to 60 seconds ([#2206](https://github.com/context-dot-dev/context-python-sdk/issues/2206)) ([4e6ce7f](https://github.com/context-dot-dev/context-python-sdk/commit/4e6ce7ff8ed955fe6ba3fb7749199586f86c0576))

## [2.38.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.37.0...v2.38.0) (2026-10-27)


### Features

* **api:** serve a public OpenAPI spec and generate the SDKs from it ([#2075](https://github.com/context-dot-dev/context-python-sdk/issues/2075)) ([3681088](https://github.com/context-dot-dev/context-python-sdk/commit/3681088724909a3d05715851ec4e9a512fbcc794))

## [2.37.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.36.1...v2.37.0) (2026-10-23)


### Features

* **people:** publish people search in the API specification ([#2094](https://github.com/context-dot-dev/context-python-sdk/issues/2094)) ([60f3a0b](https://github.com/context-dot-dev/context-python-sdk/commit/60f3a0b9f4973d0c1b007a62c549cab2167cb19f))

## [2.36.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.36.0...v2.36.1) (2026-10-21)


### Documentation

* **openapi:** unify regex wording and shorten sourcePreference descriptions ([#2051](https://github.com/context-dot-dev/context-python-sdk/issues/2051)) ([31bdcb6](https://github.com/context-dot-dev/context-python-sdk/commit/31bdcb645ddb0bfb69e4bcbf6c0f16e8f8d1e353))

## [2.36.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.35.0...v2.36.0) (2026-10-21)


### Features

* **scrape:** add sourcePreference to choose between HTML conversion and published Markdown ([#2010](https://github.com/context-dot-dev/context-python-sdk/issues/2010)) ([1e9fdc8](https://github.com/context-dot-dev/context-python-sdk/commit/1e9fdc894e8a55c22294d8e19eeceb9e66ef1f0a))

## [2.35.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.34.2...v2.35.0) (2026-10-21)


### Features

* **batch:** follow only chosen languages in start_url crawls ([#2003](https://github.com/context-dot-dev/context-python-sdk/issues/2003)) ([9a47f59](https://github.com/context-dot-dev/context-python-sdk/commit/9a47f5909d505436db6d67662697d39c38b19e8d))

## [2.34.2](https://github.com/context-dot-dev/context-python-sdk/compare/v2.34.1...v2.34.2) (2026-10-21)


### Bug Fixes

* **openapi:** document request_id and key_metadata on every response in one place ([#2042](https://github.com/context-dot-dev/context-python-sdk/issues/2042)) ([da4b461](https://github.com/context-dot-dev/context-python-sdk/commit/da4b46189ab0b1547e86ffe25a024914a50d4f87))

## [2.34.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.34.0...v2.34.1) (2026-10-21)


### Bug Fixes

* **answers:** document request_id in the /web/answers response ([#2040](https://github.com/context-dot-dev/context-python-sdk/issues/2040)) ([4148e67](https://github.com/context-dot-dev/context-python-sdk/commit/4148e6730c5929f3e0be2b541cc41dd8ae3b5651))

## [2.34.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.33.0...v2.34.0) (2026-10-21)


### Features

* **web-search:** include Scholar papers for research queries ([#2009](https://github.com/context-dot-dev/context-python-sdk/issues/2009)) ([858ef2a](https://github.com/context-dot-dev/context-python-sdk/commit/858ef2abaf449ad0cfe9827f86a334f45ee9249a))

## [2.33.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.32.0...v2.33.0) (2026-10-21)


### Features

* **company-search:** charge two credits per request ([#2024](https://github.com/context-dot-dev/context-python-sdk/issues/2024)) ([da81337](https://github.com/context-dot-dev/context-python-sdk/commit/da8133784683b5412ab849bfe07dd48ec8a3088f))

## [2.32.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.31.1...v2.32.0) (2026-10-21)


### Features

* **company-search:** prepare public response contract ([#2021](https://github.com/context-dot-dev/context-python-sdk/issues/2021)) ([1799974](https://github.com/context-dot-dev/context-python-sdk/commit/1799974278841d4e165877cd512c66f078706f08))

## [2.31.1](https://github.com/context-dot-dev/context-python-sdk/compare/v2.31.0...v2.31.1) (2026-10-21)


### Bug Fixes

* **news:** return extended descriptions for index search ([#2019](https://github.com/context-dot-dev/context-python-sdk/issues/2019)) ([c4ed061](https://github.com/context-dot-dev/context-python-sdk/commit/c4ed061205073d2659d260b360c49376f16877f6))

## [2.31.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.30.0...v2.31.0) (2026-10-19)


### Features

* **crawl:** add exclude URL regex to crawl and sitemap endpoints ([#1982](https://github.com/context-dot-dev/context-python-sdk/issues/1982)) ([485d0ea](https://github.com/context-dot-dev/context-python-sdk/commit/485d0eaf2082192f2b38a15760ba4bd543e51549))

## [2.30.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.29.0...v2.30.0) (2026-10-19)


### Features

* **news:** add natural-language search to POST /news/search ([#1975](https://github.com/context-dot-dev/context-python-sdk/issues/1975)) ([66e94ad](https://github.com/context-dot-dev/context-python-sdk/commit/66e94ad8b81584d170268025a864f99b275c4ecf))

## [2.29.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.28.0...v2.29.0) (2026-10-18)


### Features

* **scrape:** add TikTok profile and video prebuilt parsers ([#1956](https://github.com/context-dot-dev/context-python-sdk/issues/1956)) ([91f3131](https://github.com/context-dot-dev/context-python-sdk/commit/91f3131c8dcdacb6bcd53574afdb771972211dde))

## [2.28.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.27.0...v2.28.0) (2026-10-18)


### Features

* **people:** allow enrichment on free plans ([#1961](https://github.com/context-dot-dev/context-python-sdk/issues/1961)) ([c7c2764](https://github.com/context-dot-dev/context-python-sdk/commit/c7c276439d6e5a9703e514e995adc82f8ddbe039))

## [2.27.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.26.0...v2.27.0) (2026-10-17)


### Features

* **brand:** add search metadata and country and language filters ([#1945](https://github.com/context-dot-dev/context-python-sdk/issues/1945)) ([ddd2963](https://github.com/context-dot-dev/context-python-sdk/commit/ddd2963168f36945ab13e33f0329788b3d751b40))
* **scrape:** add g2-reviews prebuilt parser ([#1933](https://github.com/context-dot-dev/context-python-sdk/issues/1933)) ([f91c76f](https://github.com/context-dot-dev/context-python-sdk/commit/f91c76fea710fddc8bcaa346f2763c12e647d51a))
* **scrape:** add google-maps-reviews prebuilt parser with oldest-first sort ([#1928](https://github.com/context-dot-dev/context-python-sdk/issues/1928)) ([ada9d68](https://github.com/context-dot-dev/context-python-sdk/commit/ada9d68e2d7ab7d70445ca2a5adea9af2bda3e06))
* **scrape:** add Instagram profile, post, and feed prebuilt parsers ([#1905](https://github.com/context-dot-dev/context-python-sdk/issues/1905)) ([fb329c9](https://github.com/context-dot-dev/context-python-sdk/commit/fb329c970d2ef2358bae048a845941eb3b427879))
* **search:** add languages filter to web search ([#1833](https://github.com/context-dot-dev/context-python-sdk/issues/1833)) ([01b289c](https://github.com/context-dot-dev/context-python-sdk/commit/01b289c6c206bf97b2c46b1eeb063eccfda7885c))

## [2.26.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.25.0...v2.26.0) (2026-10-16)


### Features

* **batch:** support Scrape Anything batches up to 100k URLs ([#1883](https://github.com/context-dot-dev/context-python-sdk/issues/1883)) ([f73f73b](https://github.com/context-dot-dev/context-python-sdk/commit/f73f73bc02b2b2838aad3a4ea1e05651cc688300))
* **scrape:** add App Store app and reviews prebuilt parsers ([#1859](https://github.com/context-dot-dev/context-python-sdk/issues/1859)) ([f54ba9d](https://github.com/context-dot-dev/context-python-sdk/commit/f54ba9d5fa61675848d01c26b25ce0cda8a5e67b))
* **scrape:** add emails prebuilt parser ([#1862](https://github.com/context-dot-dev/context-python-sdk/issues/1862)) ([f54ba9d](https://github.com/context-dot-dev/context-python-sdk/commit/f54ba9d5fa61675848d01c26b25ce0cda8a5e67b))
* **scrape:** add Google Play app and reviews prebuilt parsers ([#1857](https://github.com/context-dot-dev/context-python-sdk/issues/1857)) ([f54ba9d](https://github.com/context-dot-dev/context-python-sdk/commit/f54ba9d5fa61675848d01c26b25ce0cda8a5e67b))
* **scrape:** add links prebuilt parser ([#1865](https://github.com/context-dot-dev/context-python-sdk/issues/1865)) ([f54ba9d](https://github.com/context-dot-dev/context-python-sdk/commit/f54ba9d5fa61675848d01c26b25ce0cda8a5e67b))
* **scrape:** add phone-numbers prebuilt parser ([#1863](https://github.com/context-dot-dev/context-python-sdk/issues/1863)) ([f54ba9d](https://github.com/context-dot-dev/context-python-sdk/commit/f54ba9d5fa61675848d01c26b25ce0cda8a5e67b))
* **scrape:** list browser profiles and label them with descriptions ([#1914](https://github.com/context-dot-dev/context-python-sdk/issues/1914)) ([55aee7f](https://github.com/context-dot-dev/context-python-sdk/commit/55aee7fd589e4e9e4db5c6f9a31920c3a5b61da1))
* **search:** allow requesting a single result ([#1880](https://github.com/context-dot-dev/context-python-sdk/issues/1880)) ([c8faea0](https://github.com/context-dot-dev/context-python-sdk/commit/c8faea08299cb891d620b9db81f29d263f4b8279))

## [2.25.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.24.0...v2.25.0) (2026-10-14)


### Features

* **scrape:** add login profiles for authenticated scraping ([#1617](https://github.com/context-dot-dev/context-python-sdk/issues/1617)) ([7381d58](https://github.com/context-dot-dev/context-python-sdk/commit/7381d582894c1191e9ba7db82d8790e65864cc07))
* **scrape:** add prebuilt Google Maps parsing ([#1824](https://github.com/context-dot-dev/context-python-sdk/issues/1824)) ([9adfc8d](https://github.com/context-dot-dev/context-python-sdk/commit/9adfc8d32ade835d753fcc7a09c2ea9f7771206a))
* **web-search:** charge markdown per delivered page ([#1729](https://github.com/context-dot-dev/context-python-sdk/issues/1729)) ([75faef0](https://github.com/context-dot-dev/context-python-sdk/commit/75faef03014da39510e01c016306edd2e4a5c70f))


### Documentation

* demonstrate scraping formats throughout README ([78920ab](https://github.com/context-dot-dev/context-python-sdk/commit/78920ab980591450b5059e92fc4fa08291f2a05c))
* lead README with Context.dev capabilities ([fb0da87](https://github.com/context-dot-dev/context-python-sdk/commit/fb0da8704d73a7cb8dca63f8721f669ba0a49ef8))
* reconcile custom scraping README with generated examples ([b131ee5](https://github.com/context-dot-dev/context-python-sdk/commit/b131ee58a529d8de1791dd9d968dfb02eeb7f374))
* remove Stainless README attribution ([a11a64a](https://github.com/context-dot-dev/context-python-sdk/commit/a11a64a55740717c8dc63a1056a8c5f3a69f1159))

## [2.24.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.23.0...v2.24.0) (2026-10-07)


### Features

* **batches:** keep batch result files for 180 days ([#1638](https://github.com/context-dot-dev/context-python-sdk/issues/1638)) ([255e82e](https://github.com/context-dot-dev/context-python-sdk/commit/255e82e4a8d40cab7ae22f28d894100daa4f9978))
* **news:** add Google News sitemap feeds for 52 sites from the NEEDLE 4-star gaps ([#1612](https://github.com/context-dot-dev/context-python-sdk/issues/1612)) ([b62ca82](https://github.com/context-dot-dev/context-python-sdk/commit/b62ca8209e698447583ae71384f1750a868d3ee2))
* **search:** /web/search - for news results extend description with matching passages from article. ([7d9457b](https://github.com/context-dot-dev/context-python-sdk/commit/7d9457b59e14c7b71b98d161d9a2ecb9ebba6439))


### Bug Fixes

* **answers:** keep page links for the agent and only cite URLs it actually saw ([#1571](https://github.com/context-dot-dev/context-python-sdk/issues/1571)) ([7efb4e2](https://github.com/context-dot-dev/context-python-sdk/commit/7efb4e2fea19d36b7f6eee16c52d2abee4ceb0b6))
* **scrape:** keep the relevant sections of long pages for JSON extraction ([#1582](https://github.com/context-dot-dev/context-python-sdk/issues/1582)) ([18c86ae](https://github.com/context-dot-dev/context-python-sdk/commit/18c86ae79d1505f3c473a5f5a278b71a0e12e2d4))
* **search:** shorter default page-read budget and blocked-page codes for search results ([#1573](https://github.com/context-dot-dev/context-python-sdk/issues/1573)) ([70af317](https://github.com/context-dot-dev/context-python-sdk/commit/70af3174133f10758be00737e70ab049267f45ff))

## [2.23.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.22.0...v2.23.0) (2026-09-30)


### Features

* **logs:** serve request logs at /org/logs ([#1442](https://github.com/context-dot-dev/context-python-sdk/issues/1442)) ([6bf1a78](https://github.com/context-dot-dev/context-python-sdk/commit/6bf1a789258cf81002a924b68c767ea54f16cea8))
* **scrape:** accept documents up to 50 MB ([#1436](https://github.com/context-dot-dev/context-python-sdk/issues/1436)) ([da38d3c](https://github.com/context-dot-dev/context-python-sdk/commit/da38d3c46c444f157697e4056062f235968f948d))
* **scrape:** add productParams.dedupeImages, always run product AI fallback ([#1423](https://github.com/context-dot-dev/context-python-sdk/issues/1423)) ([c3581f5](https://github.com/context-dot-dev/context-python-sdk/commit/c3581f52a077901a6ee751087ea7617f40aa5c07))
* **scrape:** default POST /web/scrape deadline to 90s ([#1428](https://github.com/context-dot-dev/context-python-sdk/issues/1428)) ([64ee998](https://github.com/context-dot-dev/context-python-sdk/commit/64ee998898b3dadc8a8e215cfcc6c84255ada77e))


### Bug Fixes

* **api:** derive OpenAPI request docs from runtime Zod schemas ([#1421](https://github.com/context-dot-dev/context-python-sdk/issues/1421)) ([5408b40](https://github.com/context-dot-dev/context-python-sdk/commit/5408b4015672d8864e26ca53b44643699f4823fe))

## [2.22.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.21.0...v2.22.0) (2026-09-29)


### Features

* **answers:** route people and company research with faster answers ([#1336](https://github.com/context-dot-dev/context-python-sdk/issues/1336)) ([d4d0af6](https://github.com/context-dot-dev/context-python-sdk/commit/d4d0af6e3e04dbf1380290a9c01c67836081317b))
* **api:** explain failed scrape outputs and fix agent-reported bugs ([#1360](https://github.com/context-dot-dev/context-python-sdk/issues/1360)) ([1a159d4](https://github.com/context-dot-dev/context-python-sdk/commit/1a159d49ceae5908d69829bbb3db722b772d5076))
* **monitors:** support browser actions on page monitors ([#1365](https://github.com/context-dot-dev/context-python-sdk/issues/1365)) ([7918ce8](https://github.com/context-dot-dev/context-python-sdk/commit/7918ce89df06e6f08aa702702c19eda9be64ac62))
* **scrape:** default cache age to three days and allow one year ([#1339](https://github.com/context-dot-dev/context-python-sdk/issues/1339)) ([a954487](https://github.com/context-dot-dev/context-python-sdk/commit/a9544875d35781ec4c525b1e486a8c09897ba732))
* **search:** add highlights to web search and bill page reads per 10 results ([#1387](https://github.com/context-dot-dev/context-python-sdk/issues/1387)) ([ade0fa2](https://github.com/context-dot-dev/context-python-sdk/commit/ade0fa2100288446b36a3b0f427495ee33738007))
* **web-search:** extend page cache defaults ([#1408](https://github.com/context-dot-dev/context-python-sdk/issues/1408)) ([e7cd1ff](https://github.com/context-dot-dev/context-python-sdk/commit/e7cd1ff866998f2fea75381aa98207fceeed073c))


### Bug Fixes

* **api:** document search domain limits and clarify scrape parameter errors ([#1388](https://github.com/context-dot-dev/context-python-sdk/issues/1388)) ([2a68e19](https://github.com/context-dot-dev/context-python-sdk/commit/2a68e199736b36ac9cfba3b57bbe9985846c4da9))
* **scrape:** resolve extracted URLs from source references ([#1333](https://github.com/context-dot-dev/context-python-sdk/issues/1333)) ([f5ec408](https://github.com/context-dot-dev/context-python-sdk/commit/f5ec408f31a347b345c21e741a8d5a5a760f38c9))


### Documentation

* **openapi:** complete concise API reference metadata ([#1329](https://github.com/context-dot-dev/context-python-sdk/issues/1329)) ([b19d687](https://github.com/context-dot-dev/context-python-sdk/commit/b19d687995b13dfe3b495ef839356cd9c0b6bf32))
* **scrape:** rename endpoint to Scrape Anything ([#1341](https://github.com/context-dot-dev/context-python-sdk/issues/1341)) ([928e7f5](https://github.com/context-dot-dev/context-python-sdk/commit/928e7f5daac3582442bf28bfcdff4d2435d4a2f4))

## [2.21.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.20.0...v2.21.0) (2026-09-27)


### Features

* **feedback:** add agent feedback endpoint ([#1322](https://github.com/context-dot-dev/context-python-sdk/issues/1322)) ([959b17f](https://github.com/context-dot-dev/context-python-sdk/commit/959b17f9efdad40c29091bc8b7429b01984b27ca))
* **highlights:** preserve Markdown structure in scrape excerpts ([#1236](https://github.com/context-dot-dev/context-python-sdk/issues/1236)) ([d002c89](https://github.com/context-dot-dev/context-python-sdk/commit/d002c89acd4b227769cfadb65da0558196e0dc65))
* **scrape:** enable highlights with zero data retention ([#1246](https://github.com/context-dot-dev/context-python-sdk/issues/1246)) ([0459b42](https://github.com/context-dot-dev/context-python-sdk/commit/0459b4230713eff50beb67a903fe8bdd65bb92b8))


### Bug Fixes

* **openapi:** document exclusive news filters ([#1265](https://github.com/context-dot-dev/context-python-sdk/issues/1265)) ([4e63b62](https://github.com/context-dot-dev/context-python-sdk/commit/4e63b620b7e8203bba480acca745d50b037150f9))
* **scrape:** only flag partial success when a requested format succeeds ([#1325](https://github.com/context-dot-dev/context-python-sdk/issues/1325)) ([9a5597d](https://github.com/context-dot-dev/context-python-sdk/commit/9a5597dcc1faf9cf4e452337464e020833d02d42))
* **scrape:** preserve successful formats when other outputs fail ([#1263](https://github.com/context-dot-dev/context-python-sdk/issues/1263)) ([e1761c5](https://github.com/context-dot-dev/context-python-sdk/commit/e1761c5c1ec14d6c0276e933f0aa388e056f36de))
* **scrape:** retain highlight headings only when needed ([#1245](https://github.com/context-dot-dev/context-python-sdk/issues/1245)) ([a76377d](https://github.com/context-dot-dev/context-python-sdk/commit/a76377ddf7f9cc5baa002ac87ee3e0c032601a91))

## [2.20.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.19.0...v2.20.0) (2026-09-23)


### Features

* **answers:** add live web research with fast and ultra modes ([#954](https://github.com/context-dot-dev/context-python-sdk/issues/954)) ([653bc8c](https://github.com/context-dot-dev/context-python-sdk/commit/653bc8c3f9dd7a2fd67845d156aeacf1f631eba3))
* **api-keys:** enforce scoped API key permissions ([#1038](https://github.com/context-dot-dev/context-python-sdk/issues/1038)) ([f883f60](https://github.com/context-dot-dev/context-python-sdk/commit/f883f60c1b2a315c7d1a2907334b794db5d09c91))
* **api:** api update ([3c5c2c3](https://github.com/context-dot-dev/context-python-sdk/commit/3c5c2c39164d0be19c17949180c73937140687ea))
* **api:** api update ([3a29950](https://github.com/context-dot-dev/context-python-sdk/commit/3a29950c03cfa9deab35b08061f295d5a2b2c092))
* **api:** api update ([0a68836](https://github.com/context-dot-dev/context-python-sdk/commit/0a68836a31d685598a8f491f723970f8ea4e71f8))
* **api:** api update ([288c743](https://github.com/context-dot-dev/context-python-sdk/commit/288c7436453a199728d8b9407c0a51e83e0c0718))
* **api:** api update ([2bdb356](https://github.com/context-dot-dev/context-python-sdk/commit/2bdb356049b2611469b28d34c9ddcc990a629525))
* **api:** api update ([2ac4e0c](https://github.com/context-dot-dev/context-python-sdk/commit/2ac4e0c1b06711b284477705f83d20e0c1dd83f5))
* **api:** api update ([68cb98c](https://github.com/context-dot-dev/context-python-sdk/commit/68cb98ca3b510157f56d34ed0cf598d7cae3b988))
* **api:** api update ([253db7d](https://github.com/context-dot-dev/context-python-sdk/commit/253db7d8a9129f323b2a56b82bd5e780bcd8bf86))
* **api:** api update ([740b2d4](https://github.com/context-dot-dev/context-python-sdk/commit/740b2d42d9e897eefd273779ab2a62c285c3b84f))
* **api:** api update ([07e8016](https://github.com/context-dot-dev/context-python-sdk/commit/07e80168ee24305f42bfac338ee85d676e9601d7))
* **api:** api update ([499fb3f](https://github.com/context-dot-dev/context-python-sdk/commit/499fb3fdef35838f9c631560b2bc073b73f3a04a))
* **api:** api update ([853f56b](https://github.com/context-dot-dev/context-python-sdk/commit/853f56b503807b1bb41f4ca26800b56fc41e395c))
* **api:** api update ([b2b2312](https://github.com/context-dot-dev/context-python-sdk/commit/b2b2312efd4957bb5323718bcdc2cc1bb709e667))
* **api:** api update ([040f31d](https://github.com/context-dot-dev/context-python-sdk/commit/040f31d9ff3c297156b913be31d77a39046ccd5b))
* **api:** api update ([cbf9c43](https://github.com/context-dot-dev/context-python-sdk/commit/cbf9c43bd14c3eb845ff45bf4e6e0e7c18fae5aa))
* **api:** api update ([06c5d6c](https://github.com/context-dot-dev/context-python-sdk/commit/06c5d6cb6e41c9557eac78249da5460f999e12c6))
* **api:** api update ([3935a16](https://github.com/context-dot-dev/context-python-sdk/commit/3935a1695972bbe75c7035ec89efd2877be71f90))
* **api:** api update ([6f0f3fb](https://github.com/context-dot-dev/context-python-sdk/commit/6f0f3fbc0966c2b69a4fa594204d6cb8b115ec60))
* **api:** api update ([d9a026d](https://github.com/context-dot-dev/context-python-sdk/commit/d9a026d6526e93e54ec2fcddc7ee7988748370c8))
* **api:** api update ([da261be](https://github.com/context-dot-dev/context-python-sdk/commit/da261be4676883e2a8e85ca0b4b7be887a24e85b))
* **api:** api update ([3688eab](https://github.com/context-dot-dev/context-python-sdk/commit/3688eab17dcc2546c3e9c7249d15be912354012c))
* **api:** api update ([63b8964](https://github.com/context-dot-dev/context-python-sdk/commit/63b89645bfe4a82faeee952478ff7fe8f33e1c59))
* **api:** api update ([6d99f45](https://github.com/context-dot-dev/context-python-sdk/commit/6d99f453a62eb95134599a6e1d9c648788dfe3b7))
* **api:** api update ([ff409ed](https://github.com/context-dot-dev/context-python-sdk/commit/ff409edadd0a514fa22948f8abd741b9676ca1b6))
* **api:** api update ([925ed2c](https://github.com/context-dot-dev/context-python-sdk/commit/925ed2c6ec48e165f9807101bbbfdbda9c668709))
* **api:** api update ([3f3a903](https://github.com/context-dot-dev/context-python-sdk/commit/3f3a90368fe919e2d727f484db792ca2d631f3bf))
* **api:** api update ([226b29c](https://github.com/context-dot-dev/context-python-sdk/commit/226b29c8e73b0c785ad9c2692225cfac44365395))
* **api:** api update ([bbcd1c1](https://github.com/context-dot-dev/context-python-sdk/commit/bbcd1c1d42b9a2080dff7ff42ce7028339d94c25))
* **api:** api update ([4432665](https://github.com/context-dot-dev/context-python-sdk/commit/443266595a9dec4e7ccc081ea1d4967985cb7d67))
* **api:** api update ([94fa1f1](https://github.com/context-dot-dev/context-python-sdk/commit/94fa1f1ee791691e9e65e4d437dd7ce5f619087a))
* **api:** api update ([4ae29fb](https://github.com/context-dot-dev/context-python-sdk/commit/4ae29fb780a4c6d971e2f77d9e7572ba12ccc8a5))
* **api:** api update ([08d9b02](https://github.com/context-dot-dev/context-python-sdk/commit/08d9b029637ba08b636b653659427c9f21f9f9ce))
* **api:** api update ([8592c63](https://github.com/context-dot-dev/context-python-sdk/commit/8592c635674b01bcefbc5563bc53b98e90859b0c))
* **api:** api update ([7d2dfb5](https://github.com/context-dot-dev/context-python-sdk/commit/7d2dfb58157434152a853aebcd4f1289c2e30bd6))
* **api:** api update ([1aa99f7](https://github.com/context-dot-dev/context-python-sdk/commit/1aa99f71f83593bb9822fd5aa8d84f80f932971f))
* **api:** api update ([dac3f38](https://github.com/context-dot-dev/context-python-sdk/commit/dac3f38751139f40031ab70750a7831cbb9f42be))
* **api:** api update ([921eaa8](https://github.com/context-dot-dev/context-python-sdk/commit/921eaa8d1682df7ba9d70855fcb700b336465c7c))
* **api:** api update ([3e75380](https://github.com/context-dot-dev/context-python-sdk/commit/3e753806bd5077a81f62d797021c15067a0daffe))
* **api:** api update ([3b9e64f](https://github.com/context-dot-dev/context-python-sdk/commit/3b9e64f5dddd1992ea79f0dc88da7f3131f7e43d))
* **api:** api update ([9f486e7](https://github.com/context-dot-dev/context-python-sdk/commit/9f486e7d1067b55375977f6fc1f2520093eeb4d6))
* **api:** api update ([94c1bb6](https://github.com/context-dot-dev/context-python-sdk/commit/94c1bb60cde333694a5f62b2526603b79d8fd62a))
* **api:** api update ([d0f20d7](https://github.com/context-dot-dev/context-python-sdk/commit/d0f20d706a262ca3b5fbd904c4d2816e589d7532))
* **api:** api update ([4fb738f](https://github.com/context-dot-dev/context-python-sdk/commit/4fb738fd4527cdeef0448c4d79d31ad513e20e50))
* **api:** api update ([a72ac3e](https://github.com/context-dot-dev/context-python-sdk/commit/a72ac3e859ada135b723a985fd9e79696a5389de))
* **api:** api update ([b34463f](https://github.com/context-dot-dev/context-python-sdk/commit/b34463f5a6d2d48511bb83b07517843643eb6994))
* **api:** api update ([964c4b0](https://github.com/context-dot-dev/context-python-sdk/commit/964c4b09c0b9a2fc91e970e2a9c3e89c26f135c6))
* **api:** api update ([fa060eb](https://github.com/context-dot-dev/context-python-sdk/commit/fa060eb4af5f793ea68661e8e8ec759e77cf4729))
* **api:** api update ([f63569e](https://github.com/context-dot-dev/context-python-sdk/commit/f63569e84571a403cd05fbff990ea991b83e0821))
* **api:** api update ([79826c4](https://github.com/context-dot-dev/context-python-sdk/commit/79826c4324757cb3f32a4a0392d94d7093d39562))
* **api:** api update ([4bbf3b1](https://github.com/context-dot-dev/context-python-sdk/commit/4bbf3b1ad847353571b27118e0875bb2ff96c0c7))
* **api:** api update ([41ee2e8](https://github.com/context-dot-dev/context-python-sdk/commit/41ee2e823e3a91c608861da5fe46b263518c223e))
* **api:** api update ([000bd7c](https://github.com/context-dot-dev/context-python-sdk/commit/000bd7c50e673065f0023267aea7457f3bb1f6d9))
* **api:** api update ([a2650d4](https://github.com/context-dot-dev/context-python-sdk/commit/a2650d40a7422733a94b1f2e7e558144230189a0))
* **api:** api update ([c15ed56](https://github.com/context-dot-dev/context-python-sdk/commit/c15ed56b283f8fe464891afda1566b74b120e2d5))
* **api:** api update ([fd00858](https://github.com/context-dot-dev/context-python-sdk/commit/fd00858ed8bc9806aebdb5f5c352d119ab2466d1))
* **api:** api update ([789eb86](https://github.com/context-dot-dev/context-python-sdk/commit/789eb8671cd52aba441a03c0139f6993455b5f4d))
* **api:** api update ([33f8f8a](https://github.com/context-dot-dev/context-python-sdk/commit/33f8f8a08a90748790a99c3cc7ce7a573af9575f))
* **api:** api update ([de020ba](https://github.com/context-dot-dev/context-python-sdk/commit/de020ba84656fed630deec2bf184ce4ca532f7b0))
* **api:** api update ([e9fb3b8](https://github.com/context-dot-dev/context-python-sdk/commit/e9fb3b8875c03ee4d0e259a7a26bde6592693f55))
* **api:** api update ([5e04d2a](https://github.com/context-dot-dev/context-python-sdk/commit/5e04d2ae7fdc512f33b30a572cdf6ff9e559b17e))
* **api:** api update ([5c97d99](https://github.com/context-dot-dev/context-python-sdk/commit/5c97d9910c3ea61b4440d3d3dde189b62f4de2b6))
* **api:** api update ([619b078](https://github.com/context-dot-dev/context-python-sdk/commit/619b0786fee0438ec5f866dd4ec192265fe48a66))
* **api:** api update ([fc0ae29](https://github.com/context-dot-dev/context-python-sdk/commit/fc0ae29ae44c8a3cac7a9ac7294ff818634a442c))
* **api:** api update ([6721d0b](https://github.com/context-dot-dev/context-python-sdk/commit/6721d0bb8b04b536a28ebc5dfbda87358ccb2f2b))
* **api:** api update ([713964b](https://github.com/context-dot-dev/context-python-sdk/commit/713964bbe1868905959b6758a3da528ded51316e))
* **api:** api update ([69e2b8a](https://github.com/context-dot-dev/context-python-sdk/commit/69e2b8a0afc595b9da680a1c76f2b0dc581f709d))
* **api:** api update ([06f5e93](https://github.com/context-dot-dev/context-python-sdk/commit/06f5e93deea22c2b395703e10ecca554e086c7c2))
* **api:** api update ([7ef921a](https://github.com/context-dot-dev/context-python-sdk/commit/7ef921a84ef020f5c31458d3975be33e5befd065))
* **api:** api update ([dc7ab0d](https://github.com/context-dot-dev/context-python-sdk/commit/dc7ab0d30bd79c5f24b502a1d22e5b8602cbfd50))
* **api:** api update ([2b2246d](https://github.com/context-dot-dev/context-python-sdk/commit/2b2246dfde12d977b938a90f4938014ef2695eb8))
* **api:** api update ([cd90e97](https://github.com/context-dot-dev/context-python-sdk/commit/cd90e97f36bc6adcf790522df90edb2640f3f510))
* **api:** api update ([edeabb0](https://github.com/context-dot-dev/context-python-sdk/commit/edeabb036e0a5f8730fd0175fcd2fd42d4156b05))
* **api:** api update ([5b94819](https://github.com/context-dot-dev/context-python-sdk/commit/5b9481966d0e279462f6cdea930cd738871239ee))
* **api:** api update ([cd6cf45](https://github.com/context-dot-dev/context-python-sdk/commit/cd6cf45c0dbc402fa7c4d5b8625ec16b5ad35390))
* **api:** api update ([9ce9d85](https://github.com/context-dot-dev/context-python-sdk/commit/9ce9d85f8e031578b3d15f8c951c0276e610bac5))
* **api:** api update ([cc8337c](https://github.com/context-dot-dev/context-python-sdk/commit/cc8337ce84b6aaace1afb8eceef0cf944b10fd6f))
* **api:** api update ([3758473](https://github.com/context-dot-dev/context-python-sdk/commit/3758473b755cd5624e8cdcdc63e30075f3b3860c))
* **api:** api update ([d41b2b0](https://github.com/context-dot-dev/context-python-sdk/commit/d41b2b0e278d2c2b6a0d04e4890c2b5f0f518560))
* **api:** api update ([23cc0fb](https://github.com/context-dot-dev/context-python-sdk/commit/23cc0fbc81f823fb5da255c58b2f493fbcd0be68))
* **api:** api update ([e3419e4](https://github.com/context-dot-dev/context-python-sdk/commit/e3419e41b590900a86e7b69309e32b716a61c558))
* **api:** api update ([9706153](https://github.com/context-dot-dev/context-python-sdk/commit/97061533bf1bfebbba56574529b4cd2f69863edc))
* **api:** api update ([3649236](https://github.com/context-dot-dev/context-python-sdk/commit/3649236ff759877e620e926e79e6cf22c9412fec))
* **api:** api update ([0784f70](https://github.com/context-dot-dev/context-python-sdk/commit/0784f706c7fa35b48bff168a66d76f20ad262c9d))
* **api:** api update ([cd23fbc](https://github.com/context-dot-dev/context-python-sdk/commit/cd23fbc9f0b423246699f3cc78a9ce3b734f1acf))
* **api:** api update ([aed2184](https://github.com/context-dot-dev/context-python-sdk/commit/aed2184efdd3c73b45e3df6993147b3d92414070))
* **api:** api update ([4fea286](https://github.com/context-dot-dev/context-python-sdk/commit/4fea2861863c56e66881dbe898f12365c794568c))
* **api:** api update ([c24a182](https://github.com/context-dot-dev/context-python-sdk/commit/c24a18236e7f9a4c9d84d6ead4ec0fecbdcf77fc))
* **api:** api update ([c9c388e](https://github.com/context-dot-dev/context-python-sdk/commit/c9c388ecb41827df93f98ac8aa3c8f5ce754a13e))
* **api:** api update ([000bcaf](https://github.com/context-dot-dev/context-python-sdk/commit/000bcaf0580c5d38f98e730ddb953e71616dfcdb))
* **api:** api update ([4414309](https://github.com/context-dot-dev/context-python-sdk/commit/44143096ff66ae5496da41914dada2fed689f4db))
* **api:** api update ([494fae6](https://github.com/context-dot-dev/context-python-sdk/commit/494fae61c5dc13356848f8cd4c8c3f901e84a99c))
* **api:** api update ([83063fc](https://github.com/context-dot-dev/context-python-sdk/commit/83063fc4358dde5756a27d9a30e4eaf48929ff58))
* **api:** api update ([7ce5f5b](https://github.com/context-dot-dev/context-python-sdk/commit/7ce5f5b35800d3dee0d8505c56a158b457868bdb))
* **api:** api update ([90dcf23](https://github.com/context-dot-dev/context-python-sdk/commit/90dcf237bc7ee1363ad988e68bb62003d1784d5e))
* **api:** api update ([512bf26](https://github.com/context-dot-dev/context-python-sdk/commit/512bf2610e59733e0e950531ca9e6018a5446672))
* **api:** api update ([f98376c](https://github.com/context-dot-dev/context-python-sdk/commit/f98376cf22a331138f716f8abeb4458a8e1e38c2))
* **api:** api update ([9ddc161](https://github.com/context-dot-dev/context-python-sdk/commit/9ddc161215cd12384152295997b95d5ac44bec08))
* **api:** api update ([639075e](https://github.com/context-dot-dev/context-python-sdk/commit/639075e0a0aa6203375592b8b67438ae0719ca26))
* **api:** api update ([707a6c3](https://github.com/context-dot-dev/context-python-sdk/commit/707a6c3e49096e2248ec9e4ae7e683138647c2d6))
* **api:** api update ([bbc2458](https://github.com/context-dot-dev/context-python-sdk/commit/bbc2458c38933208b22e234d6bf1f1ffee7f883e))
* **api:** api update ([241bacf](https://github.com/context-dot-dev/context-python-sdk/commit/241bacf196c1e316aef39429e3919fda1c5a78eb))
* **api:** api update ([648e71b](https://github.com/context-dot-dev/context-python-sdk/commit/648e71bf7afb870dceafe6485bf47932c74ebe1b))
* **api:** api update ([656e585](https://github.com/context-dot-dev/context-python-sdk/commit/656e585bcdf228d8651cdab5ee37f1119a51eafa))
* **api:** api update ([3fc9944](https://github.com/context-dot-dev/context-python-sdk/commit/3fc9944ff014539c18e0216b93c936c1df2b0219))
* **api:** api update ([b9374f5](https://github.com/context-dot-dev/context-python-sdk/commit/b9374f57a2a0ed207c39e80b6fbf710bbe170e11))
* **api:** api update ([51e02cd](https://github.com/context-dot-dev/context-python-sdk/commit/51e02cd1487c13ee0cd96a4ab10bb17108bde531))
* **api:** api update ([cb80f56](https://github.com/context-dot-dev/context-python-sdk/commit/cb80f56cf54377fe4a80927eecaf3391e2e51622))
* **api:** api update ([b6df2d5](https://github.com/context-dot-dev/context-python-sdk/commit/b6df2d5e74a018e70fdb3a8dd61fdb388699ef39))
* **api:** api update ([e74edce](https://github.com/context-dot-dev/context-python-sdk/commit/e74edce25aa7523b51f814b402e4aac635e91913))
* **api:** api update ([f502ad6](https://github.com/context-dot-dev/context-python-sdk/commit/f502ad62ce34a4f0677272bec3260cb09e1c535d))
* **api:** api update ([e04913b](https://github.com/context-dot-dev/context-python-sdk/commit/e04913ba154a94938a61cf8e0e6ea595abdcc9ab))
* **api:** api update ([38a4e7f](https://github.com/context-dot-dev/context-python-sdk/commit/38a4e7f37ec82795600b81181833d1899b8f55d5))
* **api:** api update ([4a10229](https://github.com/context-dot-dev/context-python-sdk/commit/4a102292482af5d8e25c6ccf56bdb18999cdb465))
* **api:** api update ([c4538b4](https://github.com/context-dot-dev/context-python-sdk/commit/c4538b459e6dcee56fb4b2ca85c94db4589d4318))
* **api:** api update ([5cc1e7d](https://github.com/context-dot-dev/context-python-sdk/commit/5cc1e7d56a2bc8210d4b2b06c581459cea572210))
* **api:** enable ZDR on remaining AI endpoints via OpenAI ([#1099](https://github.com/context-dot-dev/context-python-sdk/issues/1099)) ([0dcc693](https://github.com/context-dot-dev/context-python-sdk/commit/0dcc6937508fc0307c41e7d4b0b088d9adb96feb))
* **api:** manual updates ([4f84467](https://github.com/context-dot-dev/context-python-sdk/commit/4f84467a599b7c80702e95b027e87584ba6d07a7))
* **api:** manual updates ([a62c8a4](https://github.com/context-dot-dev/context-python-sdk/commit/a62c8a49822503dbc13baa8258476b732c2b4e43))
* **api:** manual updates ([d26f4e8](https://github.com/context-dot-dev/context-python-sdk/commit/d26f4e842387b630ba30fcb291bbcdbad610d28c))
* **api:** manual updates ([f32255d](https://github.com/context-dot-dev/context-python-sdk/commit/f32255d61d0e43804dacbfc7b578bd909899db61))
* **api:** manual updates ([e75ea61](https://github.com/context-dot-dev/context-python-sdk/commit/e75ea615fc7e9dba2d84ebc9bd4e4f8c19f98512))
* **api:** manual updates ([538a766](https://github.com/context-dot-dev/context-python-sdk/commit/538a76606adf7e885ad2f953ea62ae2ac8b9e29a))
* **api:** manual updates ([4aa172e](https://github.com/context-dot-dev/context-python-sdk/commit/4aa172e6efe35e35b050168b4f4ab3102651a935))
* **api:** manual updates ([63d9bdf](https://github.com/context-dot-dev/context-python-sdk/commit/63d9bdfc771270ccecff225a339af6ec51dfc1f7))
* **api:** manual updates ([f80c306](https://github.com/context-dot-dev/context-python-sdk/commit/f80c3061d969b6650d9f5a2f9df5ca8f371e14d7))
* **api:** manual updates ([9aecc62](https://github.com/context-dot-dev/context-python-sdk/commit/9aecc620c9ab42cb2453afb104022486dab7339f))
* **api:** manual updates ([1ebc67e](https://github.com/context-dot-dev/context-python-sdk/commit/1ebc67ec3c939ad1becf27cf48780454ef60d583))
* **api:** manual updates ([bce4c91](https://github.com/context-dot-dev/context-python-sdk/commit/bce4c91688d28054c361ee403be2333229a33f41))
* **api:** manual updates ([b79c985](https://github.com/context-dot-dev/context-python-sdk/commit/b79c9856d25222663dcb28637b048dc6ea092c76))
* **api:** manual updates ([93da641](https://github.com/context-dot-dev/context-python-sdk/commit/93da64127f9de0af6154364d5a99b8a2b43534f8))
* **api:** manual updates ([48fb2f9](https://github.com/context-dot-dev/context-python-sdk/commit/48fb2f9f13444c2a9723b8f6e9d3299970cfe52c))
* **api:** manual updates ([d23341d](https://github.com/context-dot-dev/context-python-sdk/commit/d23341d351fdd33e0f101f532fc00b7af753c229))
* **api:** manual updates ([985bdda](https://github.com/context-dot-dev/context-python-sdk/commit/985bdda494fb493203a3b1db746c5c00c63199d1))
* **api:** manual updates ([2af78a4](https://github.com/context-dot-dev/context-python-sdk/commit/2af78a43c1e9b5654668e82c009b679dc3ae8e73))
* **api:** manual updates ([d6acbc6](https://github.com/context-dot-dev/context-python-sdk/commit/d6acbc6552d84e58a6ff7a9e99952a2a7a624647))
* **api:** manual updates ([ec8ff2d](https://github.com/context-dot-dev/context-python-sdk/commit/ec8ff2d2a0d84fcb0c05791fa913441c60ed9c24))
* **api:** manual updates ([e40b811](https://github.com/context-dot-dev/context-python-sdk/commit/e40b8117067dece6aaef3ca122b655f1808be1a3))
* **api:** manual updates ([8304083](https://github.com/context-dot-dev/context-python-sdk/commit/830408303450a4b85dfd444a2c4790cc8fecf292))
* **api:** manual updates ([3285d21](https://github.com/context-dot-dev/context-python-sdk/commit/3285d21cae790e5529ba6fcd7a79612ffc7e7738))
* **api:** return request_id on every response ([6904a7c](https://github.com/context-dot-dev/context-python-sdk/commit/6904a7ca6d23a4602fa42135476515d094a2f382))
* **api:** unify timeout configuration and return partial results ([#1030](https://github.com/context-dot-dev/context-python-sdk/issues/1030)) ([3677eab](https://github.com/context-dot-dev/context-python-sdk/commit/3677eab5d7a1b56f54b41435d8d9a6db8617439f))
* **billing:** charge for 404s and skip fraud accounting ([#1152](https://github.com/context-dot-dev/context-python-sdk/issues/1152)) ([fc642b8](https://github.com/context-dot-dev/context-python-sdk/commit/fc642b80cb4254d33cec07df305a262b1f8dbe00))
* initial stlc build ([bab3e14](https://github.com/context-dot-dev/context-python-sdk/commit/bab3e142cf69a78b51578fe10c82921259210b99))
* **internal/types:** support eagerly validating pydantic iterators ([6386dc9](https://github.com/context-dot-dev/context-python-sdk/commit/6386dc9f7931b592a5c9aa2874debae51a8f7276))
* **internal:** implement indices array format for query and form serialization ([6f40553](https://github.com/context-dot-dev/context-python-sdk/commit/6f40553d0aebcb2ecdc082481c656a89cb48b330))
* **logs:** expose request log endpoints in SDKs ([#1025](https://github.com/context-dot-dev/context-python-sdk/issues/1025)) ([74461ed](https://github.com/context-dot-dev/context-python-sdk/commit/74461ed4655656dd1e869c3bc958aa6c93ffd50e))
* **monitors:** add page selector filters ([#1037](https://github.com/context-dot-dev/context-python-sdk/issues/1037)) ([b48d886](https://github.com/context-dot-dev/context-python-sdk/commit/b48d88645c1539cbbe76684497f8cbd175af2fb6))
* **products:** extract ProductGroup variants with images ([#1124](https://github.com/context-dot-dev/context-python-sdk/issues/1124)) ([2fdcf25](https://github.com/context-dot-dev/context-python-sdk/commit/2fdcf259a99b97d1f4a64c19f20594fa23324208))
* **scrape:** add cache age support to byte downloads ([#1171](https://github.com/context-dot-dev/context-python-sdk/issues/1171)) ([542c639](https://github.com/context-dot-dev/context-python-sdk/commit/542c639df7fb516215c476429ddc9d2017cbcf57))
* **scrape:** add CSS extraction rules to HTML scraping ([#1146](https://github.com/context-dot-dev/context-python-sdk/issues/1146)) ([53fa41c](https://github.com/context-dot-dev/context-python-sdk/commit/53fa41c8209fba265ed7fdc292ce6dabdd72c3e1))
* **scrape:** add highlights format to POST /web/scrape ([#1210](https://github.com/context-dot-dev/context-python-sdk/issues/1210)) ([1f0f7af](https://github.com/context-dot-dev/context-python-sdk/commit/1f0f7afb3432ed629ec4fb64c7714a9cf0784b81))
* **scrape:** add json output format to POST /web/scrape ([#1213](https://github.com/context-dot-dev/context-python-sdk/issues/1213)) ([cdb570f](https://github.com/context-dot-dev/context-python-sdk/commit/cdb570faa1acd4e80216850255f65e176e040fc6))
* **scrape:** add product extraction format to POST /web/scrape ([#1212](https://github.com/context-dot-dev/context-python-sdk/issues/1212)) ([73f3596](https://github.com/context-dot-dev/context-python-sdk/commit/73f35966bab66b88a604dffa3e0cb4d587d547f2))
* **scrape:** add unified scrape API ([#1182](https://github.com/context-dot-dev/context-python-sdk/issues/1182)) ([cfec05f](https://github.com/context-dot-dev/context-python-sdk/commit/cfec05fc01888c6e48529baf01993c2a5dc664ec))
* **scrape:** align timeout options and public SDK methods ([#1207](https://github.com/context-dot-dev/context-python-sdk/issues/1207)) ([d95d38f](https://github.com/context-dot-dev/context-python-sdk/commit/d95d38fb37bbadfd414437c9b89415ea428bc229))
* **scrape:** support country for image scraping ([#1172](https://github.com/context-dot-dev/context-python-sdk/issues/1172)) ([542c639](https://github.com/context-dot-dev/context-python-sdk/commit/542c639df7fb516215c476429ddc9d2017cbcf57))
* **scrape:** support custom screenshot headers ([#1169](https://github.com/context-dot-dev/context-python-sdk/issues/1169)) ([f8b192d](https://github.com/context-dot-dev/context-python-sdk/commit/f8b192d6c2683af20b300a804bcb1f91e166914f))
* **scrape:** support waitForMs for byte downloads ([#1170](https://github.com/context-dot-dev/context-python-sdk/issues/1170)) ([65fa0fe](https://github.com/context-dot-dev/context-python-sdk/commit/65fa0fe649a7cb28a0609643ac386e7b201b8d0f))
* **sitemap:** add subdomain discovery ([ba3478c](https://github.com/context-dot-dev/context-python-sdk/commit/ba3478c05c7517aa5b02f8d381082f86944bfa1d))
* **stlc:** configurable CI runner and private-production-repo support in workflow templates ([b66fcc2](https://github.com/context-dot-dev/context-python-sdk/commit/b66fcc27146584210b8e6d500c7ce11db83cccce))
* support setting headers via env ([90d2e4e](https://github.com/context-dot-dev/context-python-sdk/commit/90d2e4e449b1af9541881775c771969d37f3a6f1))
* **web:** add raw bytes scraping endpoint ([#1081](https://github.com/context-dot-dev/context-python-sdk/issues/1081)) ([7b4539c](https://github.com/context-dot-dev/context-python-sdk/commit/7b4539c1e311224a1d6bd05e2c2f23dc17993373))
* **web:** add URL-based scrape screenshot endpoint ([#1150](https://github.com/context-dot-dev/context-python-sdk/issues/1150)) ([25975e2](https://github.com/context-dot-dev/context-python-sdk/commit/25975e2d0b490c3ca94b957448826897458881a3))
* **webhooks:** add configurable retries and manual replay ([3b219e5](https://github.com/context-dot-dev/context-python-sdk/commit/3b219e5a7891d94c9d7006392acc182ced1cea6e))
* **webhooks:** simplify delivery APIs ([8b485b3](https://github.com/context-dot-dev/context-python-sdk/commit/8b485b3197cb114b0c4c7f49294f48d5630927d6))


### Bug Fixes

* **api:** guarantee search descriptions and align response types ([#1089](https://github.com/context-dot-dev/context-python-sdk/issues/1089)) ([9926fba](https://github.com/context-dot-dev/context-python-sdk/commit/9926fba2f00f919068138382d655b8d201e25a68))
* **api:** honour maxAgeMs=0 on brand retrieve, styleguide and fonts endpoints ([#998](https://github.com/context-dot-dev/context-python-sdk/issues/998)) ([85ac787](https://github.com/context-dot-dev/context-python-sdk/commit/85ac787bd7381d39c0aafa6a4c58f44699c462b7))
* **api:** lower partial scrape timeout minimum to five seconds ([#1118](https://github.com/context-dot-dev/context-python-sdk/issues/1118)) ([c8c4975](https://github.com/context-dot-dev/context-python-sdk/commit/c8c49750ea15c1941149fbc401a432aa3fd5084b))
* **api:** reject timeoutMS too short for waitForMs ([ca4de4e](https://github.com/context-dot-dev/context-python-sdk/commit/ca4de4e6bc4808ec37615156bfa9d1389505d137))
* **client:** add missing f-string prefix in file type error message ([3159495](https://github.com/context-dot-dev/context-python-sdk/commit/3159495092a7800a01fe13b441ffab57618f81ea))
* **client:** preserve hardcoded query params when merging with user params ([57c6a22](https://github.com/context-dot-dev/context-python-sdk/commit/57c6a2294b05ae0fe0840261d07f89b61dcac0a3))
* **deps:** bump minimum typing-extensions version ([4695dbc](https://github.com/context-dot-dev/context-python-sdk/commit/4695dbc34b87e85188379626840776680c6bb9b6))
* ensure file data are only sent as 1 parameter ([7c314a2](https://github.com/context-dot-dev/context-python-sdk/commit/7c314a29f73103eb592686df101c86c6cfd26b3f))
* **internal:** resolve build failures ([e373980](https://github.com/context-dot-dev/context-python-sdk/commit/e373980c1d881969d2dc37bd2d069fd9c128595e))
* **pydantic:** do not pass `by_alias` unless set ([b1723b9](https://github.com/context-dot-dev/context-python-sdk/commit/b1723b9dcac429353c6d02808e6d795e5ed5caa3))
* sanitize endpoint path params ([8ccc27d](https://github.com/context-dot-dev/context-python-sdk/commit/8ccc27d64fd1046ba6059c87a931b7b81716a82c))
* **scrape:** reuse legacy caches across all output formats ([#1197](https://github.com/context-dot-dev/context-python-sdk/issues/1197)) ([71ad00b](https://github.com/context-dot-dev/context-python-sdk/commit/71ad00b0376aa20db8c2ecc6d42379bbeff396a1))
* use correct field name format for multipart file arrays ([95fd70e](https://github.com/context-dot-dev/context-python-sdk/commit/95fd70ecf76c50261f4224b688584ae7ff8b52af))
* **webhooks:** format Slack webhook notifications ([#1045](https://github.com/context-dot-dev/context-python-sdk/issues/1045)) ([309f8f9](https://github.com/context-dot-dev/context-python-sdk/commit/309f8f91a7689648eb02809516448f795771ef45))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([573a70c](https://github.com/context-dot-dev/context-python-sdk/commit/573a70cee8cb9bed8377f816bfba419ecbe86109))


### Chores

* configure new SDK language ([0277c2c](https://github.com/context-dot-dev/context-python-sdk/commit/0277c2c3a9c03e58f50a2628c133612140dd6f73))
* **internal:** more robust bootstrap script ([c0a50fe](https://github.com/context-dot-dev/context-python-sdk/commit/c0a50fe104044dd08ed93d342f6f8152bfa4c602))
* **internal:** reformat pyproject.toml ([d781abc](https://github.com/context-dot-dev/context-python-sdk/commit/d781abc45cc85a3ecfb98cbeb9ca6d32af32dcdf))
* **internal:** tweak CI branches ([0dbacf7](https://github.com/context-dot-dev/context-python-sdk/commit/0dbacf7d2c95a87668cd1fc052378984ca1a865e))
* release 2.17.0 ([9d4a05f](https://github.com/context-dot-dev/context-python-sdk/commit/9d4a05feabda2c52fa2c3c7701d953692372ade9))
* sync repo ([4003edb](https://github.com/context-dot-dev/context-python-sdk/commit/4003edb15451de5089894ef4477e36b1347569d3))
* update SDK settings ([5cb4d7b](https://github.com/context-dot-dev/context-python-sdk/commit/5cb4d7b1710af51afa2285bae4dc24dd3b0ac4b7))
* update SDK settings ([604b2b5](https://github.com/context-dot-dev/context-python-sdk/commit/604b2b5ef62858f4e58fd161df617c2f04a3a316))
* update SDK settings ([d0ad046](https://github.com/context-dot-dev/context-python-sdk/commit/d0ad0460e53493b09f8f5126e26f9118989ca2bb))
* update SDK settings ([0c90793](https://github.com/context-dot-dev/context-python-sdk/commit/0c90793462f3394063c47abf0bfb3b2bed60b685))
* update SDK settings ([154e20a](https://github.com/context-dot-dev/context-python-sdk/commit/154e20a04eed818849ddcada3f11d97b918abf46))
* update SDK settings ([212e987](https://github.com/context-dot-dev/context-python-sdk/commit/212e987d1d5d6dbbf0bc5f5a1a6eab6a69e67775))

## [2.19.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.18.0...v2.19.0) (2026-09-22)


### Features

* **billing:** charge for 404s and skip fraud accounting ([#1152](https://github.com/context-dot-dev/context-python-sdk/issues/1152)) ([fc642b8](https://github.com/context-dot-dev/context-python-sdk/commit/fc642b80cb4254d33cec07df305a262b1f8dbe00))
* **scrape:** add cache age support to byte downloads ([#1171](https://github.com/context-dot-dev/context-python-sdk/issues/1171)) ([542c639](https://github.com/context-dot-dev/context-python-sdk/commit/542c639df7fb516215c476429ddc9d2017cbcf57))
* **scrape:** add unified scrape API ([#1182](https://github.com/context-dot-dev/context-python-sdk/issues/1182)) ([cfec05f](https://github.com/context-dot-dev/context-python-sdk/commit/cfec05fc01888c6e48529baf01993c2a5dc664ec))
* **scrape:** align timeout options and public SDK methods ([#1207](https://github.com/context-dot-dev/context-python-sdk/issues/1207)) ([d95d38f](https://github.com/context-dot-dev/context-python-sdk/commit/d95d38fb37bbadfd414437c9b89415ea428bc229))
* **scrape:** support country for image scraping ([#1172](https://github.com/context-dot-dev/context-python-sdk/issues/1172)) ([542c639](https://github.com/context-dot-dev/context-python-sdk/commit/542c639df7fb516215c476429ddc9d2017cbcf57))
* **scrape:** support custom screenshot headers ([#1169](https://github.com/context-dot-dev/context-python-sdk/issues/1169)) ([f8b192d](https://github.com/context-dot-dev/context-python-sdk/commit/f8b192d6c2683af20b300a804bcb1f91e166914f))
* **scrape:** support waitForMs for byte downloads ([#1170](https://github.com/context-dot-dev/context-python-sdk/issues/1170)) ([65fa0fe](https://github.com/context-dot-dev/context-python-sdk/commit/65fa0fe649a7cb28a0609643ac386e7b201b8d0f))


### Bug Fixes

* **scrape:** reuse legacy caches across all output formats ([#1197](https://github.com/context-dot-dev/context-python-sdk/issues/1197)) ([71ad00b](https://github.com/context-dot-dev/context-python-sdk/commit/71ad00b0376aa20db8c2ecc6d42379bbeff396a1))

## [2.18.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.17.0...v2.18.0) (2026-09-18)


### Features

* **api:** enable ZDR on remaining AI endpoints via OpenAI ([#1099](https://github.com/context-dot-dev/context-python-sdk/issues/1099)) ([0dcc693](https://github.com/context-dot-dev/context-python-sdk/commit/0dcc6937508fc0307c41e7d4b0b088d9adb96feb))
* **products:** extract ProductGroup variants with images ([#1124](https://github.com/context-dot-dev/context-python-sdk/issues/1124)) ([2fdcf25](https://github.com/context-dot-dev/context-python-sdk/commit/2fdcf259a99b97d1f4a64c19f20594fa23324208))
* **scrape:** add CSS extraction rules to HTML scraping ([#1146](https://github.com/context-dot-dev/context-python-sdk/issues/1146)) ([53fa41c](https://github.com/context-dot-dev/context-python-sdk/commit/53fa41c8209fba265ed7fdc292ce6dabdd72c3e1))
* **web:** add URL-based scrape screenshot endpoint ([#1150](https://github.com/context-dot-dev/context-python-sdk/issues/1150)) ([25975e2](https://github.com/context-dot-dev/context-python-sdk/commit/25975e2d0b490c3ca94b957448826897458881a3))


### Bug Fixes

* **api:** lower partial scrape timeout minimum to five seconds ([#1118](https://github.com/context-dot-dev/context-python-sdk/issues/1118)) ([c8c4975](https://github.com/context-dot-dev/context-python-sdk/commit/c8c49750ea15c1941149fbc401a432aa3fd5084b))

## [2.17.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.16.0...v2.17.0) (2026-09-15)


### Features

* **answers:** add live web research with fast and ultra modes ([#954](https://github.com/context-dot-dev/context-python-sdk/issues/954)) ([653bc8c](https://github.com/context-dot-dev/context-python-sdk/commit/653bc8c3f9dd7a2fd67845d156aeacf1f631eba3))
* **api-keys:** enforce scoped API key permissions ([#1038](https://github.com/context-dot-dev/context-python-sdk/issues/1038)) ([f883f60](https://github.com/context-dot-dev/context-python-sdk/commit/f883f60c1b2a315c7d1a2907334b794db5d09c91))
* **api:** unify timeout configuration and return partial results ([#1030](https://github.com/context-dot-dev/context-python-sdk/issues/1030)) ([3677eab](https://github.com/context-dot-dev/context-python-sdk/commit/3677eab5d7a1b56f54b41435d8d9a6db8617439f))
* **monitors:** add page selector filters ([#1037](https://github.com/context-dot-dev/context-python-sdk/issues/1037)) ([b48d886](https://github.com/context-dot-dev/context-python-sdk/commit/b48d88645c1539cbbe76684497f8cbd175af2fb6))
* **web:** add raw bytes scraping endpoint ([#1081](https://github.com/context-dot-dev/context-python-sdk/issues/1081)) ([7b4539c](https://github.com/context-dot-dev/context-python-sdk/commit/7b4539c1e311224a1d6bd05e2c2f23dc17993373))


### Bug Fixes

* **api:** guarantee search descriptions and align response types ([#1089](https://github.com/context-dot-dev/context-python-sdk/issues/1089)) ([9926fba](https://github.com/context-dot-dev/context-python-sdk/commit/9926fba2f00f919068138382d655b8d201e25a68))
* **api:** honour maxAgeMs=0 on brand retrieve, styleguide and fonts endpoints ([#998](https://github.com/context-dot-dev/context-python-sdk/issues/998)) ([85ac787](https://github.com/context-dot-dev/context-python-sdk/commit/85ac787bd7381d39c0aafa6a4c58f44699c462b7))
* **webhooks:** format Slack webhook notifications ([#1045](https://github.com/context-dot-dev/context-python-sdk/issues/1045)) ([309f8f9](https://github.com/context-dot-dev/context-python-sdk/commit/309f8f91a7689648eb02809516448f795771ef45))

## [2.16.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.15.0...v2.16.0) (2026-09-11)


### Features

* **api:** return request_id on every response ([6904a7c](https://github.com/context-dot-dev/context-python-sdk/commit/6904a7ca6d23a4602fa42135476515d094a2f382))
* **logs:** expose request log endpoints in SDKs ([#1025](https://github.com/context-dot-dev/context-python-sdk/issues/1025)) ([74461ed](https://github.com/context-dot-dev/context-python-sdk/commit/74461ed4655656dd1e869c3bc958aa6c93ffd50e))


### Bug Fixes

* **api:** reject timeoutMS too short for waitForMs ([ca4de4e](https://github.com/context-dot-dev/context-python-sdk/commit/ca4de4e6bc4808ec37615156bfa9d1389505d137))

## [2.15.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.14.0...v2.15.0) (2026-09-08)


### Features

* **webhooks:** add configurable retries and manual replay ([3b219e5](https://github.com/context-dot-dev/context-python-sdk/commit/3b219e5a7891d94c9d7006392acc182ced1cea6e))
* **webhooks:** simplify delivery APIs ([8b485b3](https://github.com/context-dot-dev/context-python-sdk/commit/8b485b3197cb114b0c4c7f49294f48d5630927d6))

## [2.14.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.13.0...v2.14.0) (2026-09-03)


### Features

* **sitemap:** add subdomain discovery ([ba3478c](https://github.com/context-dot-dev/context-python-sdk/commit/ba3478c05c7517aa5b02f8d381082f86944bfa1d))

## [2.13.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.12.0...v2.13.0) (2026-08-27)


### Features

* initial stlc build ([bab3e14](https://github.com/context-dot-dev/context-python-sdk/commit/bab3e142cf69a78b51578fe10c82921259210b99))

## 2.12.0 (2026-08-23)

Full Changelog: [v2.11.0...v2.12.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.11.0...v2.12.0)

### Features

* **api:** api update ([3c5c2c3](https://github.com/context-dot-dev/context-python-sdk/commit/3c5c2c39164d0be19c17949180c73937140687ea))
* **api:** api update ([3a29950](https://github.com/context-dot-dev/context-python-sdk/commit/3a29950c03cfa9deab35b08061f295d5a2b2c092))
* **api:** api update ([0a68836](https://github.com/context-dot-dev/context-python-sdk/commit/0a68836a31d685598a8f491f723970f8ea4e71f8))
* **api:** api update ([288c743](https://github.com/context-dot-dev/context-python-sdk/commit/288c7436453a199728d8b9407c0a51e83e0c0718))

## 2.11.0 (2026-08-18)

Full Changelog: [v2.10.0...v2.11.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.10.0...v2.11.0)

### Features

* **api:** api update ([2bdb356](https://github.com/context-dot-dev/context-python-sdk/commit/2bdb356049b2611469b28d34c9ddcc990a629525))
* **api:** api update ([2ac4e0c](https://github.com/context-dot-dev/context-python-sdk/commit/2ac4e0c1b06711b284477705f83d20e0c1dd83f5))
* **api:** api update ([68cb98c](https://github.com/context-dot-dev/context-python-sdk/commit/68cb98ca3b510157f56d34ed0cf598d7cae3b988))

## 2.10.0 (2026-08-17)

Full Changelog: [v2.9.0...v2.10.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.9.0...v2.10.0)

### Features

* **api:** api update ([253db7d](https://github.com/context-dot-dev/context-python-sdk/commit/253db7d8a9129f323b2a56b82bd5e780bcd8bf86))
* **api:** api update ([740b2d4](https://github.com/context-dot-dev/context-python-sdk/commit/740b2d42d9e897eefd273779ab2a62c285c3b84f))
* **api:** api update ([07e8016](https://github.com/context-dot-dev/context-python-sdk/commit/07e80168ee24305f42bfac338ee85d676e9601d7))
* **api:** api update ([499fb3f](https://github.com/context-dot-dev/context-python-sdk/commit/499fb3fdef35838f9c631560b2bc073b73f3a04a))
* **api:** api update ([853f56b](https://github.com/context-dot-dev/context-python-sdk/commit/853f56b503807b1bb41f4ca26800b56fc41e395c))
* **api:** manual updates ([4f84467](https://github.com/context-dot-dev/context-python-sdk/commit/4f84467a599b7c80702e95b027e87584ba6d07a7))

## 2.9.0 (2026-08-07)

Full Changelog: [v2.8.0...v2.9.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.8.0...v2.9.0)

### Features

* **api:** api update ([b2b2312](https://github.com/context-dot-dev/context-python-sdk/commit/b2b2312efd4957bb5323718bcdc2cc1bb709e667))
* **api:** api update ([040f31d](https://github.com/context-dot-dev/context-python-sdk/commit/040f31d9ff3c297156b913be31d77a39046ccd5b))
* **api:** api update ([cbf9c43](https://github.com/context-dot-dev/context-python-sdk/commit/cbf9c43bd14c3eb845ff45bf4e6e0e7c18fae5aa))
* **api:** api update ([06c5d6c](https://github.com/context-dot-dev/context-python-sdk/commit/06c5d6cb6e41c9557eac78249da5460f999e12c6))
* **api:** api update ([3935a16](https://github.com/context-dot-dev/context-python-sdk/commit/3935a1695972bbe75c7035ec89efd2877be71f90))
* **api:** api update ([6f0f3fb](https://github.com/context-dot-dev/context-python-sdk/commit/6f0f3fbc0966c2b69a4fa594204d6cb8b115ec60))
* **api:** api update ([d9a026d](https://github.com/context-dot-dev/context-python-sdk/commit/d9a026d6526e93e54ec2fcddc7ee7988748370c8))
* **api:** manual updates ([a62c8a4](https://github.com/context-dot-dev/context-python-sdk/commit/a62c8a49822503dbc13baa8258476b732c2b4e43))

## 2.8.0 (2026-08-05)

Full Changelog: [v2.7.0...v2.8.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.7.0...v2.8.0)

### Features

* **api:** manual updates ([d26f4e8](https://github.com/context-dot-dev/context-python-sdk/commit/d26f4e842387b630ba30fcb291bbcdbad610d28c))

## 2.7.0 (2026-08-01)

Full Changelog: [v2.6.0...v2.7.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.6.0...v2.7.0)

### Features

* **api:** api update ([da261be](https://github.com/context-dot-dev/context-python-sdk/commit/da261be4676883e2a8e85ca0b4b7be887a24e85b))
* **api:** api update ([3688eab](https://github.com/context-dot-dev/context-python-sdk/commit/3688eab17dcc2546c3e9c7249d15be912354012c))
* **api:** api update ([63b8964](https://github.com/context-dot-dev/context-python-sdk/commit/63b89645bfe4a82faeee952478ff7fe8f33e1c59))

## 2.6.0 (2026-07-31)

Full Changelog: [v2.5.0...v2.6.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.5.0...v2.6.0)

### Features

* **api:** api update ([6d99f45](https://github.com/context-dot-dev/context-python-sdk/commit/6d99f453a62eb95134599a6e1d9c648788dfe3b7))
* **api:** api update ([ff409ed](https://github.com/context-dot-dev/context-python-sdk/commit/ff409edadd0a514fa22948f8abd741b9676ca1b6))
* **api:** api update ([925ed2c](https://github.com/context-dot-dev/context-python-sdk/commit/925ed2c6ec48e165f9807101bbbfdbda9c668709))
* **api:** api update ([3f3a903](https://github.com/context-dot-dev/context-python-sdk/commit/3f3a90368fe919e2d727f484db792ca2d631f3bf))
* **api:** api update ([226b29c](https://github.com/context-dot-dev/context-python-sdk/commit/226b29c8e73b0c785ad9c2692225cfac44365395))
* **api:** manual updates ([f32255d](https://github.com/context-dot-dev/context-python-sdk/commit/f32255d61d0e43804dacbfc7b578bd909899db61))

## 2.5.0 (2026-07-22)

Full Changelog: [v2.4.0...v2.5.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.4.0...v2.5.0)

### Features

* **api:** api update ([bbcd1c1](https://github.com/context-dot-dev/context-python-sdk/commit/bbcd1c1d42b9a2080dff7ff42ce7028339d94c25))
* **api:** api update ([4432665](https://github.com/context-dot-dev/context-python-sdk/commit/443266595a9dec4e7ccc081ea1d4967985cb7d67))
* **api:** api update ([94fa1f1](https://github.com/context-dot-dev/context-python-sdk/commit/94fa1f1ee791691e9e65e4d437dd7ce5f619087a))
* **api:** api update ([4ae29fb](https://github.com/context-dot-dev/context-python-sdk/commit/4ae29fb780a4c6d971e2f77d9e7572ba12ccc8a5))
* **api:** api update ([08d9b02](https://github.com/context-dot-dev/context-python-sdk/commit/08d9b029637ba08b636b653659427c9f21f9f9ce))
* **api:** api update ([8592c63](https://github.com/context-dot-dev/context-python-sdk/commit/8592c635674b01bcefbc5563bc53b98e90859b0c))
* **api:** api update ([7d2dfb5](https://github.com/context-dot-dev/context-python-sdk/commit/7d2dfb58157434152a853aebcd4f1289c2e30bd6))
* **api:** manual updates ([e75ea61](https://github.com/context-dot-dev/context-python-sdk/commit/e75ea615fc7e9dba2d84ebc9bd4e4f8c19f98512))
* **stlc:** configurable CI runner and private-production-repo support in workflow templates ([b66fcc2](https://github.com/context-dot-dev/context-python-sdk/commit/b66fcc27146584210b8e6d500c7ce11db83cccce))


### Bug Fixes

* **internal:** resolve build failures ([e373980](https://github.com/context-dot-dev/context-python-sdk/commit/e373980c1d881969d2dc37bd2d069fd9c128595e))

## 2.4.0 (2026-07-12)

Full Changelog: [v2.3.0...v2.4.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.3.0...v2.4.0)

### Features

* **api:** api update ([1aa99f7](https://github.com/context-dot-dev/context-python-sdk/commit/1aa99f71f83593bb9822fd5aa8d84f80f932971f))

## 2.3.0 (2026-07-12)

Full Changelog: [v2.2.0...v2.3.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.2.0...v2.3.0)

### Features

* **api:** api update ([dac3f38](https://github.com/context-dot-dev/context-python-sdk/commit/dac3f38751139f40031ab70750a7831cbb9f42be))
* **api:** api update ([921eaa8](https://github.com/context-dot-dev/context-python-sdk/commit/921eaa8d1682df7ba9d70855fcb700b336465c7c))
* **api:** api update ([3e75380](https://github.com/context-dot-dev/context-python-sdk/commit/3e753806bd5077a81f62d797021c15067a0daffe))
* **api:** api update ([3b9e64f](https://github.com/context-dot-dev/context-python-sdk/commit/3b9e64f5dddd1992ea79f0dc88da7f3131f7e43d))
* **api:** api update ([9f486e7](https://github.com/context-dot-dev/context-python-sdk/commit/9f486e7d1067b55375977f6fc1f2520093eeb4d6))
* **api:** api update ([94c1bb6](https://github.com/context-dot-dev/context-python-sdk/commit/94c1bb60cde333694a5f62b2526603b79d8fd62a))
* **api:** manual updates ([538a766](https://github.com/context-dot-dev/context-python-sdk/commit/538a76606adf7e885ad2f953ea62ae2ac8b9e29a))

## 2.2.0 (2026-07-10)

Full Changelog: [v2.1.0...v2.2.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.1.0...v2.2.0)

### Features

* **api:** api update ([d0f20d7](https://github.com/context-dot-dev/context-python-sdk/commit/d0f20d706a262ca3b5fbd904c4d2816e589d7532))
* **api:** api update ([4fb738f](https://github.com/context-dot-dev/context-python-sdk/commit/4fb738fd4527cdeef0448c4d79d31ad513e20e50))

## 2.1.0 (2026-07-08)

Full Changelog: [v2.0.0...v2.1.0](https://github.com/context-dot-dev/context-python-sdk/compare/v2.0.0...v2.1.0)

### Features

* **api:** api update ([a72ac3e](https://github.com/context-dot-dev/context-python-sdk/commit/a72ac3e859ada135b723a985fd9e79696a5389de))
* **api:** api update ([b34463f](https://github.com/context-dot-dev/context-python-sdk/commit/b34463f5a6d2d48511bb83b07517843643eb6994))
* **api:** api update ([964c4b0](https://github.com/context-dot-dev/context-python-sdk/commit/964c4b09c0b9a2fc91e970e2a9c3e89c26f135c6))
* **api:** api update ([fa060eb](https://github.com/context-dot-dev/context-python-sdk/commit/fa060eb4af5f793ea68661e8e8ec759e77cf4729))

## 2.0.0 (2026-07-06)

Full Changelog: [v1.3.0...v2.0.0](https://github.com/context-dot-dev/context-python-sdk/compare/v1.3.0...v2.0.0)

### Features

* **api:** api update ([f63569e](https://github.com/context-dot-dev/context-python-sdk/commit/f63569e84571a403cd05fbff990ea991b83e0821))
* **api:** api update ([79826c4](https://github.com/context-dot-dev/context-python-sdk/commit/79826c4324757cb3f32a4a0392d94d7093d39562))
* **api:** api update ([4bbf3b1](https://github.com/context-dot-dev/context-python-sdk/commit/4bbf3b1ad847353571b27118e0875bb2ff96c0c7))
* **api:** api update ([41ee2e8](https://github.com/context-dot-dev/context-python-sdk/commit/41ee2e823e3a91c608861da5fe46b263518c223e))
* **api:** api update ([000bd7c](https://github.com/context-dot-dev/context-python-sdk/commit/000bd7c50e673065f0023267aea7457f3bb1f6d9))
* **api:** api update ([a2650d4](https://github.com/context-dot-dev/context-python-sdk/commit/a2650d40a7422733a94b1f2e7e558144230189a0))
* **api:** api update ([c15ed56](https://github.com/context-dot-dev/context-python-sdk/commit/c15ed56b283f8fe464891afda1566b74b120e2d5))
* **api:** api update ([fd00858](https://github.com/context-dot-dev/context-python-sdk/commit/fd00858ed8bc9806aebdb5f5c352d119ab2466d1))
* **api:** api update ([789eb86](https://github.com/context-dot-dev/context-python-sdk/commit/789eb8671cd52aba441a03c0139f6993455b5f4d))
* **api:** manual updates ([4aa172e](https://github.com/context-dot-dev/context-python-sdk/commit/4aa172e6efe35e35b050168b4f4ab3102651a935))
* **api:** manual updates ([63d9bdf](https://github.com/context-dot-dev/context-python-sdk/commit/63d9bdfc771270ccecff225a339af6ec51dfc1f7))
* **api:** manual updates ([f80c306](https://github.com/context-dot-dev/context-python-sdk/commit/f80c3061d969b6650d9f5a2f9df5ca8f371e14d7))

## 1.3.0 (2026-06-27)

Full Changelog: [v1.2.0...v1.3.0](https://github.com/context-dot-dev/context-python-sdk/compare/v1.2.0...v1.3.0)

### Features

* **api:** api update ([33f8f8a](https://github.com/context-dot-dev/context-python-sdk/commit/33f8f8a08a90748790a99c3cc7ce7a573af9575f))
* **api:** api update ([de020ba](https://github.com/context-dot-dev/context-python-sdk/commit/de020ba84656fed630deec2bf184ce4ca532f7b0))
* **api:** api update ([e9fb3b8](https://github.com/context-dot-dev/context-python-sdk/commit/e9fb3b8875c03ee4d0e259a7a26bde6592693f55))
* **api:** api update ([5e04d2a](https://github.com/context-dot-dev/context-python-sdk/commit/5e04d2ae7fdc512f33b30a572cdf6ff9e559b17e))

## 1.2.0 (2026-06-25)

Full Changelog: [v1.1.0...v1.2.0](https://github.com/context-dot-dev/context-python-sdk/compare/v1.1.0...v1.2.0)

### Features

* **api:** api update ([5c97d99](https://github.com/context-dot-dev/context-python-sdk/commit/5c97d9910c3ea61b4440d3d3dde189b62f4de2b6))

## 1.1.0 (2026-06-21)

Full Changelog: [v1.0.0...v1.1.0](https://github.com/context-dot-dev/context-python-sdk/compare/v1.0.0...v1.1.0)

### Features

* **api:** api update ([619b078](https://github.com/context-dot-dev/context-python-sdk/commit/619b0786fee0438ec5f866dd4ec192265fe48a66))

## 1.0.0 (2026-06-18)

Full Changelog: [v0.35.0...v1.0.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.35.0...v1.0.0)

### Features

* **api:** api update ([fc0ae29](https://github.com/context-dot-dev/context-python-sdk/commit/fc0ae29ae44c8a3cac7a9ac7294ff818634a442c))

## 0.35.0 (2026-06-11)

Full Changelog: [v0.34.0...v0.35.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.34.0...v0.35.0)

### Features

* **api:** api update ([6721d0b](https://github.com/context-dot-dev/context-python-sdk/commit/6721d0bb8b04b536a28ebc5dfbda87358ccb2f2b))
* **api:** api update ([713964b](https://github.com/context-dot-dev/context-python-sdk/commit/713964bbe1868905959b6758a3da528ded51316e))

## 0.34.0 (2026-06-08)

Full Changelog: [v0.33.0...v0.34.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.33.0...v0.34.0)

### Features

* **api:** api update ([69e2b8a](https://github.com/context-dot-dev/context-python-sdk/commit/69e2b8a0afc595b9da680a1c76f2b0dc581f709d))

## 0.33.0 (2026-06-08)

Full Changelog: [v0.32.0...v0.33.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.32.0...v0.33.0)

### Features

* **api:** api update ([06f5e93](https://github.com/context-dot-dev/context-python-sdk/commit/06f5e93deea22c2b395703e10ecca554e086c7c2))

## 0.32.0 (2026-06-07)

Full Changelog: [v0.31.0...v0.32.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.31.0...v0.32.0)

### Features

* **api:** api update ([7ef921a](https://github.com/context-dot-dev/context-python-sdk/commit/7ef921a84ef020f5c31458d3975be33e5befd065))

## 0.31.0 (2026-06-07)

Full Changelog: [v0.30.0...v0.31.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.30.0...v0.31.0)

### Features

* **api:** api update ([dc7ab0d](https://github.com/context-dot-dev/context-python-sdk/commit/dc7ab0d30bd79c5f24b502a1d22e5b8602cbfd50))

## 0.30.0 (2026-06-06)

Full Changelog: [v0.29.0...v0.30.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.29.0...v0.30.0)

### Features

* **api:** api update ([2b2246d](https://github.com/context-dot-dev/context-python-sdk/commit/2b2246dfde12d977b938a90f4938014ef2695eb8))

## 0.29.0 (2026-06-01)

Full Changelog: [v0.28.0...v0.29.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.28.0...v0.29.0)

### Features

* **api:** manual updates ([9aecc62](https://github.com/context-dot-dev/context-python-sdk/commit/9aecc620c9ab42cb2453afb104022486dab7339f))

## 0.28.0 (2026-06-01)

Full Changelog: [v0.27.0...v0.28.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.27.0...v0.28.0)

### Features

* **api:** api update ([cd90e97](https://github.com/context-dot-dev/context-python-sdk/commit/cd90e97f36bc6adcf790522df90edb2640f3f510))
* **api:** api update ([edeabb0](https://github.com/context-dot-dev/context-python-sdk/commit/edeabb036e0a5f8730fd0175fcd2fd42d4156b05))
* **api:** api update ([5b94819](https://github.com/context-dot-dev/context-python-sdk/commit/5b9481966d0e279462f6cdea930cd738871239ee))

## 0.27.0 (2026-05-31)

Full Changelog: [v0.26.0...v0.27.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.26.0...v0.27.0)

### Features

* **api:** manual updates ([1ebc67e](https://github.com/context-dot-dev/context-python-sdk/commit/1ebc67ec3c939ad1becf27cf48780454ef60d583))

## 0.26.0 (2026-05-30)

Full Changelog: [v0.25.0...v0.26.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.25.0...v0.26.0)

### Features

* **api:** api update ([cd6cf45](https://github.com/context-dot-dev/context-python-sdk/commit/cd6cf45c0dbc402fa7c4d5b8625ec16b5ad35390))

## 0.25.0 (2026-05-19)

Full Changelog: [v0.24.0...v0.25.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.24.0...v0.25.0)

### Features

* **api:** api update ([9ce9d85](https://github.com/context-dot-dev/context-python-sdk/commit/9ce9d85f8e031578b3d15f8c951c0276e610bac5))

## 0.24.0 (2026-05-16)

Full Changelog: [v0.23.0...v0.24.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.23.0...v0.24.0)

### Features

* **api:** api update ([cc8337c](https://github.com/context-dot-dev/context-python-sdk/commit/cc8337ce84b6aaace1afb8eceef0cf944b10fd6f))

## 0.23.0 (2026-05-16)

Full Changelog: [v0.22.1...v0.23.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.22.1...v0.23.0)

### Features

* **api:** manual updates ([bce4c91](https://github.com/context-dot-dev/context-python-sdk/commit/bce4c91688d28054c361ee403be2333229a33f41))

## 0.22.1 (2026-05-13)

Full Changelog: [v0.22.0...v0.22.1](https://github.com/context-dot-dev/context-python-sdk/compare/v0.22.0...v0.22.1)

## 0.22.0 (2026-05-12)

Full Changelog: [v0.21.0...v0.22.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.21.0...v0.22.0)

### Features

* **api:** manual updates ([b79c985](https://github.com/context-dot-dev/context-python-sdk/commit/b79c9856d25222663dcb28637b048dc6ea092c76))
* **internal/types:** support eagerly validating pydantic iterators ([6386dc9](https://github.com/context-dot-dev/context-python-sdk/commit/6386dc9f7931b592a5c9aa2874debae51a8f7276))

## 0.21.0 (2026-05-11)

Full Changelog: [v0.20.0...v0.21.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.20.0...v0.21.0)

### Features

* **api:** api update ([3758473](https://github.com/context-dot-dev/context-python-sdk/commit/3758473b755cd5624e8cdcdc63e30075f3b3860c))
* **api:** api update ([d41b2b0](https://github.com/context-dot-dev/context-python-sdk/commit/d41b2b0e278d2c2b6a0d04e4890c2b5f0f518560))

## 0.20.0 (2026-05-10)

Full Changelog: [v0.19.0...v0.20.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.19.0...v0.20.0)

### Features

* **api:** api update ([23cc0fb](https://github.com/context-dot-dev/context-python-sdk/commit/23cc0fbc81f823fb5da255c58b2f493fbcd0be68))
* **api:** api update ([e3419e4](https://github.com/context-dot-dev/context-python-sdk/commit/e3419e41b590900a86e7b69309e32b716a61c558))
* **api:** manual updates ([93da641](https://github.com/context-dot-dev/context-python-sdk/commit/93da64127f9de0af6154364d5a99b8a2b43534f8))


### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([3159495](https://github.com/context-dot-dev/context-python-sdk/commit/3159495092a7800a01fe13b441ffab57618f81ea))

## 0.19.0 (2026-05-09)

Full Changelog: [v0.18.0...v0.19.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.18.0...v0.19.0)

### Features

* **api:** api update ([9706153](https://github.com/context-dot-dev/context-python-sdk/commit/97061533bf1bfebbba56574529b4cd2f69863edc))

## 0.18.0 (2026-05-07)

Full Changelog: [v0.17.0...v0.18.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.17.0...v0.18.0)

### Features

* **api:** api update ([3649236](https://github.com/context-dot-dev/context-python-sdk/commit/3649236ff759877e620e926e79e6cf22c9412fec))
* **api:** api update ([0784f70](https://github.com/context-dot-dev/context-python-sdk/commit/0784f706c7fa35b48bff168a66d76f20ad262c9d))

## 0.17.0 (2026-05-06)

Full Changelog: [v0.16.0...v0.17.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.16.0...v0.17.0)

### Features

* **api:** api update ([cd23fbc](https://github.com/context-dot-dev/context-python-sdk/commit/cd23fbc9f0b423246699f3cc78a9ce3b734f1acf))

## 0.16.0 (2026-05-06)

Full Changelog: [v0.15.0...v0.16.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.15.0...v0.16.0)

### Features

* **api:** api update ([aed2184](https://github.com/context-dot-dev/context-python-sdk/commit/aed2184efdd3c73b45e3df6993147b3d92414070))

## 0.15.0 (2026-05-05)

Full Changelog: [v0.14.0...v0.15.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.14.0...v0.15.0)

### Features

* **api:** manual updates ([48fb2f9](https://github.com/context-dot-dev/context-python-sdk/commit/48fb2f9f13444c2a9723b8f6e9d3299970cfe52c))

## 0.14.0 (2026-05-01)

Full Changelog: [v0.13.0...v0.14.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.13.0...v0.14.0)

### Features

* **api:** api update ([4fea286](https://github.com/context-dot-dev/context-python-sdk/commit/4fea2861863c56e66881dbe898f12365c794568c))
* **api:** manual updates ([d23341d](https://github.com/context-dot-dev/context-python-sdk/commit/d23341d351fdd33e0f101f532fc00b7af753c229))


### Chores

* **internal:** reformat pyproject.toml ([d781abc](https://github.com/context-dot-dev/context-python-sdk/commit/d781abc45cc85a3ecfb98cbeb9ca6d32af32dcdf))

## 0.13.0 (2026-04-30)

Full Changelog: [v0.12.0...v0.13.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.12.0...v0.13.0)

### Features

* **api:** api update ([c24a182](https://github.com/context-dot-dev/context-python-sdk/commit/c24a18236e7f9a4c9d84d6ead4ec0fecbdcf77fc))
* **api:** api update ([c9c388e](https://github.com/context-dot-dev/context-python-sdk/commit/c9c388ecb41827df93f98ac8aa3c8f5ce754a13e))
* support setting headers via env ([90d2e4e](https://github.com/context-dot-dev/context-python-sdk/commit/90d2e4e449b1af9541881775c771969d37f3a6f1))


### Bug Fixes

* use correct field name format for multipart file arrays ([95fd70e](https://github.com/context-dot-dev/context-python-sdk/commit/95fd70ecf76c50261f4224b688584ae7ff8b52af))

## 0.12.0 (2026-04-25)

Full Changelog: [v0.11.0...v0.12.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.11.0...v0.12.0)

### Features

* **api:** manual updates ([985bdda](https://github.com/context-dot-dev/context-python-sdk/commit/985bdda494fb493203a3b1db746c5c00c63199d1))

## 0.11.0 (2026-04-24)

Full Changelog: [v0.10.0...v0.11.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.10.0...v0.11.0)

### Features

* **api:** api update ([000bcaf](https://github.com/context-dot-dev/context-python-sdk/commit/000bcaf0580c5d38f98e730ddb953e71616dfcdb))
* **api:** api update ([4414309](https://github.com/context-dot-dev/context-python-sdk/commit/44143096ff66ae5496da41914dada2fed689f4db))

## 0.10.0 (2026-04-24)

Full Changelog: [v0.9.0...v0.10.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.9.0...v0.10.0)

### Features

* **api:** api update ([494fae6](https://github.com/context-dot-dev/context-python-sdk/commit/494fae61c5dc13356848f8cd4c8c3f901e84a99c))

## 0.9.0 (2026-04-23)

Full Changelog: [v0.8.0...v0.9.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.8.0...v0.9.0)

### Features

* **api:** api update ([83063fc](https://github.com/context-dot-dev/context-python-sdk/commit/83063fc4358dde5756a27d9a30e4eaf48929ff58))
* **api:** api update ([7ce5f5b](https://github.com/context-dot-dev/context-python-sdk/commit/7ce5f5b35800d3dee0d8505c56a158b457868bdb))
* **api:** api update ([90dcf23](https://github.com/context-dot-dev/context-python-sdk/commit/90dcf237bc7ee1363ad988e68bb62003d1784d5e))


### Chores

* **internal:** more robust bootstrap script ([c0a50fe](https://github.com/context-dot-dev/context-python-sdk/commit/c0a50fe104044dd08ed93d342f6f8152bfa4c602))

## 0.8.0 (2026-04-19)

Full Changelog: [v0.7.0...v0.8.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.7.0...v0.8.0)

### Features

* **api:** api update ([512bf26](https://github.com/context-dot-dev/context-python-sdk/commit/512bf2610e59733e0e950531ca9e6018a5446672))
* **api:** api update ([f98376c](https://github.com/context-dot-dev/context-python-sdk/commit/f98376cf22a331138f716f8abeb4458a8e1e38c2))
* **api:** api update ([9ddc161](https://github.com/context-dot-dev/context-python-sdk/commit/9ddc161215cd12384152295997b95d5ac44bec08))
* **api:** api update ([639075e](https://github.com/context-dot-dev/context-python-sdk/commit/639075e0a0aa6203375592b8b67438ae0719ca26))
* **api:** api update ([707a6c3](https://github.com/context-dot-dev/context-python-sdk/commit/707a6c3e49096e2248ec9e4ae7e683138647c2d6))
* **api:** api update ([bbc2458](https://github.com/context-dot-dev/context-python-sdk/commit/bbc2458c38933208b22e234d6bf1f1ffee7f883e))
* **api:** api update ([241bacf](https://github.com/context-dot-dev/context-python-sdk/commit/241bacf196c1e316aef39429e3919fda1c5a78eb))
* **api:** api update ([648e71b](https://github.com/context-dot-dev/context-python-sdk/commit/648e71bf7afb870dceafe6485bf47932c74ebe1b))
* **api:** api update ([656e585](https://github.com/context-dot-dev/context-python-sdk/commit/656e585bcdf228d8651cdab5ee37f1119a51eafa))
* **api:** api update ([3fc9944](https://github.com/context-dot-dev/context-python-sdk/commit/3fc9944ff014539c18e0216b93c936c1df2b0219))
* **api:** api update ([b9374f5](https://github.com/context-dot-dev/context-python-sdk/commit/b9374f57a2a0ed207c39e80b6fbf710bbe170e11))
* **api:** manual updates ([2af78a4](https://github.com/context-dot-dev/context-python-sdk/commit/2af78a43c1e9b5654668e82c009b679dc3ae8e73))
* **api:** manual updates ([d6acbc6](https://github.com/context-dot-dev/context-python-sdk/commit/d6acbc6552d84e58a6ff7a9e99952a2a7a624647))
* **api:** manual updates ([ec8ff2d](https://github.com/context-dot-dev/context-python-sdk/commit/ec8ff2d2a0d84fcb0c05791fa913441c60ed9c24))


### Bug Fixes

* ensure file data are only sent as 1 parameter ([7c314a2](https://github.com/context-dot-dev/context-python-sdk/commit/7c314a29f73103eb592686df101c86c6cfd26b3f))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([573a70c](https://github.com/context-dot-dev/context-python-sdk/commit/573a70cee8cb9bed8377f816bfba419ecbe86109))

## 0.7.0 (2026-04-09)

Full Changelog: [v0.6.0...v0.7.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.6.0...v0.7.0)

### Features

* **api:** api update ([51e02cd](https://github.com/context-dot-dev/context-python-sdk/commit/51e02cd1487c13ee0cd96a4ab10bb17108bde531))
* **api:** api update ([cb80f56](https://github.com/context-dot-dev/context-python-sdk/commit/cb80f56cf54377fe4a80927eecaf3391e2e51622))
* **api:** api update ([b6df2d5](https://github.com/context-dot-dev/context-python-sdk/commit/b6df2d5e74a018e70fdb3a8dd61fdb388699ef39))


### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([57c6a22](https://github.com/context-dot-dev/context-python-sdk/commit/57c6a2294b05ae0fe0840261d07f89b61dcac0a3))

## 0.6.0 (2026-04-04)

Full Changelog: [v0.5.0...v0.6.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.5.0...v0.6.0)

### Features

* **api:** manual updates ([e40b811](https://github.com/context-dot-dev/context-python-sdk/commit/e40b8117067dece6aaef3ca122b655f1808be1a3))

## 0.5.0 (2026-04-03)

Full Changelog: [v0.4.0...v0.5.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.4.0...v0.5.0)

### Features

* **api:** api update ([e74edce](https://github.com/context-dot-dev/context-python-sdk/commit/e74edce25aa7523b51f814b402e4aac635e91913))

## 0.4.0 (2026-03-28)

Full Changelog: [v0.3.0...v0.4.0](https://github.com/context-dot-dev/context-python-sdk/compare/v0.3.0...v0.4.0)

### Features

* **api:** api update ([f502ad6](https://github.com/context-dot-dev/context-python-sdk/commit/f502ad62ce34a4f0677272bec3260cb09e1c535d))
* **api:** api update ([e04913b](https://github.com/context-dot-dev/context-python-sdk/commit/e04913ba154a94938a61cf8e0e6ea595abdcc9ab))
* **api:** api update ([38a4e7f](https://github.com/context-dot-dev/context-python-sdk/commit/38a4e7f37ec82795600b81181833d1899b8f55d5))
* **api:** api update ([4a10229](https://github.com/context-dot-dev/context-python-sdk/commit/4a102292482af5d8e25c6ccf56bdb18999cdb465))
* **api:** api update ([c4538b4](https://github.com/context-dot-dev/context-python-sdk/commit/c4538b459e6dcee56fb4b2ca85c94db4589d4318))
* **api:** api update ([5cc1e7d](https://github.com/context-dot-dev/context-python-sdk/commit/5cc1e7d56a2bc8210d4b2b06c581459cea572210))
* **api:** manual updates ([8304083](https://github.com/context-dot-dev/context-python-sdk/commit/830408303450a4b85dfd444a2c4790cc8fecf292))
* **api:** manual updates ([3285d21](https://github.com/context-dot-dev/context-python-sdk/commit/3285d21cae790e5529ba6fcd7a79612ffc7e7738))
* **internal:** implement indices array format for query and form serialization ([6f40553](https://github.com/context-dot-dev/context-python-sdk/commit/6f40553d0aebcb2ecdc082481c656a89cb48b330))


### Bug Fixes

* **deps:** bump minimum typing-extensions version ([4695dbc](https://github.com/context-dot-dev/context-python-sdk/commit/4695dbc34b87e85188379626840776680c6bb9b6))
* **pydantic:** do not pass `by_alias` unless set ([b1723b9](https://github.com/context-dot-dev/context-python-sdk/commit/b1723b9dcac429353c6d02808e6d795e5ed5caa3))
* sanitize endpoint path params ([8ccc27d](https://github.com/context-dot-dev/context-python-sdk/commit/8ccc27d64fd1046ba6059c87a931b7b81716a82c))


### Chores

* configure new SDK language ([0277c2c](https://github.com/context-dot-dev/context-python-sdk/commit/0277c2c3a9c03e58f50a2628c133612140dd6f73))
* **internal:** tweak CI branches ([0dbacf7](https://github.com/context-dot-dev/context-python-sdk/commit/0dbacf7d2c95a87668cd1fc052378984ca1a865e))
* sync repo ([4003edb](https://github.com/context-dot-dev/context-python-sdk/commit/4003edb15451de5089894ef4477e36b1347569d3))
* update SDK settings ([5cb4d7b](https://github.com/context-dot-dev/context-python-sdk/commit/5cb4d7b1710af51afa2285bae4dc24dd3b0ac4b7))
* update SDK settings ([604b2b5](https://github.com/context-dot-dev/context-python-sdk/commit/604b2b5ef62858f4e58fd161df617c2f04a3a316))
* update SDK settings ([d0ad046](https://github.com/context-dot-dev/context-python-sdk/commit/d0ad0460e53493b09f8f5126e26f9118989ca2bb))
* update SDK settings ([0c90793](https://github.com/context-dot-dev/context-python-sdk/commit/0c90793462f3394063c47abf0bfb3b2bed60b685))
* update SDK settings ([154e20a](https://github.com/context-dot-dev/context-python-sdk/commit/154e20a04eed818849ddcada3f11d97b918abf46))
* update SDK settings ([212e987](https://github.com/context-dot-dev/context-python-sdk/commit/212e987d1d5d6dbbf0bc5f5a1a6eab6a69e67775))

## 0.3.0 (2026-03-25)

Full Changelog: [v0.2.0...v0.3.0](https://github.com/context-dot-dev/python-sdk/compare/v0.2.0...v0.3.0)

### Features

* **api:** api update ([1c8cf2c](https://github.com/context-dot-dev/python-sdk/commit/1c8cf2cf35082ef29bdb212f65e2b2a6576ee171))
* **api:** api update ([06eeb90](https://github.com/context-dot-dev/python-sdk/commit/06eeb901097ef65fc3bd748262ee0535fedbd41f))
* **api:** api update ([99080ad](https://github.com/context-dot-dev/python-sdk/commit/99080ade4047eba1c61b35aa5244ca139d259b2b))
* **api:** api update ([42f1031](https://github.com/context-dot-dev/python-sdk/commit/42f10313977a9f557c5b067f81f8bbad55fdd76a))
* **api:** api update ([7fa889e](https://github.com/context-dot-dev/python-sdk/commit/7fa889e647b8e5a99b4d224a192cc6337390af7e))
* **api:** api update ([e8992d4](https://github.com/context-dot-dev/python-sdk/commit/e8992d4c206a30ecc97395145d3a1c61b8ef1c7a))
* **api:** api update ([09fa73a](https://github.com/context-dot-dev/python-sdk/commit/09fa73a99432c4a131bba9d924d38f12a9537e51))
* **api:** api update ([c94b956](https://github.com/context-dot-dev/python-sdk/commit/c94b95672e4a684f5375f1b48f351c0839be1fdc))
* **api:** api update ([2131c0e](https://github.com/context-dot-dev/python-sdk/commit/2131c0e5287b5e9abcba8b90c57810f05d479bf9))
* **api:** api update ([5e513f4](https://github.com/context-dot-dev/python-sdk/commit/5e513f457d07e9f0560aa8f50542934d7393c929))
* **api:** api update ([9556441](https://github.com/context-dot-dev/python-sdk/commit/95564414d4f0ec6095e06df2d5e1e8e2b9d2d889))
* **api:** api update ([08ca403](https://github.com/context-dot-dev/python-sdk/commit/08ca403530f9057d25b443c0c8b02fe821fef14f))
* **api:** api update ([3584d59](https://github.com/context-dot-dev/python-sdk/commit/3584d596dd958801f09f6bc8dc8c805ce77e5351))
* **api:** api update ([6d6658c](https://github.com/context-dot-dev/python-sdk/commit/6d6658cd07e8ac63eb3e8dabcdcacb9e9b434eac))
* **api:** api update ([f606974](https://github.com/context-dot-dev/python-sdk/commit/f6069740829283a3ae92129aead5ecf9e7b1e3c6))
* **api:** api update ([66e9f1b](https://github.com/context-dot-dev/python-sdk/commit/66e9f1bff651d0cbb90edfec969b5d8522384d55))
* **api:** api update ([5dcdf4e](https://github.com/context-dot-dev/python-sdk/commit/5dcdf4ebf86287ba4ddeb2f1e7f522975f4201d5))
* **api:** api update ([55d0b8f](https://github.com/context-dot-dev/python-sdk/commit/55d0b8ff29b7264baef44d29c0e787da969fe258))
* **api:** api update ([6c71e83](https://github.com/context-dot-dev/python-sdk/commit/6c71e83258954d60bf452dfb0ff98d505c5b8fd4))
* **api:** api update ([5d94310](https://github.com/context-dot-dev/python-sdk/commit/5d94310f089a9c68f371be77588f6d28d26e92b5))
* **api:** api update ([8cfbec2](https://github.com/context-dot-dev/python-sdk/commit/8cfbec23d5dc6d20eb1c01950bb1e15d7b5f6558))
* **api:** api update ([b4f32bb](https://github.com/context-dot-dev/python-sdk/commit/b4f32bbe3594730346a863e6cc9872880a6a0c67))
* **api:** api update ([7f5f368](https://github.com/context-dot-dev/python-sdk/commit/7f5f368fee87e0b76cb2598bd84fe74be2ca3c98))
* **api:** api update ([87df1d4](https://github.com/context-dot-dev/python-sdk/commit/87df1d46a0d754a0d3dc3cc68b4fd9d2cce93356))
* **api:** api update ([f91ea74](https://github.com/context-dot-dev/python-sdk/commit/f91ea744a88f266bc754d3225fbeb90e01d8c759))
* **api:** api update ([ed3e4c7](https://github.com/context-dot-dev/python-sdk/commit/ed3e4c7f6f4d0e23f1879959ac1cc534454ff8d8))
* **api:** api update ([eb66567](https://github.com/context-dot-dev/python-sdk/commit/eb66567eee137fe637b6629a0113b3af26eae9e9))
* **api:** manual updates ([5a4711d](https://github.com/context-dot-dev/python-sdk/commit/5a4711dd78aa1a27c8ed0318aab099a60a6a6363))
* **api:** manual updates ([4dc72c5](https://github.com/context-dot-dev/python-sdk/commit/4dc72c5ee1563a72f7d0cfbc3196fc94694acf95))
* **api:** manual updates ([62ec1b4](https://github.com/context-dot-dev/python-sdk/commit/62ec1b480e338243030e770e4a0cae33468575c2))
* **api:** manual updates ([17cbb91](https://github.com/context-dot-dev/python-sdk/commit/17cbb910aa48e07ced617793793165219952444f))
* **api:** manual updates ([d95285a](https://github.com/context-dot-dev/python-sdk/commit/d95285ae339e8df4d50e793e7c9938ac226974f1))
* **api:** manual updates ([152e848](https://github.com/context-dot-dev/python-sdk/commit/152e8489b6ecbbe717d48ac0c437e88c64e923a5))
* **api:** manual updates ([887cd82](https://github.com/context-dot-dev/python-sdk/commit/887cd82aaf78b8752cbf2fe8956ce81a9905d882))
* **api:** manual updates ([bfe7d93](https://github.com/context-dot-dev/python-sdk/commit/bfe7d93dd9719704e9f18b8397c30127affcf218))
* **api:** manual updates ([df07feb](https://github.com/context-dot-dev/python-sdk/commit/df07feb9025fb1e5f3555ae9dc98efc073b2d1e0))
* **api:** manual updates ([59f9ac6](https://github.com/context-dot-dev/python-sdk/commit/59f9ac61748a337bcbec52a0034f06cac9e1b3d9))
* **api:** manual updates ([59002c5](https://github.com/context-dot-dev/python-sdk/commit/59002c5632848838141179929202e55c3c53d6a9))
* **api:** manual updates ([89a4986](https://github.com/context-dot-dev/python-sdk/commit/89a49860aa2c253b9f12397684d7ee38670298b1))
* **api:** manual updates ([e850add](https://github.com/context-dot-dev/python-sdk/commit/e850add60f02a45cf5ca3d47cb2f8d79f2545107))
* **api:** manual updates ([ec427c1](https://github.com/context-dot-dev/python-sdk/commit/ec427c1d9a888f17310304714b099ec2487fea82))
* **api:** manual updates ([315c5dc](https://github.com/context-dot-dev/python-sdk/commit/315c5dcb1aa4982bf5e90b3fbe1223c969234a64))
* **api:** manual updates ([adc4bd6](https://github.com/context-dot-dev/python-sdk/commit/adc4bd6260c7bc6471fa060b66c1f3e8f368bf07))
* **api:** manual updates ([8f3190c](https://github.com/context-dot-dev/python-sdk/commit/8f3190c847269b9537c2000feadff81762171295))
* **api:** manual updates ([7c294f5](https://github.com/context-dot-dev/python-sdk/commit/7c294f5085d548520f19c3e00d11faccd9622825))
* **api:** manual updates ([bb1bf90](https://github.com/context-dot-dev/python-sdk/commit/bb1bf90daf24a834121f2656741b1bce3e611588))
* **api:** manual updates ([9039f16](https://github.com/context-dot-dev/python-sdk/commit/9039f1632ed997579d6ab4f55a83adcf2fbc3fce))
* **api:** manual updates ([fa44a02](https://github.com/context-dot-dev/python-sdk/commit/fa44a02f3397ae35b14ce65f8cacb60b4cc76b33))
* **api:** manual updates ([90c550f](https://github.com/context-dot-dev/python-sdk/commit/90c550fdeaefe75facfd24724c878a70f8aa35b4))
* clean up environment call outs ([3d8cf3d](https://github.com/context-dot-dev/python-sdk/commit/3d8cf3dcad83da7cf75078c501997fb0cfc4eefa))
* **client:** add custom JSON encoder for extended type support ([4d2628a](https://github.com/context-dot-dev/python-sdk/commit/4d2628ade95a98924df0a63347dc5d4263fa86e5))
* **client:** add follow_redirects request option ([7a9a565](https://github.com/context-dot-dev/python-sdk/commit/7a9a5654ef7f84e4b8231ec5c50b972dc2241dba))
* **client:** add support for aiohttp ([ec89992](https://github.com/context-dot-dev/python-sdk/commit/ec89992888ebc95015e914ec22ad479054797455))
* **client:** add support for binary request streaming ([fb022d1](https://github.com/context-dot-dev/python-sdk/commit/fb022d1dba2ccc882189db9f21a62de5321217d4))
* **client:** support file upload requests ([5a700a4](https://github.com/context-dot-dev/python-sdk/commit/5a700a45169a4bf3e13f7d27fd1eb0698db48b53))
* improve future compat with pydantic v3 ([3cc4580](https://github.com/context-dot-dev/python-sdk/commit/3cc4580e2035d82876574d3515d6f0e8b3194220))
* **types:** replace List[str] with SequenceNotStr in params ([e4204bb](https://github.com/context-dot-dev/python-sdk/commit/e4204bb3295a96c4eeea07e306a9866d1ee8e852))


### Bug Fixes

* avoid newer type syntax ([4eda6ab](https://github.com/context-dot-dev/python-sdk/commit/4eda6ab5d68888b9ae0a6f4c5333532603acbd06))
* **ci:** correct conditional ([ad26494](https://github.com/context-dot-dev/python-sdk/commit/ad26494daca49a55899f9e769e9b38e20f51857a))
* **ci:** release-doctor — report correct token name ([5dfdca8](https://github.com/context-dot-dev/python-sdk/commit/5dfdca8ac67612c7ebe230b03d8b30754c7ceb49))
* **client:** close streams without requiring full consumption ([8c87170](https://github.com/context-dot-dev/python-sdk/commit/8c8717069bf064ca9a467b1c478ed642a10d5342))
* **client:** correctly parse binary response | stream ([26be0c4](https://github.com/context-dot-dev/python-sdk/commit/26be0c417636a9be6f5b52fd079038b3eeb11484))
* **client:** don't send Content-Type header on GET requests ([34c2827](https://github.com/context-dot-dev/python-sdk/commit/34c2827853c1d1c04ac05d3ce3fa519179d60793))
* compat with Python 3.14 ([8602245](https://github.com/context-dot-dev/python-sdk/commit/860224506b4fe79750cff976b1bed305f4f826da))
* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([768e2d1](https://github.com/context-dot-dev/python-sdk/commit/768e2d13ddf92adde07ad4715419caa4b3257338))
* **deps:** bump minimum typing-extensions version ([b00d64f](https://github.com/context-dot-dev/python-sdk/commit/b00d64faf3853055f45d4f2224d1d1e7ecd408dd))
* **docs:** fix mcp installation instructions for remote servers ([04909f3](https://github.com/context-dot-dev/python-sdk/commit/04909f3e6ed80cf91c19354f03ad5eb0f92f4398))
* ensure streams are always closed ([77df827](https://github.com/context-dot-dev/python-sdk/commit/77df827c2608b4326d707c0ecbc93d7ec83957d5))
* **parsing:** correctly handle nested discriminated unions ([3f1078d](https://github.com/context-dot-dev/python-sdk/commit/3f1078dede16aed00d8e434b4491f4f3285cfe51))
* **parsing:** ignore empty metadata ([dca3c67](https://github.com/context-dot-dev/python-sdk/commit/dca3c6732cef49c169afc94625b8ccfecb11cdc2))
* **parsing:** parse extra field types ([eba3879](https://github.com/context-dot-dev/python-sdk/commit/eba38798002dd3cac30d4189e74bfe4c5a9700f9))
* **pydantic:** do not pass `by_alias` unless set ([e50e790](https://github.com/context-dot-dev/python-sdk/commit/e50e790617805b8d8e7433cab5c5818fc19e5414))
* **tests:** fix: tests which call HTTP endpoints directly with the example parameters ([b2bff71](https://github.com/context-dot-dev/python-sdk/commit/b2bff712704ec48751c0b2ea4f51960913811a98))
* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([f64c32a](https://github.com/context-dot-dev/python-sdk/commit/f64c32a4b1a4a7b4560d26fcc14fa9f66961bf5b))
* use async_to_httpx_files in patch method ([cfd96a1](https://github.com/context-dot-dev/python-sdk/commit/cfd96a1560076b2db2bdb36556f3546a06b4ad91))


### Chores

* add missing docstrings ([d511865](https://github.com/context-dot-dev/python-sdk/commit/d511865b2e098417a8ee142c082938e68db84cfb))
* add Python 3.14 classifier and testing ([c3c5690](https://github.com/context-dot-dev/python-sdk/commit/c3c5690cda3a9e5c5ca874799cf9018119f30781))
* bump `httpx-aiohttp` version to 0.1.9 ([ceb1df0](https://github.com/context-dot-dev/python-sdk/commit/ceb1df09dd39451859697ff35836cfa278ba420a))
* **ci:** change upload type ([9f67ed0](https://github.com/context-dot-dev/python-sdk/commit/9f67ed039e0b905f81d8c1e1a1bd79e9c997d483))
* **ci:** enable for pull requests ([d908899](https://github.com/context-dot-dev/python-sdk/commit/d9088990a6b2e760d1a425117848697882a2b5bd))
* **ci:** only run for pushes and fork pull requests ([4a9a6ac](https://github.com/context-dot-dev/python-sdk/commit/4a9a6acb4467d8f45b3d81967094fdd119f30bd2))
* **ci:** skip uploading artifacts on stainless-internal branches ([d4eb82a](https://github.com/context-dot-dev/python-sdk/commit/d4eb82a95117381b0f3ef3c8a06a7716370b654c))
* **ci:** upgrade `actions/github-script` ([2b8ee02](https://github.com/context-dot-dev/python-sdk/commit/2b8ee025004e0cb91395ca4dcfa8cca70e91f1dd))
* configure new SDK language ([1fc1964](https://github.com/context-dot-dev/python-sdk/commit/1fc1964f8ec52cd807d6c69d119dc9175551a94b))
* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([eedd772](https://github.com/context-dot-dev/python-sdk/commit/eedd772cb757bcff196b6ed21ac9e887b8423fe0))
* do not install brew dependencies in ./scripts/bootstrap by default ([f856a6b](https://github.com/context-dot-dev/python-sdk/commit/f856a6b751a5ff4c057eed53c9b765fa88b1df09))
* **docs:** remove reference to rye shell ([5d1533b](https://github.com/context-dot-dev/python-sdk/commit/5d1533ba7fd39e6d1b0cc4cd44793e4de4233d64))
* **docs:** remove unnecessary param examples ([93f2f3f](https://github.com/context-dot-dev/python-sdk/commit/93f2f3f95c7ebaa648a16c752d4d81c48929c39c))
* **docs:** use environment variables for authentication in code snippets ([ab01c66](https://github.com/context-dot-dev/python-sdk/commit/ab01c662dc0eeff8e6335f9296c27264fbd27ce2))
* format all `api.md` files ([1e07eb2](https://github.com/context-dot-dev/python-sdk/commit/1e07eb24f5f98442570db5b59cca02beba01791d))
* **internal/tests:** avoid race condition with implicit client cleanup ([ccaa28b](https://github.com/context-dot-dev/python-sdk/commit/ccaa28b34cfbd24a0f46371dca4e43ab7a15fa61))
* **internal:** add missing files argument to base client ([a0aab9c](https://github.com/context-dot-dev/python-sdk/commit/a0aab9cdf8e231a1c1e0177484944f04af00aeaa))
* **internal:** add request options to SSE classes ([2c7a465](https://github.com/context-dot-dev/python-sdk/commit/2c7a465cd6c6af51ee31c51e654197c5b2f2141c))
* **internal:** add Sequence related utils ([6e617e9](https://github.com/context-dot-dev/python-sdk/commit/6e617e978bd81bed9d39aa5be446c0697d96a173))
* **internal:** bump dependencies ([2e44fb1](https://github.com/context-dot-dev/python-sdk/commit/2e44fb1f73e3fbec9bb6326da4fbbf94d40dcd0d))
* **internal:** bump pinned h11 dep ([a9e93bf](https://github.com/context-dot-dev/python-sdk/commit/a9e93bf5b4f7d4d6bf2c82b9e1db113a8396d398))
* **internal:** change ci workflow machines ([169d92b](https://github.com/context-dot-dev/python-sdk/commit/169d92b7eda9c15d806accc91e89033d0e4e0dc2))
* **internal:** codegen related update ([67b3cdd](https://github.com/context-dot-dev/python-sdk/commit/67b3cdd7dbc80aa0195894c80c3ca2636f689cf7))
* **internal:** codegen related update ([1fe969e](https://github.com/context-dot-dev/python-sdk/commit/1fe969e85edcb0370dbd7f926c860115939e0aa9))
* **internal:** codegen related update ([2b591ec](https://github.com/context-dot-dev/python-sdk/commit/2b591ec1951445ed47e3c7d5e2f129e04133b42e))
* **internal:** codegen related update ([92cf858](https://github.com/context-dot-dev/python-sdk/commit/92cf85837fb7a56a98736c97d5115308e51c5906))
* **internal:** detect missing future annotations with ruff ([2d0454e](https://github.com/context-dot-dev/python-sdk/commit/2d0454e6f67dd4700753139aa49c7c774ead033a))
* **internal:** fix lint error on Python 3.14 ([52df74d](https://github.com/context-dot-dev/python-sdk/commit/52df74dc18219979bf3c62b6d682e04cfc10af67))
* **internal:** fix ruff target version ([8674d17](https://github.com/context-dot-dev/python-sdk/commit/8674d1739383a872081dbc40b3726572654a5800))
* **internal:** grammar fix (it's -&gt; its) ([569ba5e](https://github.com/context-dot-dev/python-sdk/commit/569ba5e3563091f8e4f770c279c805ad43cafa50))
* **internal:** make `test_proxy_environment_variables` more resilient ([481029b](https://github.com/context-dot-dev/python-sdk/commit/481029be8d533936b4078d6eeecf135b102463c3))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([b7ecf85](https://github.com/context-dot-dev/python-sdk/commit/b7ecf85a40b0f93e742349f13b986f1263a2cc73))
* **internal:** move mypy configurations to `pyproject.toml` file ([62bff96](https://github.com/context-dot-dev/python-sdk/commit/62bff96543fce02199301107ad8fea0f86883ebd))
* **internal:** remove mock server code ([7ecae89](https://github.com/context-dot-dev/python-sdk/commit/7ecae891adfda542f0bfd7d0b94a3b098742e4f0))
* **internal:** tweak CI branches ([792abc0](https://github.com/context-dot-dev/python-sdk/commit/792abc0a5813db36397413e29e8741810321878f))
* **internal:** update `actions/checkout` version ([da116bb](https://github.com/context-dot-dev/python-sdk/commit/da116bb533a1e98211c72c5c95eb2eb8b725e5d7))
* **internal:** update comment in script ([59767cf](https://github.com/context-dot-dev/python-sdk/commit/59767cfff3a11d740c30d764b566730551b1e259))
* **internal:** update conftest.py ([fd16274](https://github.com/context-dot-dev/python-sdk/commit/fd16274f9eb87fac48f5d746e628f135f98ff052))
* **internal:** update pydantic dependency ([7800848](https://github.com/context-dot-dev/python-sdk/commit/7800848421ccea5af40e1c7cc8c15708b1c4948d))
* **internal:** update pyright exclude list ([b0ec69a](https://github.com/context-dot-dev/python-sdk/commit/b0ec69ae1a0caa28e00b37df2ad8e602ca127c35))
* **internal:** version bump ([7a15a0a](https://github.com/context-dot-dev/python-sdk/commit/7a15a0aceaca0cd700f7aab8282e5bdef8cbf31f))
* **package:** drop Python 3.8 support ([ecc46d0](https://github.com/context-dot-dev/python-sdk/commit/ecc46d081a6d8ecbbdb633e444218f0d12487f2b))
* **package:** mark python 3.13 as supported ([4600562](https://github.com/context-dot-dev/python-sdk/commit/46005627ab1a6e83e62bb90a8b8f0183b2292786))
* **project:** add settings file for vscode ([5218747](https://github.com/context-dot-dev/python-sdk/commit/5218747ee50439e600cfb756f14364d9a7e7aef3))
* **readme:** fix version rendering on pypi ([ed9ea71](https://github.com/context-dot-dev/python-sdk/commit/ed9ea71094d6bede408dd145d9951bd5bf24c0b8))
* **readme:** update badges ([727b0fa](https://github.com/context-dot-dev/python-sdk/commit/727b0fa230d8a40abbd1e36e592ba3ba05b6f8eb))
* speedup initial import ([995537f](https://github.com/context-dot-dev/python-sdk/commit/995537fa33a6c193350c3d730505591a700a3af5))
* sync repo ([5180c7e](https://github.com/context-dot-dev/python-sdk/commit/5180c7e58c8d720173e9bd49149dc48a912bca52))
* **tests:** add tests for httpx client instantiation & proxies ([bb70721](https://github.com/context-dot-dev/python-sdk/commit/bb70721dd5ac47752cc749ac9269eb4e7d1bb6d4))
* **tests:** run tests in parallel ([b12584c](https://github.com/context-dot-dev/python-sdk/commit/b12584c87749c3a9e06653418a9e3365f80cfee0))
* **tests:** skip some failing tests on the latest python versions ([1c82bc6](https://github.com/context-dot-dev/python-sdk/commit/1c82bc6b846e17da31ec6798c9fcd59336709a60))
* **types:** change optional parameter type from NotGiven to Omit ([ef0373e](https://github.com/context-dot-dev/python-sdk/commit/ef0373ec0840486ad33c4cac1af9e306d12debc9))
* update @stainless-api/prism-cli to v5.15.0 ([c3e909c](https://github.com/context-dot-dev/python-sdk/commit/c3e909c65e6d21d669321ac53dbb7ac84a5d9afc))
* update github action ([66063f3](https://github.com/context-dot-dev/python-sdk/commit/66063f3144f528c5268e056fd4e90ae65d759c30))
* update lockfile ([8102591](https://github.com/context-dot-dev/python-sdk/commit/8102591bdc579695e7c9e569962d4e08dedb5ac1))
* update mock server docs ([8d2e54b](https://github.com/context-dot-dev/python-sdk/commit/8d2e54bc9152c1f461e0992da97a83430b21f7c2))
* update SDK settings ([742f3b1](https://github.com/context-dot-dev/python-sdk/commit/742f3b18ff6be8ad43546b721faa8e19f517c202))
* update SDK settings ([7d20c93](https://github.com/context-dot-dev/python-sdk/commit/7d20c9391955189295df7dd145946dd0b82686dc))
* update SDK settings ([be2487f](https://github.com/context-dot-dev/python-sdk/commit/be2487f18b9891af6d337d7b9db24ea33122382c))
* update SDK settings ([f7a639b](https://github.com/context-dot-dev/python-sdk/commit/f7a639bcc1d10e14c42eb59e109c2bdb6c3cc761))
* update SDK settings ([d65d040](https://github.com/context-dot-dev/python-sdk/commit/d65d04065c5dd84d2d4d57e2f0fddf78d0a56132))


### Documentation

* **client:** fix httpx.Timeout documentation reference ([05629cf](https://github.com/context-dot-dev/python-sdk/commit/05629cf3a6cef8bf5b65aa4df60528e313883a7b))
* prominently feature MCP server setup in root SDK readmes ([6ca0c13](https://github.com/context-dot-dev/python-sdk/commit/6ca0c134a8a6ac54af90cbc8562f716141dd57c2))

## 0.2.0 (2026-03-18)

Full Changelog: [v0.1.0...v0.2.0](https://github.com/brand-dot-dev/context-python-sdk/compare/v0.1.0...v0.2.0)

### Features

* **api:** api update ([c4538b4](https://github.com/brand-dot-dev/context-python-sdk/commit/c4538b459e6dcee56fb4b2ca85c94db4589d4318))
* **api:** manual updates ([8304083](https://github.com/brand-dot-dev/context-python-sdk/commit/830408303450a4b85dfd444a2c4790cc8fecf292))
* **api:** manual updates ([3285d21](https://github.com/brand-dot-dev/context-python-sdk/commit/3285d21cae790e5529ba6fcd7a79612ffc7e7738))

## 0.1.0 (2026-03-18)

Full Changelog: [v0.0.3...v0.1.0](https://github.com/brand-dot-dev/context-python-sdk/compare/v0.0.3...v0.1.0)

### Features

* **api:** api update ([5cc1e7d](https://github.com/brand-dot-dev/context-python-sdk/commit/5cc1e7d56a2bc8210d4b2b06c581459cea572210))


### Bug Fixes

* **deps:** bump minimum typing-extensions version ([4695dbc](https://github.com/brand-dot-dev/context-python-sdk/commit/4695dbc34b87e85188379626840776680c6bb9b6))
* **pydantic:** do not pass `by_alias` unless set ([b1723b9](https://github.com/brand-dot-dev/context-python-sdk/commit/b1723b9dcac429353c6d02808e6d795e5ed5caa3))


### Chores

* **internal:** tweak CI branches ([0dbacf7](https://github.com/brand-dot-dev/context-python-sdk/commit/0dbacf7d2c95a87668cd1fc052378984ca1a865e))

## 0.0.3 (2026-03-14)

Full Changelog: [v0.0.2...v0.0.3](https://github.com/brand-dot-dev/context-python-sdk/compare/v0.0.2...v0.0.3)

### Chores

* update SDK settings ([0c90793](https://github.com/brand-dot-dev/context-python-sdk/commit/0c90793462f3394063c47abf0bfb3b2bed60b685))

## 0.0.2 (2026-03-14)

Full Changelog: [v0.0.1...v0.0.2](https://github.com/brand-dot-dev/context-python-sdk/compare/v0.0.1...v0.0.2)

### Chores

* configure new SDK language ([0277c2c](https://github.com/brand-dot-dev/context-python-sdk/commit/0277c2c3a9c03e58f50a2628c133612140dd6f73))
* update SDK settings ([154e20a](https://github.com/brand-dot-dev/context-python-sdk/commit/154e20a04eed818849ddcada3f11d97b918abf46))
* update SDK settings ([212e987](https://github.com/brand-dot-dev/context-python-sdk/commit/212e987d1d5d6dbbf0bc5f5a1a6eab6a69e67775))
