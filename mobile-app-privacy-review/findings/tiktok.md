# Findings — TikTok (Android)

![TikTok findings: about 63 declared permissions, built-in cross-app identity components, unencrypted traffic allowed, and a third-party attribution SDK](../assets/tiktok.png)

- **Package:** `com.zhiliaoapp.musically`
- **Version analysed:** 47.0.3
- **Minimum / target Android:** 6 / recent (SDK 36)
- **Components (declared):** ~497 activities, ~86 services, ~51 receivers, ~11 content providers
- **Analysis:** static only (manifest + dex strings). No live traffic was captured for this app.

All statements below describe what was **declared** in the package. They do not describe how any data is processed or used.

---

## Device permissions

~**63** declared permissions — fewer than Instagram's ~76, and notably **without** call-log or phone-state access. The more notable declared permissions:

| Permission (category) | What it grants access to |
|---|---|
| System overlay (draw over other apps) | Display UI on top of other apps |
| Precise + coarse location | GPS-level and approximate location |
| Media location | GPS coordinates embedded in photos' EXIF data |
| Bluetooth scan / advertise / connect | Discover and advertise to nearby Bluetooth devices |
| Wi-Fi state / change | Read and change Wi-Fi connection state |
| Set wallpaper | Set the device wallpaper |
| Microphone, camera | Audio and video capture |
| Screenshot / screen-record detection | Be notified of screenshots/recordings |
| Advertising ID / ad attribution | Advertising identifier and ad-measurement APIs |

**What this kind of data could enable (in general).** Location, proximity (Bluetooth/Wi-Fi), and media-EXIF signals can, at scale and as a matter of general practice, support local features and also contribute to location/again device-graph inference. A screen-overlay permission is a powerful UI capability (legitimate uses exist) that the other three apps here did not request.

**What we don't know.** As with any manifest, these are declared capabilities only — not evidence that any is granted, accessed, or used.

---

## Cross-app identifiers

The package ships **vendor-family account/identity-sharing components** (providers for sharing account information and login tokens across the vendor's own family of apps), analogous in purpose to the mechanism seen in the other social app. A **third-party mobile-attribution SDK** is also present (install/engagement attribution handled by an external provider), and a social-login SDK from another platform is bundled.

**What this kind of data could enable (in general).** Family account/token sharing supports single-sign-on and state continuity across a vendor's apps; a third-party attribution SDK routes install/engagement signals to an external measurement provider — both standard in large consumer apps.

**What we don't know.** Presence of these components shows capability and integration, not what data actually flows, when, or to whom.

---

## Network security

- `usesCleartextTraffic` was set to **`true`** — the app **permits** unencrypted HTTP traffic (a custom network-security config, present, may narrow which domains this applies to).
- The app ships a **custom native network stack** rather than relying solely on standard platform libraries.

**What this kind of data could enable (in general).** Permitting cleartext is a weaker default than disallowing it; a custom native network stack is common in large apps for performance/control but also means standard traffic-interception tooling does not work against it without extra effort.

**What we don't know.** The network-security config contents were not decoded, so exactly which domains may use cleartext, and what pinning is enforced, is unconfirmed.

---

## Broader observations (static)

- **Low minimum Android version (6)** plus **multiple device-maker push integrations** (several handset vendors' push/service stacks) — consistent with reaching a very wide range of devices, including those without the standard Google services.
- **Exported surface** was moderate (~30 activities, ~17 services, ~12 receivers, ~6 providers), much of it deep-link URL handling.

---

## Historical check

Not applicable — the publicly documented 2025 "localhost" technique referenced in the Instagram findings was reported for a specific set of apps; this review did not test this app for it, and no live traffic was captured here.

**What we don't know.** With static analysis only and no traffic capture, nothing is established about this app's runtime data transmission. The findings here are strictly about declared capability.
