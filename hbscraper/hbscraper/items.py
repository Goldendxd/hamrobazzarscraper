# items.py
import scrapy


class BikeItem(scrapy.Item):
    name = scrapy.Field()
    price = scrapy.Field()
    brand = scrapy.Field()
    category = scrapy.Field()
    id = scrapy.Field()