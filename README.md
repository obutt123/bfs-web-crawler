# BFS Web Crawler

Breadth-first web crawler in Python that avoids re-crawling visited pages and prevents link flooding.

## Features

- Prevents duplicate page visits using a `visited` set (marked on enqueue).
- Uses a FIFO `deque` so earlier pages are processed before deeply nested links.
- Configurable `max_pages` and optional domain/substring filter.
- Extracts page text and HTTP(S) links while skipping `.pdf` / `.ps` files.

## Run

```bash
pip install -r requirements.txt
python crawler.py