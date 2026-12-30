# Findings — A major shopping app (Android)

![Findings for an unnamed major shopping app: about 17 declared permissions, no cross-app identity components found, and unencrypted traffic blocked](../assets/shopping-app.png)

This app is **intentionally anonymised**. Its name, package identifier, publisher, version, and any brand-pointing strings, permission names, libraries, class names, or domains have been removed and are described only in generic terms. It is referred to only as *"a major shopping app"*.

- **Category:** mainstream e-commerce / shopping
- **Minimum Android version:** recent (Android 12+)
- **Components (declared):** ~11 activities, ~10 services, ~5 receivers, ~6 content providers — a small, lean component set
- **Analysis:** static only (manifest + dex strings). No live traffic was captured for this app.

All statements below describe what was **declared** in the package. They do not describe how any data is processed or used.

---

## Device permissions

~**17** declared permissions — far fewer than either social app reviewed (~76 and ~63). The set is mostly what a shopping app would be expected to use:

| Permission (category) | What it grants access to |
|---|---|
| Precise + coarse location | GPS-level and approximate location |
| Camera | Photo/scanning capture (e.g. codes / visual search) |
| Microphone | Audio capture |
| Biometric / fingerprint | Biometric login |
| Notifications | Post notifications (e.g. order/shipping updates) |
| Network / Wi-Fi state | Read connectivity state |
| Advertising ID / ad attribution / install referrer | Advertising identifier, ad-measurement, and install-source attribution |

It also declares **one app-internal, non-exported broadcast-receiver permission**, which is standard Android boilerplate and grants no external access.

Two declared permissions are worth noting only because they are less obviously necessary for shopping:
- **Precise location** (the fine-grained variant, not just approximate); and
- **Microphone** — the specific feature behind it was not determined from static analysis.

**What this kind of data could enable (in general).** Location can support delivery tracking, local availability, and store-finding; camera supports code/visual scanning; advertising-ID and attribution permissions support measuring which ads or links led to installs and purchases — all standard for commerce apps.

**What we don't know.** These are declared capabilities only. Whether location or microphone are ever granted, accessed, or used, and for what, cannot be determined from the manifest.

---

## Cross-app identifiers

**None observed.** The package did **not** ship any vendor-family cross-app device/account identifier mechanism of the kind seen in both social apps. It does carry an **advertising identifier / attribution** capability (common across the industry), but no components designed to share persistent identifiers across a family of the publisher's own apps were found.

**What this kind of data could enable (in general).** An advertising identifier and attribution SDK support ad measurement and install attribution; without a cross-app family mechanism, there was no evidence of the device-graph-style identity sharing seen in the social apps.

**What we don't know.** Absence in the manifest/strings is not proof of absence in behaviour; it means no such mechanism was found by static analysis.

---

## Network security

- `usesCleartextTraffic` was **`false`** — the app **explicitly disallows** unencrypted HTTP. This is the **strongest** network-security default of the four apps reviewed.
- No custom network-security configuration was needed to achieve this.
- **Minimal exported surface:** only ~2 activities were exported (the main entry point and a deep-link return handler), ~1 service (a standard third-party sign-in revocation endpoint), and a few standard receivers (push / messaging / profile-install). **No content providers were exported.** This is a notably small inter-app attack surface.

**What this kind of data could enable (in general).** Disallowing cleartext and exporting almost nothing reduces both eavesdropping risk and inter-app attack surface — a conservative, security-positive posture.

**What we don't know.** A strong device-side posture says nothing about server-side data handling (see below).

---

## Observed telemetry

**None captured.** No live session was recorded for this app; this review was static only. No statement is made about what it transmits at runtime.

---

## Important context: where a shopping app's data really lives

A lean permission footprint should **not** be read as "collects little data". For a commerce app, the most valuable data is **behavioural** — what a user browses, searches, adds to a basket, abandons, and buys, plus purchase intent and history. That data is generated and held **server-side**, through normal use of the service, and **does not appear in a permission manifest at all**.

**What this kind of data could enable (in general).** Behavioural and transaction data at scale is the core asset of e-commerce platforms — it supports recommendations, merchandising, pricing, marketing attribution, and audience building, as standard industry practice.

**What we don't know.** This review only examined the app package on the device. It did **not** examine server-side collection or processing, and makes no claim about it. On **device-level intrusiveness alone**, this app was comfortably the least demanding of the four; that is a narrow, specific conclusion and not a judgement about the app's overall data practices.
