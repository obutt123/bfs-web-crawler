# Design Notes

Two common issues in naive crawlers:

1. **Duplicate visits** — later pages can link back to already-crawled pages.
   - Fix: keep a `visited` set and check before enqueuing.
2. **Unfair queue order** — inserting all links from one huge page at the front
   can starve links from other pages.
   - Fix: use a FIFO queue (`collections.deque`) and append new links at the back.