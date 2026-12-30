# Mobile App Privacy Review

An independent, self-directed review of what four popular Android apps **declare** they can access and, for one app, what its own web client was **observed** to transmit during normal use. The work follows the structure of the [OWASP Mobile Application Security Verification Standard (MASVS)](https://mas.owasp.org/) and its testing guide (MASTG).

The aim was to understand, factually, the gap between what apps are *built to be able to do* (their declared capability) and what they *actually do* during a session — and to practise the static- and dynamic-analysis workflow end to end.

> **Tone and intent.** This is a factual, point-in-time record. It states what was *declared* in each app package or *observed* in one captured session. It makes no claim about how any company processes, stores, or uses data, and makes no allegation of wrongdoing. Declaring a permission is not evidence of misuse.

![Mobile App Privacy Review infographic: declared permissions were about 76 for Instagram, 63 for TikTok, 32 for Pinterest and 17 for an unnamed shopping app, with a summary of what one Instagram web session sent](assets/infographic.png)

## Apps reviewed

| App | Platform | Version analysed | Analysis date |
|---|---|---|---|
| Instagram | Android | 453.0.0.57.79 | November 2026 |
| TikTok | Android | 47.0.3 | November 2026 |
| Pinterest | Android | 14.47.0 | December 2026 |
| A major shopping app | Android | *withheld* | November 2026 |

One app (the shopping app) is deliberately **not named** and is kept non-identifiable throughout this repository. The others are named, with their versions.

## Headline findings

1. **Declared permission footprints varied widely** — roughly **76** (Instagram), **63** (TikTok), **32** (Pinterest), and **17** (the shopping app).
2. **Counter to the common assumption, the photo/social app declared more permissions than the short-video app**, including several more sensitive categories.
3. **Both social apps ship vendor-family cross-app identifier mechanisms** (components designed to share device/account identifiers across that vendor's own family of apps). The shopping app shipped no such mechanism.
4. **A live capture of one app's own web session showed continuous, account-linked engagement telemetry** — chiefly video-playback events — uploaded in near-real-time to first-party endpoints.
5. **Network-security defaults differed**: one social app permitted cleartext (unencrypted) traffic, while the shopping app explicitly disabled it.
6. **A publicly documented 2025 "localhost" web-to-app tracking fingerprint was absent** from the Instagram build analysed, consistent with public reports that the technique was removed.

## Approach (summary)

- **Static analysis of all four apps** — parsed each Android package for its manifest, declared permissions, components and exported surface, network-security configuration, and searched the decompiled bytecode (dex) strings for specific patterns (cross-app identifier plumbing; a known historical tracking fingerprint).
- **Passive dynamic analysis of one app (Instagram), web client only** — captured the traffic of my *own* logged-in web session with browser developer tools, exported it, and analysed which first-party hosts received data, how much, and what *categories* of telemetry were sent.
- Framed throughout by **OWASP MASVS/MASTG**.

See [`PROCESS.md`](PROCESS.md) for the full, reproducible method.

## Comparison (by area)

| Area | Instagram | TikTok | Pinterest | Shopping app |
|---|---|---|---|---|
| Minimum Android version | 9 | 6 | 12+ | 12+ |
| Declared permissions | ~76 | ~63 | ~32 | ~17 |
| Sensitive permissions declared | call log, phone state/number, screen capture, screenshot/record detection, precise location, media-location, contacts, nearby Wi-Fi, mic, camera | overlay, precise + coarse location, media-location, Bluetooth scan/advertise, mic, camera | contacts, precise + coarse location, screen-capture detection, camera, media; NFC (declared, no code found) | precise + coarse location, mic, camera |
| Cross-app identity sharing | Yes (vendor family) | Yes (vendor family) | Own account provider only | None observed |
| Attribution / analytics | In-house | Third-party SDK present | Multiple third-party SDKs (AppsFlyer + Adjust) + Google stack | Advertising-ID / attribution present |
| Cleartext HTTP | Not explicitly set | Permitted (opted in) | Not explicitly set | Explicitly disabled |
| Exported components (approx.) | 32 act / 16 svc / 18 rcv / 18 prov | 30 act / 17 svc / 12 rcv / 6 prov | 5 act / 2 svc / 4 rcv / 1 prov | 2 act / 1 svc / 3 rcv / 0 prov |
| Screen-overlay permission | No | Yes | No | No |
| Telemetry observed live | Yes (web session) | Not captured | Not captured | Not captured |

Per-app detail is in [`findings/`](findings/).

## What I learned

- **Capability is not collection, and collection is not use.** A manifest shows what an app is *permitted* to do; a traffic capture can show what it *actually sends*; neither shows what a company *does* with the data afterwards. Each question needs different evidence.
- **A lean permission list does not mean little data is collected.** A shopping app needs far less device access than a social network, but its most valuable data — browsing, search, and purchase behaviour — is typically collected **server-side**, which never appears in a permission manifest. The shopping app's small footprint says little about its overall data practices.
- **Granular engagement telemetry is real and continuous.** The one live capture showed per-item playback metrics (watch duration, percent watched, loop count, audio state, navigation context) tied to the account.
- **There is a practical wall for native-app traffic analysis.** Modern apps pin TLS certificates (one also ships a custom native network stack), so capturing in-app payloads requires runtime instrumentation — which was deliberately **not** attempted here.

## Scope and limits

- **My own device and my own account only.** No other person's data was accessed.
- **Passive observation only.** No requests were modified, crafted, or replayed. No automated probing of production services.
- **No TLS certificate-pinning bypass**, no rooting, no emulator instrumentation. Live analysis was limited to one app's web client.
- **Point-in-time snapshot.** App versions and behaviours change; these findings describe specific builds observed in November and December 2026.
- **Static analysis shows declared capability, not actual use.** Where something was only declared (not observed in traffic), this is stated.

## Tools, and how I directed the work

- **androguard** (Python) — manifest, permission, component and network-config extraction.
- **strings / grep** — dex bytecode string extraction and pattern search.
- **Python** — custom scripts for the permission diff and for parsing the traffic capture.
- **Browser developer tools** — capturing the web session.
- **Web search** — fact-checking specific claims against public reporting.
- **An AI assistant (Claude)** — used as a pair-analyst: it wrote the scripts, ran the extraction, decoded the captured telemetry into categories, explained results, and drafted write-ups. I set the scope, supplied the app packages and the capture, decided what to investigate, and checked the reasoning (particularly the capability-vs-collection-vs-use distinction).

> **Note on tooling:** this project began with the **REA** reverse-engineering toolkit ([github.com/morluto/rea](https://github.com/morluto/rea)) as the starting point — it was installed and trialled first. It could not be used in the analysis environment because the external decompiler engines it orchestrates were unavailable, so the work was done with androguard and standard utilities instead. See [`PROCESS.md`](PROCESS.md).

## Acknowledgements

- **REA** — [github.com/morluto/rea](https://github.com/morluto/rea) — the reverse-engineering toolkit that started this project and was the first tool trialled.
- **[androguard](https://github.com/androguard/androguard)** — the library that did the static manifest/permission analysis.
- **[OWASP MASVS / MASTG](https://mas.owasp.org/)** — the methodology this review follows.

## Repository layout

```
mobile-app-privacy-review/
├── README.md              # this file
├── PROCESS.md             # full step-by-step method, reproducible
├── red-pill-speculation.md # SPECULATIVE thought experiment (clearly fenced off from the factual work)
├── assets/
│   ├── infographic.png    # visual summary of all four apps
│   ├── instagram.png      # one findings image per app
│   ├── tiktok.png
│   ├── pinterest.png
│   └── shopping-app.png
├── findings/
│   ├── instagram.md
│   ├── tiktok.md
│   ├── pinterest.md
│   └── shopping-app.md    # anonymised
└── scripts/
    ├── README.md
    ├── analyze_apk.py     # manifest / permission / component extractor
    ├── permission_diff.py # compare permissions across apps
    └── parse_har.py       # summarise a traffic capture by host + telemetry category
```

No app packages, traffic captures, or raw exports are included in this repository by design.

---

*This repository documents a personal learning project in mobile app security and privacy analysis. It is not affiliated with, endorsed by, or sponsored by any of the apps or companies referenced.*
