import re
import unicodedata
from scrapy.exceptions import DropItem

BAD_CATEGORIES = {"So", "Sk", "Cf", "Cs", "Co", "Cn"}


class CleanNamePipeline:
    def process_item(self, item, spider):
        name = item.get("name") or ""
        name = name.replace("\\n", " ").replace("\\r", " ").replace("\\t", " ")
        name = "".join(
            c for c in name
            if unicodedata.category(c) not in BAD_CATEGORIES and c not in "\ufe0f\u20e3"
        )
        name = re.sub(r"\s+", " ", name).strip()
        if not name:
            raise DropItem("empty name")
        item["name"] = name
        return item


class DedupePipeline:
    def __init__(self):
        self.seen = set()

    def process_item(self, item, spider):
        if item["id"] in self.seen:
            raise DropItem(f"duplicate {item['id']}")
        self.seen.add(item["id"])
        return item