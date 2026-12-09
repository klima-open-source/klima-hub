#!/usr/bin/env python3
"""Build catalog/launcher-catalog.toml: Klima's own apps, then ArtCraft's apps that Klima has not forked.

1. Klima's apps come from catalog/klima-apps.toml (edit that file, not the generated one).
2. ArtCraft's catalog is downloaded from getartcraft.com and checked against ArtCraft's public key
   (catalog/artcraft-catalog-public-key.pem) before anything in it is used.
3. An ArtCraft app is left out when a repository in the Klima GitHub org is a fork of its repo, or
   when a Klima app has the same id (Kligma replaces FigCraft, for example).
4. ArtCraft's [launcher] section is dropped, so Klima Hub never offers ArtCraft Launcher as its own update.
   Its generated_at is kept: the launcher trusts the release snapshots for 24 hours after it.
5. Icons are copied into catalog/launcher-app-icons and launcher-nightly-icons (each checked against
   its SHA-256) and their URLs pointed at this repository.
6. The result is signed with catalog/sign.sh.

Needs: python3, openssl, and the GitHub CLI (`gh`) signed in, for the org's fork list.
Usage: python3 catalog/generate.py [--org klima-open-source] [--no-sign]
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
UPSTREAM = "https://getartcraft.com/launcher-catalog.toml"
BASE = "https://raw.githubusercontent.com/klima-open-source/klima-hub/main/catalog"
MAX_CATALOG = 1 << 20
MAX_ICON = 256 << 10


def fetch(url: str, limit: int) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "KlimaHub-catalog-generator"})
    with urllib.request.urlopen(req, timeout=60) as r:  # noqa: S310 (fixed https URLs)
        data = r.read(limit + 1)
    if len(data) > limit:
        sys.exit(f"error: {url} is larger than {limit} bytes")
    return data


def verify(data: bytes, signature_b64: bytes, key: pathlib.Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        msg, sig = pathlib.Path(tmp, "msg"), pathlib.Path(tmp, "sig")
        msg.write_bytes(data)
        sig.write_bytes(base64.b64decode(signature_b64.strip()))
        ok = subprocess.run(
            ["openssl", "pkeyutl", "-verify", "-rawin", "-pubin", "-inkey", str(key), "-in", str(msg), "-sigfile", str(sig)],
            capture_output=True,
        )
    if ok.returncode != 0:
        sys.exit("error: ArtCraft's catalog does not match ArtCraft's public key; nothing was changed")


def forked_parents(org: str) -> set[str]:
    out = subprocess.run(
        ["gh", "api", "--paginate", f"orgs/{org}/repos?type=forks&per_page=100", "--jq", ".[].full_name"],
        check=True, capture_output=True, text=True,
    ).stdout.split()
    parents = set()
    for full in out:
        parent = subprocess.run(
            ["gh", "api", f"repos/{full}", "--jq", ".parent.full_name // empty"], check=True, capture_output=True, text=True
        ).stdout.strip()
        if parent:
            parents.add(parent.lower())
    return parents


def split_apps(text: str) -> tuple[str, list[str]]:
    """The text before the first [[apps]] (header, [launcher]) and each app's block."""
    parts = re.split(r"(?m)^(?=\[\[apps\]\]\s*$)", text)
    return parts[0], [p for p in parts[1:] if p.strip()]


def field(block: str, name: str) -> str | None:
    m = re.search(rf'(?m)^{name} = "([^"]*)"', block)
    return m.group(1) if m else None


def localize_icon(block: str, kind: str, app_id: str) -> str:
    """Copy one icon (`icon` or `nightly_icon`) into this repo and point the block at it."""
    url, digest = field(block, f"{kind}_url"), field(block, f"{kind}_sha256")
    if not url or not digest:
        return block
    folder = "launcher-app-icons" if kind == "icon" else "launcher-nightly-icons"
    name = f"{app_id}-{digest}.png"
    target = HERE / folder / name
    if not (target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == digest):
        try:
            data = fetch(url, MAX_ICON)
        except OSError as e:
            if kind == "icon":
                sys.exit(f"error: couldn't download {url}: {e}")
            # A Pre-Release icon is optional: without it the launcher draws the normal icon.
            print(f"warning: {app_id}: no Pre-Release icon ({e}); leaving it out", file=sys.stderr)
            return re.sub(rf'(?m)^{kind}_(url|sha256) = "[^"]*"\n', "", block)
        if hashlib.sha256(data).hexdigest() != digest:
            sys.exit(f"error: {url} does not match its SHA-256 in ArtCraft's catalog")
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)
    return block.replace(f'{kind}_url = "{url}"', f'{kind}_url = "{BASE}/{folder}/{name}"')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--org", default="klima-open-source")
    ap.add_argument("--no-sign", action="store_true")
    args = ap.parse_args()

    upstream = fetch(UPSTREAM, MAX_CATALOG)
    verify(upstream, fetch(UPSTREAM + ".sig", 128), HERE / "artcraft-catalog-public-key.pem")
    upstream_header, artcraft = split_apps(upstream.decode("utf-8"))
    # When ArtCraft's release snapshots were taken: without it the launcher ignores them and asks
    # GitHub for every app (60 requests an hour without a token).
    stamp = re.search(r'(?m)^generated_at = "[^"]+"$', upstream_header)
    if not stamp:
        sys.exit("error: ArtCraft's catalog has no generated_at; its release snapshots would be ignored")

    _, klima = split_apps((HERE / "klima-apps.toml").read_text())
    klima_ids = {field(b, "id") for b in klima}
    forked = forked_parents(args.org)

    kept, skipped = [], []
    for block in artcraft:
        app_id, repo = field(block, "id"), (field(block, "repo") or "").lower()
        if not app_id or app_id in klima_ids or repo in forked:
            skipped.append(app_id)
            continue
        block = localize_icon(block, "icon", app_id)
        block = localize_icon(block, "nightly_icon", app_id)
        kept.append(block.rstrip("\n") + "\n")

    header = (
        "# Klima Hub catalog. GENERATED by catalog/generate.py: edit catalog/klima-apps.toml instead.\n"
        f"# Served at {BASE}/launcher-catalog.toml\n"
        "# Klima's own apps first, then ArtCraft's apps (from getartcraft.com, verified with ArtCraft's key)\n"
        "# except the ones Klima has forked.\n\n"
        f"{stamp.group(0)}\n\n"
    )
    body = "\n".join(b.rstrip("\n") + "\n" for b in klima) + "\n" + "\n".join(kept)
    out = (header + body).replace("\r\n", "\n")
    if len(out.encode()) > MAX_CATALOG:
        sys.exit("error: the combined catalog is larger than the launcher accepts (1 MiB)")
    (HERE / "launcher-catalog.toml").write_text(out)
    print(json.dumps({"klima": sorted(klima_ids), "artcraft": [field(b, "id") for b in kept], "left_out": skipped}, indent=1))

    if not args.no_sign:
        subprocess.run([str(HERE / "sign.sh")], check=True)


if __name__ == "__main__":
    main()
