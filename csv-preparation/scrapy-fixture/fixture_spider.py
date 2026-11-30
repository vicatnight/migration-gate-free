"""Original, fixture-only extraction; Scrapy's native CSV exporter writes rows."""
from urllib.parse import urlsplit
import scrapy


class FixtureSpider(scrapy.Spider):
    name = "migration_fixture"
    custom_settings = {
        "ROBOTSTXT_OBEY": True,
        "HTTPERROR_ALLOW_ALL": True,
        "REDIRECT_ENABLED": False,
        "METAREFRESH_ENABLED": False,
        "RETRY_ENABLED": False,
        "CONCURRENT_REQUESTS": 1,
        "DOWNLOAD_TIMEOUT": 10,
        "USER_AGENT": "Evenmorrow-Local-Fixture-Validation/1.0 (Scrapy)",
        "FEED_EXPORT_FIELDS": ["url", "observed_status", "meta_robots", "x_robots_tag", "canonical_url", "location"],
        "FEED_EXPORT_ENCODING": "utf-8",
        "LOG_LEVEL": "INFO",
        "CLOSESPIDER_PAGECOUNT": 20,
    }

    def __init__(self, base_url, *args, **kwargs):
        super().__init__(*args, **kwargs)
        p = urlsplit(base_url)
        if p.scheme != "http" or p.hostname != "127.0.0.1" or p.path not in ("", "/"):
            raise ValueError("Only the controlled loopback fixture is allowed")
        self.base_url = base_url.rstrip("/")
        self.allowed_origin = (p.scheme, p.netloc)

    async def start(self):
        yield scrapy.Request(self.base_url + "/", callback=self.parse)

    def parse(self, response):
        canonical = response.css('link[rel="canonical"]::attr(href)').get(default="")
        yield {
            "url": response.url,
            "observed_status": response.status,
            "meta_robots": response.css('meta[name="robots"]::attr(content)').get(default=""),
            "x_robots_tag": response.headers.get(b"X-Robots-Tag", b"").decode("utf-8"),
            "canonical_url": response.urljoin(canonical) if canonical else "",
            "location": response.headers.get(b"Location", b"").decode("utf-8"),
        }
        if urlsplit(response.url).path == "/":
            for href in response.css("a::attr(href)").getall():
                url = response.urljoin(href)
                parsed = urlsplit(url)
                if (parsed.scheme, parsed.netloc) != self.allowed_origin:
                    raise ValueError("Fixture attempted an off-origin request")
                yield scrapy.Request(url, callback=self.parse)
