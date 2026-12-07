# Hamrobazaar Scraper

A starter Scrapy project for Hamrobazaar. The spider is currently a scaffold and
does not yet extract or save listings.

## Setup

From the repository root, create and activate a virtual environment, then install
the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

Run Scrapy commands from the `hbscraper` directory:

```powershell
Set-Location .\hbscraper
scrapy list
scrapy crawl hbspider
```

The spider implementation is in `hbscraper/spiders/hbspider.py`.
