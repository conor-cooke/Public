# Findings — Pinterest (Android)

![Pinterest findings: about 32 declared permissions, account sharing limited to its own account, and several third-party SDKs built in](../assets/pinterest.png)

- **Package:** `com.pinterest`
- **Version analysed:** 14.47.0
- **Minimum / target Android:** 12 / recent (SDK 36)
- **Components (declared):** ~37 activities, ~16 services, ~17 receivers, ~3 content providers
- **Analysis:** static (manifest + dex strings). A live web-session capture may be added separately.

All statements below describe what was **declared** in the package or **found** in its bytecode strings. They do not describe how any data is processed or used.

---

## Device permissions

~**32** declared permissions — a middleweight: roughly double a pure shopping app (~17), but well under the social apps reviewed (~76 and ~63). Notable declared permissions:

| Permission (category) | What it grants access to |
|---|---|
| Contacts + accounts | Read the address book and on-device accounts (friend-finding) |
| Precise + coarse location | GPS-level and approximate location |
| Camera | Photo capture (visual search, uploading pins) |
| Screen-capture detection | Be notified when the user screenshots |
| Media (images / video / storage) | Read photos and videos for uploads |
| NFC | Near-field communication (see note below) |
| Advertising ID / ad attribution / install referrer | Advertising identifier and ad-measurement APIs |

**Notable: a declared permission with no matching code.** The `NFC` permission is declared, but the bytecode contains **no references to `android.nfc` or `NfcAdapter`** — i.e. no NFC code was found. This is a clean example of the core caveat of static analysis: *a declared permission is a capability, not proof of use.* It may be vestigial, library-inherited, or reserved for a feature not present in this build.

**What this kind of data could enable (in general).** Contacts support friend discovery and social-graph building; location supports local discovery/shopping; camera supports visual search — all consistent with an image-discovery product.

**What we don't know.** As above, declared ≠ granted ≠ accessed ≠ used (the NFC case shows the gap directly).

---

## Third-party tracking footprint (from bytecode)

Unlike the in-house approach seen in one social app, Pinterest's build references **multiple third-party analytics/attribution SDKs**:

- **Two mobile-attribution SDKs** — AppsFlyer (heavily referenced) **and** Adjust.
- **Google ad/analytics stack** — DoubleClick, Google Ad Services, Firebase (incl. analytics).
- **Crash/error reporting** — Bugsnag and Sentry.

**What this kind of data could enable (in general).** Attribution SDKs route install/engagement signals to external measurement vendors; ad-stack and analytics SDKs support targeting and product analytics. Using several third parties spreads data across more external processors than an in-house-only approach.

**What we don't know.** Bytecode references show which SDKs are *integrated*, not what data each actually sends, when, or with what consent gating.

---

## Cross-app identifiers

Pinterest declares a custom `com.pinterest.account.Credentials` permission guarding an **exported `CredentialsContentProvider`** — an account/credentials-sharing channel. Crucially, this is **single-vendor** (Pinterest's own, permission-guarded), **not** the multi-app *identity graph* seen in the social apps that shared device/account identifiers across a whole family of apps. A third-party social-login SDK (LINE) is also bundled.

**What this kind of data could enable (in general).** A credentials provider lets approved components/callers read the signed-in account for single-sign-on and continuity — standard, and narrower than a cross-family device graph.

**What we don't know.** The provider's access rules were not exercised; presence is not evidence of sharing beyond its guarded scope.

---

## Network security

- `usesCleartextTraffic` was **not explicitly set** (secure default), and a **custom network-security configuration was present**.
- This is the same conservative posture as one social app reviewed, and stronger than the app that opted in to cleartext.

**What we don't know.** The config contents were not decoded, so exact cleartext/pinning rules are unconfirmed.

---

## Historical check

The build was searched for the publicly documented 2025 "localhost" web-to-app tracking fingerprint (fixed local socket ports + a first-party pixel cookie). **No such fingerprint was found.**

**What we don't know.** Absence of this specific pattern says nothing about other techniques or server-side behaviour.

---

## Where it slots in

On declared device access, Pinterest is a **middleweight** — more than a pure shopping app (contacts, screen-capture detection) but far short of the social giants (no call-log/phone/Bluetooth/overlay/screen-recording reach, secure network default). Its distinctive trait is a **heavier reliance on third-party attribution/analytics SDKs** than the in-house social app. As always, this is declared capability and integrated SDKs — not observed runtime collection.
