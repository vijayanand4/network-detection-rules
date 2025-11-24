# Network Detection Rules & X-Forwarded-For Analysis
Author: Vijay Anand  
This repository contains scripts and detection rules related to identifying real client IPs behind CDNs, proxies, and load balancers.

Based on my Medium article:
https://medium.com/@vijay2486anand/unmasking-the-real-client-why-x-forwarded-for-is-essential-in-cdn-based-environments-e9d477e35d60

## Contents
- Python script to parse X-Forwarded-For headers from HTTP logs  
- Detection rule for suspicious/malformed XFF headers  
- Sample log data  
- Docs folder (add notes, diagrams, or resume)

## How to Run
python scripts/parse_xff.py examples/sample_http_logs.json

## Contact
LinkedIn: https://www.linkedin.com/in/vijay-anand  
Medium: https://medium.com/@vijay2486anand
