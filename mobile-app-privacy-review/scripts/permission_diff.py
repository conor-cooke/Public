#!/usr/bin/env python3
"""
permission_diff.py  -  Compare declared permissions across two or more APKs.

Prints, for each app, its permission count; then the permissions UNIQUE to each app
and the permissions COMMON to all of them. Useful for seeing how apps in the same or
different categories compare.

Usage:
    python permission_diff.py <app1.apk> <app2.apk> [<app3.apk> ...]

Example:
    python permission_diff.py social_a.apk social_b.apk shopping.apk

Requirements:
    pip install androguard
"""
import sys


def perms_for(apk_path: str) -> set:
    from androguard.core.apk import APK
    return set(APK(apk_path).get_permissions())


def short(p: str) -> str:
    # Show just the final segment for readability (e.g. android.permission.CAMERA -> CAMERA).
    return p.split(".")[-1]


def main():
    if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if any(h in sys.argv for h in ("-h", "--help")) else 1)

    apks = sys.argv[1:]
    sets = {path: perms_for(path) for path in apks}

    print("=== Permission counts ===")
    for path, s in sets.items():
        print(f"  {len(s):4d}  {path}")

    all_perms = set().union(*sets.values())
    common = set.intersection(*sets.values())

    print(f"\n=== Common to ALL {len(apks)} apps ({len(common)}) ===")
    for p in sorted(short(x) for x in common):
        print(f"  {p}")

    for path, s in sets.items():
        others = set().union(*(v for k, v in sets.items() if k != path))
        unique = s - others
        print(f"\n=== Only in {path} ({len(unique)}) ===")
        for p in sorted(short(x) for x in unique):
            print(f"  {p}")


if __name__ == "__main__":
    main()
