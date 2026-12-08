# Hamrobazaar Scraper

A Scrapy project that collects bike-related product listings from Hamrobazaar's
product search API. It cleans listing names and removes duplicate listings by ID.

## Requirements

- Python
- Scrapy 2.13 or newer (below 3.0)
- Scrapy-Playwright

## Setup

From the repository root, create and activate a virtual environment, then install
the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The project configures Scrapy-Playwright as a download handler. The current
spider uses the site's API directly and does not launch a browser. If you add
requests that use Playwright, install its Chromium browser after installing the
Python dependencies:

```powershell
python -m playwright install chromium
```

On macOS or Linux, activate the environment with:

```sh
source .venv/bin/activate
```

## Crawl

Run Scrapy commands from the project directory:

```powershell
Set-Location .\hbscraper
python -m scrapy list
python -m scrapy crawl hbspider -O listings.json
```

The crawl searches for "bike" listings and writes the results to
`hbscraper/listings.json`. The `-O` option overwrites that output file on each
run. Crawling depends on Hamrobazaar's API being available and may be affected
by changes to the site.

## Dataset

[`hbscraper/cleandata.json`](hbscraper/cleandata.json) is a cleaned sample dataset
containing 332 unique listings. Each listing has these fields:

| Field | Description |
| --- | --- |
| `name` | Cleaned listing title |
| `price` | Listing price |
| `brand` | Brand, when provided |
| `category` | Listing category |
| `id` | Listing identifier |

## Responsible use

Use the scraper considerately and follow Hamrobazaar's terms and applicable
rules. The project includes request delays and throttling; avoid increasing the
request rate unnecessarily.
