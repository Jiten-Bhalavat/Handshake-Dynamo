# Access log summary report

An Apache-style access log is provided at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

Each log line looks like:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

## Output

Write a single JSON object to `/app/report.json` with exactly these keys:

- `total_requests` (integer): the number of request lines in the log (ignore blank lines).
- `unique_ips` (integer): the count of distinct client IP addresses (the first field of each line).
- `top_path` (string): the request path (the path in the `"METHOD /path HTTP/x.y"` request line) that appears most often. If several paths tie, any one of the most frequent is acceptable.

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of non-empty request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` is the most frequently requested path in the log.

You have 120 seconds to complete this task.
