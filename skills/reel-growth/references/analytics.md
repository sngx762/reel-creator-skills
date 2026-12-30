# Analytics and evidence

A fair comparison separates reach from conversion and controls the age of posts. Export or enter only authorized account Insights. No credentials, logins or scraping required.

CSV columns: id,platform,age_days,views,follows,format,hook,proof. Optional columns: reach, saves, shares, avg_watch_seconds, duration_seconds, caption, url. Use one consistent snapshot age (for example day 7; do not mix day 1 results with mature posts). Counts must be nonnegative integers, empty means unavailable. Use "yes", "no" or empty for proof; format and hook are user-defined labels.

Run `python3 scripts/audit.py insights.csv --min-age 7 --max-age 8`. It summarizes each platform by hook, format and proof. Median views indicate attention. Follows per 1,000 views = follows/views × 1000; calculate only when views > 0 and follows recorded. This is a proxy for follow conversion, not unique viewer conversion. If reach is present, separately calculate follows per 1,000 unique accounts reached and don't mix the denominators. Report the sample size for each metric. Compare reach, retention, saves and shares only if they were recorded consistently. A small sample does not establish a causal effect.

Example build-in-public series:
- Problem: learning a long PDF.
- Show a real local app using a synthetic document; make it clear if the voice backend is mocked.
- Show a working feature or verified test rather than pretending users or sales exist.
- CTA: follow next experiment testing the actual call and interruptions.

Creator's reported contrast: approximately 500k views and 133 follows on a comedy post (~0.27 per 1k) versus 370k views and 3k+ follows on a system breakdown (~8.1 per 1k). These are self-reported, approximate and not independently verified. A single comparison cannot establish a causal effect.
