#!/usr/bin/env python3
import json, sys

def extract_xff(record):
    headers = record.get("headers", {})
    # Handle variations in header casing
    return headers.get("X-Forwarded-For") or headers.get("x-forwarded-for")

def main():
    for line in sys.stdin:
        try:
            entry = json.loads(line)
        except:
            continue

        xff = extract_xff(entry)
        if xff:
            print({
                "timestamp": entry.get("timestamp"),
                "real_client_ip": xff,
                "path": entry.get("path")
            })

if __name__ == "__main__":
    main()
