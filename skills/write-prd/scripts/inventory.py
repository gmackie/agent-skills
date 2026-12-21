"""Read Gmacko product declarations at one local Git revision without changing the checkout."""
import argparse
import json
import re
import subprocess
import sys


def inventory(repo, ref, product):
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args], text=True)

    commit = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip()

    def read(path):
        return json.loads(git("show", f"{commit}:{path}"))

    registry = read("registry/products.json")["products"]
    seen = set()
    rows = []
    for entry in registry:
        key = entry["id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", key) or key in seen:
            raise ValueError(f"Invalid or duplicate registry ID {key!r}")
        seen.add(key)
        if product and product != key:
            continue
        path = f"products/{key}/product.json"
        manifest = read(path)
        if manifest["id"] != key:
            raise ValueError(f"Manifest ID mismatch in {path}")
        rows.append({
            "id": key,
            "name": entry["displayName"],
            "summary": entry["summary"],
            "manifest": path,
            "declared": {k: v.get("status", "unknown") for k, v in manifest["interfaces"].items()},
        })
    if not rows:
        raise ValueError(f"No matching registry entry for {product or 'suite'} at {commit}")
    return {"commit": commit, "registry_count": len(registry), "products": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="Path within the mono checkout")
    parser.add_argument("--ref", default="forgejo/main", help="Local ref or commit. No fetch is performed.")
    parser.add_argument("--product", help="Exact registry ID, otherwise list every product")
    args = parser.parse_args()
    try:
        print(json.dumps(inventory(args.repo, args.ref, args.product), indent=2))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Cannot establish product inventory. {error}")
