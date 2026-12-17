# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .logo_asset import LogoAsset

__all__ = [
    "BrandLookupResponse",
    "Brand",
    "BrandAddress",
    "BrandBackdrop",
    "BrandBackdropColor",
    "BrandColors",
    "BrandColorsPalette",
    "BrandEmployees",
    "BrandFavicon",
    "BrandFont",
    "BrandFontFace",
    "BrandIcon",
    "BrandIconDark",
    "BrandIconLight",
    "BrandIndustry",
    "BrandLinks",
    "BrandLogo",
    "BrandLogoDark",
    "BrandLogoLight",
    "BrandSocials",
    "BrandStock",
    "BrandStyleguide",
    "BrandStyleguideComponents",
    "BrandStyleguideComponentsButton",
    "BrandStyleguideComponentsButtonLink",
    "BrandStyleguideComponentsButtonPrimary",
    "BrandStyleguideComponentsButtonSecondary",
    "BrandStyleguideComponentsCard",
    "BrandStyleguideShadows",
    "BrandStyleguideSpacing",
    "BrandStyleguideTypography",
    "BrandStyleguideTypographyH1",
    "BrandStyleguideTypographyH2",
    "BrandStyleguideTypographyH3",
    "BrandStyleguideTypographyH4",
    "BrandStyleguideTypographyP",
    "CacheMetadata",
    "KeyMetadata",
]


class BrandAddress(BaseModel):
    """Physical address of the brand."""

    city: Optional[str] = None
    """City."""

    country: Optional[str] = None
    """Country name."""

    country_code: Optional[str] = None
    """ISO 3166-1 alpha-2 country code, such as `US`."""

    postal_code: Optional[str] = None
    """Postal code."""

    region: Optional[str] = None
    """State or region."""

    region_code: Optional[str] = None
    """State or region code, such as `CA`."""

    street_address: Optional[str] = None
    """Street address."""


class BrandBackdropColor(BaseModel):
    hex: str
    """Hex color code, such as `#533afd`."""

    name: Optional[str] = None
    """Human-readable color name."""


class BrandBackdrop(BaseModel):
    colors: List[BrandBackdropColor]
    """Colors in the image."""

    height: int
    """Height, in pixels."""

    url: str
    """URL of the hosted image."""

    width: int
    """Width, in pixels."""


class BrandColorsPalette(BaseModel):
    hex: str
    """Hex color code, such as `#533afd`."""

    name: Optional[str] = None
    """Human-readable color name."""

    source: Optional[Literal["site", "logo"]] = None
    """Whether the color comes from the website or from a logo."""


class BrandColors(BaseModel):
    """Brand colors."""

    background: Optional[str] = None
    """Background color of the brand's website, in hex."""

    palette: List[BrandColorsPalette]
    """Every brand color found."""

    primary: Optional[str] = None
    """Main brand color, in hex."""

    text: Optional[str] = None
    """Text color of the brand's website, in hex."""


class BrandEmployees(BaseModel):
    """Employee headcount."""

    count: Optional[int] = None
    """Exact employee count."""

    max: Optional[int] = None
    """Upper bound of the headcount range. `null` for open-ended ranges."""

    min: Optional[int] = None
    """Lower bound of the headcount range."""


class BrandFavicon(BaseModel):
    """Icon browsers show in the tab of the brand's website.

    `null` when the website has none of its own.
    """

    height: int
    """Height, in pixels."""

    url: str
    """URL of the hosted image."""

    width: int
    """Width, in pixels."""


class BrandFontFace(BaseModel):
    style: str
    """CSS `font-style`, such as `normal` or `italic`."""

    unicode_range: Optional[str] = None
    """CSS `unicode-range`, when the file covers only some characters."""

    url: str
    """URL of the font file, or an inline data URL."""

    weight: str
    """CSS `font-weight`. A variable font has a range, such as `300 500`."""

    width: Optional[str] = None
    """CSS `font-stretch`, when the font sets one."""


class BrandFont(BaseModel):
    faces: List[BrandFontFace]
    """Font files, ready for `@font-face`."""

    family: str
    """Font family name, as it appears in `font_family`."""

    source: Optional[Literal["google", "custom"]] = None
    """`google` for Google Fonts, `custom` for any other font file.

    `null` when the font has no file, such as a system font.
    """

    used_for: List[Literal["h1", "h2", "h3", "h4", "p", "button"]]
    """Where the website uses the font."""


class BrandIconDark(BaseModel):
    """Image to place on a dark background."""

    height: int
    """Height, in pixels."""

    url: str
    """URL of the hosted image."""

    width: int
    """Width, in pixels."""


class BrandIconLight(BaseModel):
    """Image to place on a light background."""

    height: int
    """Height, in pixels."""

    url: str
    """URL of the hosted image."""

    width: int
    """Width, in pixels."""


class BrandIcon(BaseModel):
    """Best square icon for each background."""

    dark: Optional[BrandIconDark] = None
    """Image to place on a dark background."""

    light: Optional[BrandIconLight] = None
    """Image to place on a light background."""


class BrandIndustry(BaseModel):
    industry: Literal[
        "Aerospace & Defense",
        "Technology",
        "Finance",
        "Healthcare",
        "Retail & E-commerce",
        "Entertainment",
        "Education",
        "Government & Nonprofit",
        "Industrial & Energy",
        "Automotive & Transportation",
        "Lifestyle & Leisure",
        "Luxury & Fashion",
        "News & Media",
        "Sports",
        "Real Estate & PropTech",
        "Legal & Compliance",
        "Telecommunications",
        "Agriculture & Food",
        "Professional Services & Agencies",
        "Chemicals & Materials",
        "Logistics & Supply Chain",
        "Hospitality & Tourism",
        "Construction & Built Environment",
        "Consumer Packaged Goods (CPG)",
    ]
    """Top-level industry in the Easy Industry Classification (EIC)."""

    subindustry: Literal[
        "Defense Systems & Military Hardware",
        "Aerospace Manufacturing",
        "Avionics & Navigation Technology",
        "Subsea & Naval Defense Systems",
        "Space & Satellite Technology",
        "Defense IT & Systems Integration",
        "Software (B2B)",
        "Software (B2C)",
        "Cloud Infrastructure & DevOps",
        "Cybersecurity",
        "Artificial Intelligence & Machine Learning",
        "Data Infrastructure & Analytics",
        "Hardware & Semiconductors",
        "Fintech Infrastructure",
        "eCommerce & Marketplace Platforms",
        "Developer Tools & APIs",
        "Web3 & Blockchain",
        "XR & Spatial Computing",
        "Banking & Lending",
        "Investment Management & WealthTech",
        "Insurance & InsurTech",
        "Payments & Money Movement",
        "Accounting, Tax & Financial Planning Tools",
        "Capital Markets & Trading Platforms",
        "Financial Infrastructure & APIs",
        "Credit Scoring & Risk Management",
        "Cryptocurrency & Digital Assets",
        "BNPL & Alternative Financing",
        "Healthcare Providers & Services",
        "Pharmaceuticals & Drug Development",
        "Medical Devices & Diagnostics",
        "Biotechnology & Genomics",
        "Digital Health & Telemedicine",
        "Health Insurance & Benefits Tech",
        "Clinical Trials & Research Platforms",
        "Mental Health & Wellness",
        "Healthcare IT & EHR Systems",
        "Consumer Health & Wellness Products",
        "Online Marketplaces",
        "Direct-to-Consumer (DTC) Brands",
        "Retail Tech & Point-of-Sale Systems",
        "Omnichannel & In-Store Retail",
        "E-commerce Enablement & Infrastructure",
        "Subscription & Membership Commerce",
        "Social Commerce & Influencer Platforms",
        "Fashion & Apparel Retail",
        "Food, Beverage & Grocery E-commerce",
        "Streaming Platforms (Video, Music, Audio)",
        "Gaming & Interactive Entertainment",
        "Creator Economy & Influencer Platforms",
        "Film, TV & Production Studios",
        "Events, Venues & Live Entertainment",
        "Virtual Worlds & Metaverse Experiences",
        "K-12 Education Platforms & Tools",
        "Higher Education & University Tech",
        "Online Learning & MOOCs",
        "Test Prep & Certification",
        "Corporate Training & Upskilling",
        "Tutoring & Supplemental Learning",
        "Education Management Systems (LMS/SIS)",
        "Language Learning",
        "Creator-Led & Cohort-Based Courses",
        "Special Education & Accessibility Tools",
        "Government Technology & Digital Services",
        "Civic Engagement & Policy Platforms",
        "International Development & Humanitarian Aid",
        "Philanthropy & Grantmaking",
        "Nonprofit Operations & Fundraising Tools",
        "Public Health & Social Services",
        "Education & Youth Development Programs",
        "Environmental & Climate Action Organizations",
        "Legal Aid & Social Justice Advocacy",
        "Municipal & Infrastructure Services",
        "Manufacturing & Industrial Automation",
        "Energy Production (Oil, Gas, Nuclear)",
        "Renewable Energy & Cleantech",
        "Utilities & Grid Infrastructure",
        "Industrial IoT & Monitoring Systems",
        "Construction & Heavy Equipment",
        "Mining & Natural Resources",
        "Environmental Engineering & Sustainability",
        "Energy Storage & Battery Technology",
        "Automotive OEMs & Vehicle Manufacturing",
        "Electric Vehicles (EVs) & Charging Infrastructure",
        "Mobility-as-a-Service (MaaS)",
        "Fleet Management",
        "Public Transit & Urban Mobility",
        "Autonomous Vehicles & ADAS",
        "Aftermarket Parts & Services",
        "Telematics & Vehicle Connectivity",
        "Aviation & Aerospace Transport",
        "Maritime Shipping",
        "Fitness & Wellness",
        "Beauty & Personal Care",
        "Home & Living",
        "Dating & Relationships",
        "Hobbies, Crafts & DIY",
        "Outdoor & Recreational Gear",
        "Events, Experiences & Ticketing Platforms",
        "Designer & Luxury Apparel",
        "Accessories, Jewelry & Watches",
        "Footwear & Leather Goods",
        "Beauty, Fragrance & Skincare",
        "Fashion Marketplaces & Retail Platforms",
        "Sustainable & Ethical Fashion",
        "Resale, Vintage & Circular Fashion",
        "Fashion Tech & Virtual Try-Ons",
        "Streetwear & Emerging Luxury",
        "Couture & Made-to-Measure",
        "News Publishing & Journalism",
        "Advertising, Adtech & Media Buying",
        "Digital Media & Content Platforms",
        "Broadcasting (TV & Radio)",
        "Podcasting & Audio Media",
        "News Aggregators & Curation Tools",
        "Independent & Creator-Led Media",
        "Newsletters & Substack-Style Platforms",
        "Political & Investigative Media",
        "Trade & Niche Publications",
        "Media Monitoring & Analytics",
        "Professional Teams & Leagues",
        "Sports Media & Broadcasting",
        "Sports Betting & Fantasy Sports",
        "Fitness & Athletic Training Platforms",
        "Sportswear & Equipment",
        "Esports & Competitive Gaming",
        "Sports Venues & Event Management",
        "Athlete Management & Talent Agencies",
        "Sports Tech & Performance Analytics",
        "Youth, Amateur & Collegiate Sports",
        "Real Estate Marketplaces",
        "Property Management Software",
        "Rental Platforms",
        "Mortgage & Lending Tech",
        "Real Estate Investment Platforms",
        "Law Firms & Legal Services",
        "Legal Tech & Automation",
        "Regulatory Compliance",
        "E-Discovery & Litigation Tools",
        "Contract Management",
        "Governance, Risk & Compliance (GRC)",
        "IP & Trademark Management",
        "Legal Research & Intelligence",
        "Compliance Training & Certification",
        "Whistleblower & Ethics Reporting",
        "Mobile & Wireless Networks (3G/4G/5G)",
        "Broadband & Fiber Internet",
        "Satellite & Space-Based Communications",
        "Network Equipment & Infrastructure",
        "Telecom Billing & OSS/BSS Systems",
        "VoIP & Unified Communications",
        "Internet Service Providers (ISPs)",
        "Edge Computing & Network Virtualization",
        "IoT Connectivity Platforms",
        "Precision Agriculture & AgTech",
        "Crop & Livestock Production",
        "Food & Beverage Manufacturing & Processing",
        "Food Distribution",
        "Restaurants & Food Service",
        "Agricultural Inputs & Equipment",
        "Sustainable & Regenerative Agriculture",
        "Seafood & Aquaculture",
        "Management Consulting",
        "Marketing & Advertising Agencies",
        "Design, Branding & Creative Studios",
        "IT Services & Managed Services",
        "Staffing, Recruiting & Talent",
        "Accounting & Tax Firms",
        "Public Relations & Communications",
        "Business Process Outsourcing (BPO)",
        "Professional Training & Coaching",
        "Specialty Chemicals",
        "Commodity & Petrochemicals",
        "Polymers, Plastics & Rubber",
        "Coatings, Adhesives & Sealants",
        "Industrial Gases",
        "Advanced Materials & Composites",
        "Battery Materials & Energy Storage",
        "Electronic Materials & Semiconductor Chemicals",
        "Agrochemicals & Fertilizers",
        "Freight & Transportation Tech",
        "Last-Mile Delivery",
        "Warehouse Automation",
        "Supply Chain Visibility Platforms",
        "Logistics Marketplaces",
        "Shipping & Freight Forwarding",
        "Cold Chain Logistics",
        "Reverse Logistics & Returns",
        "Cross-Border Trade Tech",
        "Transportation Management Systems (TMS)",
        "Hotels & Accommodation",
        "Vacation Rentals & Short-Term Stays",
        "Restaurant Tech & Management",
        "Travel Booking Platforms",
        "Tourism Experiences & Activities",
        "Cruise Lines & Marine Tourism",
        "Hospitality Management Systems",
        "Event & Venue Management",
        "Corporate Travel Management",
        "Travel Insurance & Protection",
        "Construction Management Software",
        "BIM/CAD & Design Tools",
        "Construction Marketplaces",
        "Equipment Rental & Management",
        "Building Materials & Procurement",
        "Construction Workforce Management",
        "Project Estimation & Bidding",
        "Modular & Prefab Construction",
        "Construction Safety & Compliance",
        "Smart Building Technology",
        "Food & Beverage CPG",
        "Home & Personal Care CPG",
        "CPG Analytics & Insights",
        "Direct-to-Consumer CPG Brands",
        "CPG Supply Chain & Distribution",
        "Private Label Manufacturing",
        "CPG Retail Intelligence",
        "Sustainable CPG & Packaging",
        "Beauty & Cosmetics CPG",
        "Health & Wellness CPG",
    ]
    """Subindustry in the Easy Industry Classification (EIC)."""


class BrandLinks(BaseModel):
    """Key pages on the brand's website."""

    blog: Optional[str] = None
    """URL of the blog or newsroom."""

    careers: Optional[str] = None
    """URL of the careers page."""

    contact: Optional[str] = None
    """URL of the contact page."""

    pricing: Optional[str] = None
    """URL of the pricing page."""

    privacy: Optional[str] = None
    """URL of the privacy policy."""

    terms: Optional[str] = None
    """URL of the terms of service."""


class BrandLogoDark(BaseModel):
    """Image to place on a dark background."""

    height: int
    """Height, in pixels."""

    url: str
    """URL of the hosted image."""

    width: int
    """Width, in pixels."""


class BrandLogoLight(BaseModel):
    """Image to place on a light background."""

    height: int
    """Height, in pixels."""

    url: str
    """URL of the hosted image."""

    width: int
    """Width, in pixels."""


class BrandLogo(BaseModel):
    """Best wide logo for each background."""

    dark: Optional[BrandLogoDark] = None
    """Image to place on a dark background."""

    light: Optional[BrandLogoLight] = None
    """Image to place on a light background."""


class BrandSocials(BaseModel):
    """Social profile URLs by platform. Only platforms the brand is on are present."""

    appstore: Optional[str] = None

    behance: Optional[str] = None

    crunchbase: Optional[str] = None

    discord: Optional[str] = None

    dribbble: Optional[str] = None

    facebook: Optional[str] = None

    flickr: Optional[str] = None

    giphy: Optional[str] = None

    github: Optional[str] = None

    imdb: Optional[str] = None

    instagram: Optional[str] = None

    line: Optional[str] = None

    linkedin: Optional[str] = None

    medium: Optional[str] = None

    pinterest: Optional[str] = None

    playstore: Optional[str] = None

    producthunt: Optional[str] = None

    reddit: Optional[str] = None

    snapchat: Optional[str] = None

    soundcloud: Optional[str] = None

    spotify: Optional[str] = None

    telegram: Optional[str] = None

    tiktok: Optional[str] = None

    tripadvisor: Optional[str] = None

    tumblr: Optional[str] = None

    twitch: Optional[str] = None

    vimeo: Optional[str] = None

    whatsapp: Optional[str] = None

    x: Optional[str] = None

    yelp: Optional[str] = None

    youtube: Optional[str] = None


class BrandStock(BaseModel):
    """Stock listing. `null` when the company is not publicly traded."""

    exchange: str
    """Exchange the stock trades on."""

    ticker: str
    """Stock ticker symbol."""


class BrandStyleguideComponentsButtonLink(BaseModel):
    background_color: str

    border_color: str

    border_radius: str

    border_style: str

    border_width: str

    box_shadow: str

    color: str
    """Text color."""

    css: str
    """Ready-to-use CSS declarations for this style."""

    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    min_height: str

    min_width: str

    padding: str

    text_decoration: str

    text_decoration_color: Optional[str] = None
    """Underline color, when it differs from the text color."""


class BrandStyleguideComponentsButtonPrimary(BaseModel):
    background_color: str

    border_color: str

    border_radius: str

    border_style: str

    border_width: str

    box_shadow: str

    color: str
    """Text color."""

    css: str
    """Ready-to-use CSS declarations for this style."""

    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    min_height: str

    min_width: str

    padding: str

    text_decoration: str

    text_decoration_color: Optional[str] = None
    """Underline color, when it differs from the text color."""


class BrandStyleguideComponentsButtonSecondary(BaseModel):
    background_color: str

    border_color: str

    border_radius: str

    border_style: str

    border_width: str

    box_shadow: str

    color: str
    """Text color."""

    css: str
    """Ready-to-use CSS declarations for this style."""

    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    min_height: str

    min_width: str

    padding: str

    text_decoration: str

    text_decoration_color: Optional[str] = None
    """Underline color, when it differs from the text color."""


class BrandStyleguideComponentsButton(BaseModel):
    """Button and text link styles."""

    link: Optional[BrandStyleguideComponentsButtonLink] = None

    primary: Optional[BrandStyleguideComponentsButtonPrimary] = None

    secondary: Optional[BrandStyleguideComponentsButtonSecondary] = None


class BrandStyleguideComponentsCard(BaseModel):
    """Card style."""

    background_color: str

    border_color: str

    border_radius: str

    border_style: str

    border_width: str

    box_shadow: str

    color: str
    """Text color."""

    css: str
    """Ready-to-use CSS declarations for this style."""

    padding: str


class BrandStyleguideComponents(BaseModel):
    """Component styles."""

    button: BrandStyleguideComponentsButton
    """Button and text link styles."""

    card: Optional[BrandStyleguideComponentsCard] = None
    """Card style."""


class BrandStyleguideShadows(BaseModel):
    """Box shadow scale, plus the inset shadow."""

    inner: Optional[str] = None

    lg: Optional[str] = None

    md: Optional[str] = None

    sm: Optional[str] = None

    xl: Optional[str] = None


class BrandStyleguideSpacing(BaseModel):
    """Spacing scale."""

    lg: str

    md: str

    sm: str

    xl: str

    xs: str


class BrandStyleguideTypographyH1(BaseModel):
    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    letter_spacing: str

    line_height: str


class BrandStyleguideTypographyH2(BaseModel):
    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    letter_spacing: str

    line_height: str


class BrandStyleguideTypographyH3(BaseModel):
    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    letter_spacing: str

    line_height: str


class BrandStyleguideTypographyH4(BaseModel):
    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    letter_spacing: str

    line_height: str


class BrandStyleguideTypographyP(BaseModel):
    font_fallbacks: List[str]
    """Full font stack, in order."""

    font_family: str
    """First font in the stack."""

    font_size: str

    font_weight: float

    letter_spacing: str

    line_height: str


class BrandStyleguideTypography(BaseModel):
    """Heading and paragraph styles."""

    h1: Optional[BrandStyleguideTypographyH1] = None

    h2: Optional[BrandStyleguideTypographyH2] = None

    h3: Optional[BrandStyleguideTypographyH3] = None

    h4: Optional[BrandStyleguideTypographyH4] = None

    p: Optional[BrandStyleguideTypographyP] = None


class BrandStyleguide(BaseModel):
    """Styles measured on the website.

    A style the website does not use is `null`, and so is the whole styleguide when the website could not be read.
    """

    components: BrandStyleguideComponents
    """Component styles."""

    mode: Literal["light", "dark"]
    """Whether the website is mainly light or dark."""

    shadows: BrandStyleguideShadows
    """Box shadow scale, plus the inset shadow."""

    spacing: Optional[BrandStyleguideSpacing] = None
    """Spacing scale."""

    typography: BrandStyleguideTypography
    """Heading and paragraph styles."""


class Brand(BaseModel):
    """The brand's identity, visual assets, website styles, and company details.

    Every field is always present: unknown values are `null` and empty lists are `[]`.
    """

    address: Optional[BrandAddress] = None
    """Physical address of the brand."""

    backdrops: List[BrandBackdrop]
    """Backdrop images, such as social profile banners."""

    colors: BrandColors
    """Brand colors."""

    description: Optional[str] = None
    """Short description of the brand."""

    domain: str
    """Domain of the brand."""

    email: Optional[str] = None
    """Contact email address."""

    employees: BrandEmployees
    """Employee headcount."""

    favicon: Optional[BrandFavicon] = None
    """Icon browsers show in the tab of the brand's website.

    `null` when the website has none of its own.
    """

    fonts: List[BrandFont]
    """Fonts the website uses."""

    icon: BrandIcon
    """Best square icon for each background."""

    industries: List[BrandIndustry]
    """Industries the brand operates in."""

    is_nsfw: Optional[bool] = None
    """Whether the content is not safe for work (NSFW)."""

    language: Optional[str] = None
    """Language code of the brand's website, such as `en`."""

    links: BrandLinks
    """Key pages on the brand's website."""

    logo: BrandLogo
    """Best wide logo for each background."""

    logos: List[LogoAsset]
    """Every logo and icon found, best first."""

    name: Optional[str] = None
    """Brand name."""

    phone: Optional[str] = None
    """Contact phone number."""

    slogan: Optional[str] = None
    """Brand slogan or tagline."""

    socials: BrandSocials
    """Social profile URLs by platform. Only platforms the brand is on are present."""

    stock: Optional[BrandStock] = None
    """Stock listing. `null` when the company is not publicly traded."""

    styleguide: Optional[BrandStyleguide] = None
    """Styles measured on the website.

    A style the website does not use is `null`, and so is the whole styleguide when
    the website could not be read.
    """


class CacheMetadata(BaseModel):
    """Cache status of this response."""

    age_ms: int
    """Age of the cached data, in milliseconds. `0` for `miss` and `zdr`."""

    status: Literal["hit", "miss", "zdr"]
    """
    `hit` when served from cache, `miss` when fetched fresh, `zdr` when zero data
    retention bypassed the cache.
    """


class KeyMetadata(BaseModel):
    """Credits this request used and your remaining balance."""

    credits_consumed: int
    """Credits charged for this request."""

    credits_remaining: int
    """Credits your organization has left after this request."""


class BrandLookupResponse(BaseModel):
    brand: Brand
    """The brand's identity, visual assets, website styles, and company details.

    Every field is always present: unknown values are `null` and empty lists are
    `[]`.
    """

    cache_metadata: CacheMetadata
    """Cache status of this response."""

    partial: bool
    """`true` when the `timeoutOpts` deadline ended processing early.

    Unfinished fields are `null` or empty.
    """

    request_id: str
    """Unique ID of this request, also in `X-Request-Id`.

    Include it when contacting support.
    """

    key_metadata: Optional[KeyMetadata] = None
    """Credits this request used and your remaining balance."""
