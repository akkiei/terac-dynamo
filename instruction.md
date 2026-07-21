An Apache-style access log is at /app/access.log. Parse it and write a summary to /app/report.json.

The output must be a single JSON object with exactly these three keys:

- total_requests (int): the number of request lines in the log.
- unique_ips (int): the number of distinct client IP addresses, where the client IP is the first whitespace-separated field on each line.
- top_path (string): the request path that appears most often, taken from the path in each quoted request line (e.g. /index.html).

Success criteria:

1. /app/report.json exists and contains a single JSON object.
2. total_requests equals the total number of request lines in the log.
3. unique_ips equals the number of distinct client IP addresses.
4. top_path equals the most-frequently requested path.
