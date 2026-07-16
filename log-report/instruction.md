# Access Log Report

The input file `/app/access.log` contains Apache-style access-log entries.

Analyze the input and write a JSON report to `/app/report.json`.

A valid entry is a single line that matches this exact format:

    <client_ip> <remote_ident> <remote_user> [<timestamp>] "<method> <path> <protocol>" <status_code> <response_size>

where:

- `<client_ip>` is any non-whitespace token.
- `<remote_ident>` is any non-whitespace token.
- `<remote_user>` is any non-whitespace token.
- `<timestamp>` is any string inside square brackets.
- `<method>` is one of: `GET`, `POST`, `PUT`, `DELETE`, `HEAD`, or `PATCH`.
- `<path>` is any non-whitespace token.
- `<protocol>` is `HTTP/` followed by a major version number and an optional
  minor version number (for example, `HTTP/1.1`).
- `<status_code>` is a three-digit HTTP status code.
- `<response_size>` is any non-whitespace token.

Ignore blank lines and lines that do not match this exact format.

## Success criteria

1. Create the output file at `/app/report.json`.

2. The output must be a valid JSON object containing exactly these three fields:
   - `total_requests`, as a JSON integer
   - `unique_ips`, as a JSON integer
   - `top_path`, as a JSON string

3. Set `total_requests` to the number of valid entries in `/app/access.log`.

4. Set `unique_ips` to the number of distinct client IP addresses among the
   valid entries.

5. Set `top_path` to the request path that occurs most frequently among the
   valid entries. If multiple paths have the same highest count, use the tied
   path that appears first in `/app/access.log`.
