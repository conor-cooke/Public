# Findings — Instagram (Android)

![Instagram findings: about 76 declared permissions, built-in cross-app identity components, and what one live web session sent](../assets/instagram.png)

- **Package:** `com.instagram.android`
- **Version analysed:** 453.0.0.57.79
- **Minimum / target Android:** 9 / recent (SDK 37)
- **Components (declared):** ~544 activities, ~100 services, ~63 receivers, ~25 content providers
- **Analysis:** static (manifest + dex strings) and passive dynamic (own web session)

All statements below describe what was **declared** in the package or **observed** in one captured session. They do not describe how the data is processed or used.

---

## Device permissions

~**76** declared permissions. Most are unremarkable for a camera-and-social app (camera, microphone, media access, notifications, biometrics for login, billing). The more sensitive declared permissions:

| Permission (category) | What it grants access to |
|---|---|
| Call log | Read the device call history |
| Phone state / phone number | Device/SIM state and the device's phone number(s) |
| Answer/place calls, manage own calls | Telephony actions (supports in-app calling) |
| Screen capture (media projection) | Capture/record the screen |
| Screenshot / screen-record detection | Be notified when the user screenshots or screen-records |
| Precise location | GPS-level location |
| Media location | Read GPS coordinates embedded in photos' EXIF data |
| Contacts | Read the device address book |
| Nearby Wi-Fi devices | Enumerate nearby Wi-Fi devices |
| Advertising ID / ad attribution | Advertising identifier and ad-measurement APIs |

**What this kind of data could enable (in general).** An organisation holding device-level signals like these at scale can, as a matter of general industry practice, support features (calling, location tagging, friend discovery, photo geodata) and also build richer user and device profiles for personalisation and ad measurement. Call-log and contact access specifically can, in principle, inform social-graph inference.

**What we don't know.** A declared permission only means the app *can request* it; it does not show whether the user granted it, whether the app accesses it at runtime, what is collected, or how it is used. Several of these map to opt-in features and may never fire for a given user.

---

## Cross-app identifiers

The package ships components associated with a **vendor-family identity mechanism** — a set of providers and receivers designed to mint and share **persistent device and account identifiers across that vendor's own family of apps** on the same device (e.g. a "unified" device identifier, a "family" device identifier, and family-app user-value providers). These are typically guarded by signature-level permissions, so only the vendor's own apps can read them.

**What this kind of data could enable (in general).** Shared cross-app identifiers let a vendor recognise that the same device/person is using several of its apps, which supports single-sign-on, account recovery, friend suggestions, and ad/measurement continuity across those apps — standard practice for large app families.

**What we don't know.** The presence of these components shows the *capability* for cross-app identity continuity, not what is actually shared, when, or to what end. The analysis did not observe these mechanisms operating.

---

## Network security

- `usesCleartextTraffic` was **not explicitly set**.
- A **custom network-security configuration was present** (a resource reference). This is where cleartext rules and any certificate-pinning trust anchors are defined.

**What this kind of data could enable (in general).** A network-security config is normally used to *restrict* trust (e.g. pin to specific certificates), which improves security but also makes third-party traffic inspection harder.

**What we don't know.** The config's contents were not decoded (reading them requires the resource-decompilation engine that was unavailable), so the exact cleartext/pinning rules are unconfirmed.

---

## Observed telemetry (web session only)

From a ~5-minute capture of my own logged-in **web** session:

- **Where data went:** eight first-party hosts, all belonging to the vendor's own infrastructure. No third-party ad/analytics hosts appeared in the web session. The large majority of volume was **inbound** content delivery (feed images/video).
- **Outbound telemetry:** one first-party **event-logging endpoint** received a series of **uploads** (on the order of tens of kilobytes over the session) with little or no response body — i.e. a dedicated "phone-home" path.
- **Telemetry categories observed:** almost entirely **video-playback lifecycle events** — by category, playback *start*, *pause*, *buffering start/finish*, and *exit*.
- **Field types carried (by type, not value):** an opaque media identifier; watch duration and percent-watched; loop count; an audio-on/off flag; a navigation-path field; a follow-state field; and per-session / tracking-token identifier fields that tie the events to the account.
- **API calls observed (by category):** save-content, share-sheet, direct-message thread and picker, and an ads-pool fetch for short-video content — identified from the calls' self-describing operation names, not their contents.

**What this kind of data could enable (in general).** Per-item engagement telemetry (how long each item is watched, whether it loops, whether audio is on, how it was reached) is the standard raw material for ranking/recommendation and for ad measurement: measure attention, then rank and monetise accordingly. The co-occurrence of playback telemetry and an ads-pool fetch in the same session is consistent with that general model.

**What we don't know.** This capture shows that identity-linked engagement telemetry was **transmitted**; it does not show how it is stored, aggregated, retained, or used. Response bodies were not captured, so the *content* of what was watched could not be recovered. This is the **web** client only — the native app can attach far more (e.g. the device-permission signals above) to the same kind of events, and that was not observed.

---

## Historical check

The build was searched for the fingerprint of a **publicly documented 2025 "localhost" web-to-app tracking technique** (native apps listening on fixed local socket ports to receive a first-party pixel cookie from web pages, linking web browsing to the app's account). **The fingerprint was not present** in this build — strings that superficially matched traced to unrelated, legitimate functionality (in-app payments naming; real-time-communication audio). This is **consistent with public reports that the technique was removed** after disclosure.

**What we don't know.** Absence of this specific fingerprint in a later build does not establish anything about other builds, other techniques, or server-side behaviour. It simply means this particular, publicly-reported pattern was not found here.
