# Notes
- **What broke:** (1) `min_years` read the *last* number, so "0-2 yrs" -> 2 and "1-3 years" -> 3 and those freshers vanished. (2) `normalize_city` looked up aliases case-sensitively, so "Bangalore" stayed "Bangalore". (3) `dedupe` keyed on raw company/title/city, so case differences and "Delhi" vs "New Delhi" duplicates survived.
- **Changed:** `min_years` uses the first number; alias lookup uses `.lower()`; `dedupe` key is stripped, lowercased and uses the normalized city (URL is not in the key, so `utm_` params can't matter).
- **Added:** `search()` in `feed.py`, `server.py` (stdlib `GET /jobs?city=&q=`, also `fresher_only=false`), `docs/index.html` (mobile page, reads `docs/feed.json` built from `search()`), `tests/test_search.py`.
- **Threw away:** a framework (Flask/FastAPI) for the API and a JS copy of the filtering rules; the page reads pre-built JSON instead.
- **Not done:** no deployment (no hosting access here) and no GitHub push; `docs/feed.json` must be regenerated if `jobs.json` changes.
