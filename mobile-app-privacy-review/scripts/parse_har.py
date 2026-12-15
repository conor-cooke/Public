#!/usr/bin/env python3
"""
parse_har.py  -  Summarise a browser traffic capture (HAR) by host and telemetry category.

Given a HAR (or a HAR pasted/saved as .json/.txt) from YOUR OWN logged-in web session,
this prints:
  1. a per-host breakdown (request count, bytes received, bytes sent);
  2. candidate "telemetry" endpoints (hosts that mostly RECEIVE uploads with little reply);
  3. the CATEGORIES of event and the TYPES of field found in any decodable payloads.

By design it prints STRUCTURE ONLY -- hostnames, counts, event-name keys and field-name
keys -- and never the VALUES (no cookies, tokens, IDs, URLs with query strings, or payload
contents). This keeps its output safe to read and reason about.

Usage:
    python parse_har.py <capture.har|capture.json|capture.txt>

*** SAFETY ***
    A HAR of a logged-in session contains SESSION COOKIES AND TOKENS and personal data.
    - Never commit a HAR to a repository.
    - Never share a raw HAR.
    - Consider logging the session out afterwards to retire the captured token.
    This script intentionally does not reproduce those values, but the INPUT FILE is sensitive.
"""
import sys
import json
from urllib.parse import urlparse, unquote_plus
from collections import defaultdict, Counter

# Field-name keys that commonly appear in telemetry; shown as TYPES PRESENT, never values.
EVENT_NAME_KEYS = ("name", "event", "event_name", "module", "action")


def load(path: str) -> dict:
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # Some exports prefix a guard like "for(;;);" -- retry after the first newline.
        return json.loads(text.split("\n", 1)[-1])


def host_breakdown(entries):
    count = defaultdict(int)
    recv = defaultdict(int)
    sent = defaultdict(int)
    for e in entries:
        h = urlparse(e["request"]["url"]).netloc
        count[h] += 1
        c = e["response"].get("content", {})
        recv[h] += e["response"].get("bodySize", 0) or c.get("size", 0) or 0
        sent[h] += max(e["request"].get("bodySize", 0) or 0, 0)
    return count, recv, sent


def decode_payloads(entries):
    """Enumerate event-name categories and field-name keys. Names only, never values."""
    event_names = Counter()
    field_keys = Counter()

    def walk(o):
        if isinstance(o, dict):
            for k in EVENT_NAME_KEYS:
                v = o.get(k)
                if isinstance(v, str):
                    event_names[v] += 1
            # record the KEY NAMES present (structure), not their values
            for k, v in o.items():
                if not isinstance(v, (dict, list)):
                    field_keys[k] += 1
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for e in entries:
        for p in e["request"].get("postData", {}).get("params", []):
            raw = p.get("value", "")
            if not raw:
                continue
            for candidate in (raw, unquote_plus(raw)):
                try:
                    walk(json.loads(candidate))
                    break
                except Exception:
                    continue
    return event_names, field_keys


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if any(h in sys.argv for h in ("-h", "--help")) else 1)

    data = load(sys.argv[1])
    entries = data["log"]["entries"]
    count, recv, sent = host_breakdown(entries)

    print(f"=== Hosts contacted ({len(count)} hosts, {len(entries)} requests) ===")
    for h in sorted(count, key=lambda x: -count[x]):
        print(f"  {count[h]:4d} reqs | recv {recv[h]//1024:6d} KB | sent {sent[h]//1024:5d} KB | {h}")

    print("\n=== Candidate telemetry endpoints (upload-heavy, little/no reply) ===")
    found = False
    for h in sorted(count, key=lambda x: -sent[x]):
        if sent[h] > 0 and sent[h] >= recv[h]:
            print(f"  {h}  (sent {sent[h]//1024} KB, recv {recv[h]//1024} KB)")
            found = True
    if not found:
        print("  (none detected)")

    event_names, field_keys = decode_payloads(entries)
    print("\n=== Event-name categories found in payloads (name : count) ===")
    for n, c in event_names.most_common(40):
        print(f"  {c:4d}  {n}")
    if not event_names:
        print("  (no decodable event payloads -- response/request bodies may be absent)")

    print("\n=== Field-name keys present in payloads (TYPES, not values) ===")
    print("  " + ", ".join(k for k, _ in field_keys.most_common(60)) or "  (none)")


if __name__ == "__main__":
    main()
