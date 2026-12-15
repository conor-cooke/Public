# PROCESS

The full method, start to finish, so the review can be reproduced on your own apps, your own device, and your own accounts. Steps I could not confirm from records are marked **[confirm]**.

> **Legal and ethical note.** Everything here was done on my own device, with my own accounts, analysing apps I had legitimately installed, for personal research and education. Reverse-engineering apps may be restricted by their terms of service; analysing software on your own device for study/interoperability is treated differently in different jurisdictions. Nothing here involves accessing another person's data or interfering with any service. Do your own due diligence before repeating it.

---

## a. Getting the apps off the phone

1. Installed an **APK Extractor** app from the Play Store on my Android phone. (These read the list of installed apps and export a selected app's installed package to normal file storage.)
2. Selected the apps of interest and exported each one.
3. For each app, the extractor produced a **single base APK** (the split configuration files — per-density, per-language, per-ABI — were not included). A base APK is sufficient for manifest, permission, and bytecode-string analysis.
4. Transferred the exported APKs off the phone by uploading them to **personal cloud storage (Google Drive)**, then downloaded them on the computer and uploaded them into the analysis session. (A single base APK is tens of MB, well within normal limits; USB transfer or emailing them to yourself works equally well.)

**Tip:** the base APK is enough for this kind of review. You do not need the split bundle unless you specifically want per-architecture native libraries.

**Safety:** an exported APK is just the app binary — not sensitive in itself. The sensitive artefact comes later (the traffic capture).

## b. Loading them into the analysis session

1. Uploaded each APK into the analysis session.
2. First actions performed on each file:
   - Copied it into its own isolated working directory (treat any downloaded/extracted binary as untrusted input).
   - Confirmed it was a valid ZIP/APK and whether it was a **single base APK or a split bundle** (checked for a top-level `AndroidManifest.xml` and for any nested `.apk` entries).
   - Counted the `classes*.dex` bytecode files to gauge app size.

## c. Tooling setup — what was tried and what was used

- **Trialled first: the REA reverse-engineering toolkit** ([github.com/morluto/rea](https://github.com/morluto/rea)) — this was the project's starting point and the first tool installed. It is designed to drive heavyweight external engines (e.g. `apktool`, `jadx`, a native disassembler) rather than bundle them. In the analysis environment those engines could not be fetched (binary downloads from the relevant hosts were blocked), so the tool's decode commands could not run. A Java runtime was present, but the `apktool` archive it needed was unreachable. **It was therefore not used for the actual analysis.**
- **Used instead:**
  - **androguard** (Python library) — parses the manifest and resources directly, no external engine required. This did all the manifest/permission/component work.
  - **`strings` + `grep`** — extract and search ASCII strings from the dex bytecode.
  - **Python** — custom scripts for the permission diff and the traffic-capture parsing.

**Lesson:** for manifest/permission/component review you do not need a decompiler at all — a library-level parser is enough and avoids the heavyweight toolchain.

## d. Static analysis steps

Performed on all three apps:

1. **Manifest & identity** — package identifier, version, minimum/target Android versions, main entry component.
2. **Permission extraction** — the full list of declared permissions, separating the standard Android ones from any app-defined custom ones.
3. **Permission diff** — compared the permission sets across the three apps to see what each requested uniquely and what they shared. (See `scripts/permission_diff.py`.)
4. **Components & exported surface** — counted activities, services, receivers, and content providers, and identified which were **exported** (reachable by other apps on the device). Exported components are the app's inter-app attack/interaction surface.
5. **Network-security configuration** — read the `usesCleartextTraffic` flag and whether a custom network-security config was declared (this is where cleartext rules and any certificate-pinning trust anchors live).
6. **Dex string searches** — extracted strings from the bytecode and grepped for specific patterns:
   - cross-app identifier plumbing (vendor-family device/account identifier components);
   - the fingerprint of a **publicly documented 2025 "localhost" web-to-app tracking technique** (fixed local socket ports plus a first-party pixel cookie).
7. **Historical tracking check** — specifically searched the Instagram build for that localhost fingerprint. It was **not present** (the superficially matching strings traced to unrelated, legitimate functionality). This is consistent with public reporting that the technique had been removed.

**Tip:** `usesCleartextTraffic` and the presence/absence of a network-security config are quick, high-signal checks.

## e. Web-session capture (Instagram, web client only)

1. Logged into the app in a desktop browser.
2. Opened the browser's developer tools and selected the **Network** panel.
3. Enabled **Preserve log** so navigation did not clear the capture.
4. Used the app normally for roughly five minutes, varying actions (scroll, open content, play video, open messages, search) so different calls were exercised.
5. Exported the capture as a **HAR** file.

**Practical snag encountered (and the fix):** the "Save as HAR with content" export repeatedly produced **empty (0-byte) files** — most likely because a long-lived websocket / still-pending request was open at export time (download-handling browser extensions can also interfere). The workaround was **"Copy all as HAR"** (copies to clipboard) → paste into a text editor → save as a `.json`/`.txt` → upload. This method **omits response bodies**, which is why response *content* (e.g. the themes of the videos watched) could not be recovered — only the request side and the outbound telemetry.

> **Safety — important:** a HAR of a logged-in session contains **session cookies and tokens** (effectively keys to the account) and personal data from responses. **Never share a raw HAR**, never commit one to a repository, and consider logging the session out afterwards to retire the captured token. No HAR is included in this repo.

## f. Traffic-analysis steps

Performed with `scripts/parse_har.py`:

1. **Parsed** the capture as JSON and enumerated every request.
2. **Grouped by host** and tallied request counts and bytes sent/received per host, to separate first-party content-delivery (the bulk, inbound) from API calls and from outbound telemetry.
3. **Isolated the telemetry** — identified the first-party endpoint that received outbound uploads with little or no response (the "phone-home" path).
4. **Decoded the payloads** — the telemetry bodies were URL-encoded; decoded them and enumerated the **categories** of event and the **types** of field present, without recording any literal values.
5. Noted that, because response bodies were absent (see step e), **content/themes could not be reconstructed** — only the behavioural telemetry and the categories of API call.

## g. Fact-checking

Where a claim depended on current or external fact rather than the binary in front of me, I verified it with web searches rather than memory:

- a platform's current screenshot-notification behaviour (to correct an outdated assumption I had made); and
- the **publicly reported 2025 "localhost" web-to-app tracking case** affecting certain Android apps.

Both were checked against public reporting and the findings here were written to align with it. Sources:

- **Screenshot-notification behaviour** — Android Authority, *Does Instagram notify when you take a screenshot?*: <https://www.androidauthority.com/instagram-notify-screenshots-3134432/> (no notification for Stories, posts, or Reels; the exception is disappearing photos/videos in direct messages).
- **The 2025 "localhost" web-to-app tracking case** — the researchers' disclosure, *Covert Web-to-App Tracking via Localhost on Android* ("Local Mess"): <https://localmess.github.io/> ; and reporting that the technique was paused/removed after disclosure — The Register, 3 June 2025: <https://www.theregister.com/2025/06/03/meta_pauses_android_tracking_tech>.

## h. Where it stopped, and why

Capturing the **native apps'** live traffic (as opposed to the web client) would require defeating **TLS certificate pinning** — and in one app's case, a **custom native network stack** that standard interception tooling does not handle. Defeating pinning requires runtime instrumentation (a rooted or emulated device plus hooking), which is **runtime modification of the app**. That was **deliberately not attempted**: it was out of scope for a passive, observation-only review, and it is the point at which "observing" becomes "modifying". Dynamic analysis was therefore limited to one app's web client.

## i. How I directed the work vs. what the AI did

- **I (author):** defined the scope and the questions, supplied the app packages and the traffic capture, chose which apps and areas to examine, decided where to stop (no pinning bypass), and pressed on the interpretation — especially keeping the distinction between *declared capability*, *observed collection*, and *unknown use*.
- **The AI assistant (Claude):** wrote the extraction and parsing scripts, ran them, decoded the telemetry into categories, produced the comparison tables, ran the fact-checking searches, and drafted the write-ups — all under my direction and review.

## Time taken

Spread across several short sessions between early November and mid-December 2026. Hands-on analysis time was **approximately two hours in total** (not precisely tracked). The project is a point-in-time snapshot and is not being actively maintained unless re-run on newer builds.

---

### Reproducibility checklist

- [ ] Export the app(s) as base APKs from your own device
- [ ] `pip install androguard`
- [ ] `python scripts/analyze_apk.py <app.apk>` for each app
- [ ] `python scripts/permission_diff.py <app1.apk> <app2.apk> ...`
- [ ] Capture your own web session as a HAR (and keep it private)
- [ ] `python scripts/parse_har.py <capture.json>`
- [ ] Never commit APKs or HARs
