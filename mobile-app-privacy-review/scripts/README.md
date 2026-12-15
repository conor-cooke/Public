# scripts/

Reusable versions of the three tools used in this review. All are single-file Python,
with no app-specific data baked in. Run them against **your own** APKs and **your own**
session captures.

## Requirements

- Python 3.9+
- For the two APK tools: `pip install androguard` (tested with androguard 4.x)
- `parse_har.py` uses only the standard library.

## 1. `analyze_apk.py` — static manifest / permission / component extractor

Reads an APK's manifest (no decompiler engine needed) and prints a JSON summary:
identity, declared permissions, component counts, exported surface, and network posture.

```bash
python analyze_apk.py path/to/app.apk
python analyze_apk.py path/to/app.apk > app.json
```

A single "base" APK is sufficient. Treat any APK as untrusted input — keep it in its own
directory.

## 2. `permission_diff.py` — compare permissions across apps

Prints each app's permission count, the permissions common to all, and the permissions
unique to each.

```bash
python permission_diff.py appA.apk appB.apk appC.apk
```

Example use: compare two apps in the same category, or a social app against a shopping app,
to see which requests more and what each asks for uniquely.

## 3. `parse_har.py` — summarise a web-session capture

Given a HAR (or a HAR saved as `.json`/`.txt`) from **your own** logged-in session, prints
a per-host breakdown, candidate telemetry endpoints, and the **categories** of event and
**types** of field found in decodable payloads.

```bash
python parse_har.py path/to/your_capture.json
```

It prints **structure only** — hostnames, counts, and key names — and never values
(no cookies, tokens, IDs, or payload contents).

### ⚠️ Safety — read before capturing

A HAR of a logged-in session contains **session cookies and tokens** (effectively keys to
the account) and personal data from responses.

- **Never commit a HAR** (or any raw capture) to a repository.
- **Never share a raw HAR.**
- Consider **logging the session out** after capturing, to retire the captured token.

A suggested `.gitignore` for anyone reusing these scripts:

```
*.har
*.apk
*_capture.json
*_capture.txt
captures/
apks/
```

## How to read the output

- **Lots of inbound bytes on a content-delivery host** is normal (images/video).
- **A host that mostly receives uploads with little reply** is a likely telemetry / event-logging path.
- **Event-name categories** (e.g. playback lifecycle events) tell you *what kinds of behaviour* are being reported; **field-name keys** tell you *what dimensions* are attached. Neither reveals the underlying values.

## Limits

- `analyze_apk.py` reports **declared** capability, not runtime behaviour.
- `parse_har.py` can only show what a capture contains; if the export omitted response
  bodies (common with "copy as HAR"), response content will be absent.
- None of these defeat TLS certificate pinning — they analyse a manifest or an
  already-captured web session, not live native-app traffic.
