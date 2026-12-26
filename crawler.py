"""Breadth-first web crawler with duplicate prevention and fair queue order."""

from collections import deque
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from bs4 import BeautifulSoup


def extract_links(soup, allowed_substring=None):
    """Extract valid http(s) links from a parsed HTML page."""
    links = []
    for tag in soup.find_all("a", href=True):
        url = tag["href"]
        if not url.startswith("http"):
            continue
        if url.endswith((".pdf", ".ps")):
            continue
        if allowed_substring and allowed_substring not in url:
            continue
        links.append(url)
    return links


def extract_text(soup):
    return soup.get_text(separator=" ", strip=True)


def crawl(seed_url, max_pages=10, allowed_substring=None):
    """
    BFS crawler.

    - Uses a set (`visited`) so each URL is crawled at most once.
    - Uses a FIFO deque (`queue`) so all links from one page do not starve
      links discovered earlier or later.
    """
    visited = set([seed_url])
    queue = deque([seed_url])
    crawled_urls = []
    crawled_texts = []

    while queue and len(crawled_urls) < max_pages:
        current_url = queue.popleft()

        try:
            with urlopen(current_url, timeout=10) as response:
                html = response.read()
            soup = BeautifulSoup(html, "html.parser")
        except (URLError, HTTPError) as exc:
            print(f"Failed to fetch {current_url}: {exc}")
            continue

        crawled_urls.append(current_url)
        crawled_texts.append(extract_text(soup))

        for url in extract_links(soup, allowed_substring):
            if url not in visited:
                visited.add(url)  # mark when enqueuing -> prevents duplicates
                queue.append(url)

    return crawled_urls, crawled_texts


if __name__ == "__main__":
    seed = "https://example.com"
    urls, texts = crawl(seed_url=seed, max_pages=5)
    print("Crawled URLs:")
    for u in urls:
        print(u)