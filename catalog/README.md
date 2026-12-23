# Klima Hub catalog

The list of apps Klima Hub shows. The launcher compiles it in (`crates/core/build.rs` reads this
folder) and refreshes it at run time from
`https://raw.githubusercontent.com/klima-open-source/klima-hub/main/catalog/launcher-catalog.toml`.

The **Klima** tab lists Klima's own apps (repositories under `klima-open-source`). The **ArtCraft**
tab lists ArtCraft's Craft Apps, except the ones Klima has forked: Kligma replaces FigCraft,
so FigCraft is not listed. ArtCraft's apps install exactly as in ArtCraft Launcher, from their own
GitHub releases, checked against ArtCraft's signatures.

| File | What |
|---|---|
| `klima-apps.toml` | Klima's own apps: **edit this one** |
| `generate.py` | Builds `launcher-catalog.toml` from `klima-apps.toml` and ArtCraft's catalog, then signs it |
| `launcher-catalog.toml` | Generated: Klima's apps, then ArtCraft's apps that aren't forked |
| `launcher-catalog.toml.sig` | Ed25519 signature of the TOML, base64 |
| `launcher-app-icons/<id>-<sha256>.png` | Each app's 128 px icon, named by its SHA-256 |
| `artcraft-catalog-public-key.pem` | ArtCraft's public key: ArtCraft's catalog is checked against it before use |
| `sign.sh` | Signs `launcher-catalog.toml` with Klima's key |

## Updating

```sh
python3 catalog/generate.py
```

It downloads ArtCraft's catalog from getartcraft.com and checks its signature, asks GitHub (with
`gh`) which repositories in `klima-open-source` are forks, leaves out every ArtCraft app whose repo
is forked there or whose id a Klima app uses, copies the icons here, writes the catalog and signs it
with `~/.config/klima-hub/catalog-signing-key.pem` (or `KLIMA_HUB_SIGNING_KEY`). ArtCraft's
`[launcher]` section is dropped, so Klima Hub never offers ArtCraft Launcher as its own update.

Run it again when ArtCraft adds an app, when Klima forks one, or to refresh the release snapshots
(the launcher trusts them for 24 hours, then asks GitHub). Then rebuild.

## Adding a Klima app

1. Add an `[[apps]]` entry to `klima-apps.toml`. `repo` must be under `klima-open-source` for it to
   show on the Klima tab. The launcher installs from that repo's **releases**; their assets must be
   named `<id>-<version>-<os>-<arch>.<ext>`, as the Craft apps' release workflows name them.
2. Put its icon in `launcher-app-icons/` (PNG, at most 512 px) and set `icon_url` / `icon_sha256`
   (`shasum -a 256 icon.png`).
   When the app's code isn't public, so `repo` holds only its installers, add `source_private = true`:
   the launcher then shows no link to its source.
3. Run `python3 catalog/generate.py` and rebuild.

The private key is never committed. Whoever signs catalogs needs a copy of it (keep it in the
team's password manager). Losing it means generating a new pair, replacing the public key in
`crates/core/assets/launcher-catalog-public-key.pem` and shipping a new launcher build.
