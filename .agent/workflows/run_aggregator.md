---
description: Run the Alder Aggregator demo (Scrape + Server)
---

This workflow will run the scraper to fetch the latest data and then start the Hugo server to display the site.

1. Navigate to the scraper directory and run the data extraction script.
// turbo
2. python3 alder-aggregator/scraper/scrape.py

3. Navigate to the site directory and start the Hugo server.
// turbo
4. cd alder-aggregator/site && hugo server --bind=0.0.0.0
