Analyze the Apache access log located at '/app/access.log'.

Your task is to generate a JSON report and save it as:

'/app/report.json'

The JSON must contain exactly these fields:

1. 'total_requests' – total number of log entries.
2. 'unique_ips' – number of unique client IP addresses.
3. 'top_path' – the most frequently requested path.

Success criteria:

1. Read '/app/access.log'.
2. Generate '/app/report.json'.
3. The JSON contains the required fields with correct values.