#!/usr/bin/env python3
"""
analyze_apk.py  -  Static manifest / permission / component extractor for an Android APK.

Reads an APK's manifest with androguard (no decompiler engine required) and prints a
JSON summary: identity, declared permissions, component counts, exported surface, and
network-security posture.

Usage:
    python analyze_apk.py <path/to/app.apk>
    python analyze_apk.py <path/to/app.apk> > app.json

Requirements:
    pip install androguard        # tested with androguard 4.x

Notes:
    - A single "base" APK is sufficient for this analysis.
    - This does NOT decompile code; it reads the manifest and resources only.
    - Treat any APK as untrusted input: keep it in its own directory.
"""
import sys
import json


def analyze(apk_path: str) -> dict:
    from androguard.core.apk import APK  # imported lazily so --help works without androguard

    a = APK(apk_path)
    out = {}
    out["package"] = a.get_package()
    out["version_name"] = a.get_androidversion_name()
    out["version_code"] = a.get_androidversion_code()
    out["min_sdk"] = a.get_min_sdk_version()
    out["target_sdk"] = a.get_target_sdk_version()
    out["main_activity"] = a.get_main_activity()

    perms = sorted(set(a.get_permissions()))
    out["permission_count"] = len(perms)
    out["permissions"] = perms
    try:
        out["declared_custom_permissions"] = sorted(a.get_declared_permissions())
    except Exception as e:
        out["declared_custom_permissions"] = f"error: {e}"

    for kind, fn in [
        ("activities", a.get_activities),
        ("services", a.get_services),
        ("receivers", a.get_receivers),
        ("providers", a.get_providers),
    ]:
        try:
            out[f"{kind}_count"] = len(fn())
        except Exception as e:
            out[f"{kind}_count"] = f"error: {e}"

    # Exported components = the app's inter-app surface.
    exported = {"activity": [], "service": [], "receiver": [], "provider": []}
    try:
        man = a.get_android_manifest_xml()
        ns = "{http://schemas.android.com/apk/res/android}"
        for tag in exported:
            for el in man.iter(tag):
                exp = el.get(ns + "exported")
                name = el.get(ns + "name")
                has_filter = el.find("intent-filter") is not None
                # Exported if explicitly true, or implicitly (has an intent-filter, not explicitly false).
                if exp == "true" or (exp is None and has_filter):
                    exported[tag].append(name)
        out["exported"] = {k: {"count": len(v), "names": v} for k, v in exported.items()}
    except Exception as e:
        out["exported"] = f"error: {e}"

    try:
        man = a.get_android_manifest_xml()
        ns = "{http://schemas.android.com/apk/res/android}"
        app_el = man.find("application")
        out["uses_cleartext_traffic"] = app_el.get(ns + "usesCleartextTraffic") if app_el is not None else None
        out["network_security_config"] = app_el.get(ns + "networkSecurityConfig") if app_el is not None else None
    except Exception as e:
        out["network_posture_error"] = str(e)

    return out


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if "-h" in sys.argv or "--help" in sys.argv else 1)
    print(json.dumps(analyze(sys.argv[1]), indent=2, default=str))


if __name__ == "__main__":
    main()
