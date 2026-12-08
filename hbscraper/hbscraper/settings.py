BOT_NAME = "hbscraper"

SPIDER_MODULES = ["hbscraper.spiders"]
NEWSPIDER_MODULE = "hbscraper.spiders"

ADDONS = {}

ROBOTSTXT_OBEY = False

# Playwright (only used by requests with meta={"playwright": True})
DOWNLOAD_HANDLERS = {
    "http": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "https": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
}
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
PLAYWRIGHT_BROWSER_TYPE = "chromium"
PLAYWRIGHT_LAUNCH_OPTIONS = {"headless": True}

# Throttling
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 1
AUTOTHROTTLE_MAX_DELAY = 10
RETRY_TIMES = 3

# Middlewares
DOWNLOADER_MIDDLEWARES = {
    "scrapy.downloadermiddlewares.useragent.UserAgentMiddleware": None,
    "hbscraper.middlewares.RandomUserAgentMiddleware": 400,
    "hbscraper.middlewares.StatusLogMiddleware": 900,
}

# Pipelines
ITEM_PIPELINES = {
    "hbscraper.pipelines.CleanNamePipeline": 300,
    "hbscraper.pipelines.DedupePipeline": 400,
}

DOWNLOADER_MIDDLEWARE_RESPONSE_EXCEPTIONS = True
FEED_EXPORT_ENCODING = "utf-8"
FEED_MODE = "create"