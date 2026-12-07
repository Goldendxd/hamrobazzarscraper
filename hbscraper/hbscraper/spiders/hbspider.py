import scrapy


class HbspiderSpider(scrapy.Spider):
    name = "hbspider"
    allowed_domains = ["hamrobazaar.com"]
    start_urls = ["https://hamrobazaar.com"]

    def parse(self, response):
        pass
