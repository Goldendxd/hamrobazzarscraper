import json
import scrapy
from hbscraper.items import BikeItem


class HbspiderSpider(scrapy.Spider):
    name = "hbspider"
    API = "https://hamrobazaar.com/api/products/search"

    PAYLOAD = json.loads("""
    {"pageNumber":1,"pageSize":27,"latitude":0,"longitude":0,"deviceId":"b3d02db3-e527-4ad0-9bb3-3ed6d6fd61ed","isHBSelect":false,"deviceSource":"web","searchParams":{"searchValue":"bike","searchBy":"","searchByDistance":0},"filterParams":{"condition":0,"priceFrom":0,"priceTo":0,"isPriceNegotiable":null,"category":"","categoryIds":"","brand":"","brandIds":"","advanceFilter":""}}
    """)

    HEADERS = {
        "Content-Type": "application/json",
        "Origin": "https://hamrobazaar.com",
        "Referer": "https://hamrobazaar.com/search/product?q=bike&Latitude=0&Longitude=0",
    }

    def make_request(self, page):
        body = dict(self.PAYLOAD, pageNumber=page)
        return scrapy.Request(
            self.API,
            method="POST",
            headers=self.HEADERS,
            body=json.dumps(body),
            callback=self.parse,
            cb_kwargs={"page": page},
        )

    async def start(self):
        yield self.make_request(1)

    def parse(self, response, page):
        res = response.json()
        for b in res["data"]:
            yield BikeItem(
                name=b.get("name"),
                price=b.get("price"),
                brand=b.get("brandName"),
                category=b.get("categoryName"),
                id=b.get("id"),
            )
        if page < res["meta"]["totalPages"]:
            yield self.make_request(page + 1)