"""LangChain integration for the Geekflare API."""

from importlib import metadata

from langchain_geekflare._api import GeekflareAPIWrapper
from langchain_geekflare.tools import (
    GeekflareBrand,
    GeekflareBrokenLinks,
    GeekflareCrawl,
    GeekflareDnsRecords,
    GeekflareDnsSec,
    GeekflareLighthouse,
    GeekflareLoadTime,
    GeekflareMap,
    GeekflareMetaScrape,
    GeekflareMixedContent,
    GeekflareRedirectCheck,
    GeekflareScrape,
    GeekflareScrapeAsync,
    GeekflareScrapeAsyncCancel,
    GeekflareScrapeAsyncStatus,
    GeekflareScreenshot,
    GeekflareSearch,
    GeekflareSiteStatus,
    GeekflareTlsScan,
    GeekflareUrlToPdf,
)

try:
    __version__ = metadata.version(__package__)
except metadata.PackageNotFoundError:
    __version__ = ""

__all__ = [
    "GeekflareAPIWrapper",
    "GeekflareBrand",
    "GeekflareBrokenLinks",
    "GeekflareCrawl",
    "GeekflareDnsRecords",
    "GeekflareDnsSec",
    "GeekflareLighthouse",
    "GeekflareLoadTime",
    "GeekflareMap",
    "GeekflareMetaScrape",
    "GeekflareMixedContent",
    "GeekflareRedirectCheck",
    "GeekflareScrape",
    "GeekflareScrapeAsync",
    "GeekflareScrapeAsyncCancel",
    "GeekflareScrapeAsyncStatus",
    "GeekflareScreenshot",
    "GeekflareSearch",
    "GeekflareSiteStatus",
    "GeekflareTlsScan",
    "GeekflareUrlToPdf",
    "__version__",
]
