<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/klima/klima-wordmark-white.svg">
    <img alt="Klima" src="docs/brand/klima/klima-wordmark.svg" width="220">
  </picture>
</p>

<p align="center">
  <img src="assets/app-icon/hicolor/256x256/apps/ai.storyteller.artcraft-launcher.png" width="128" height="128" alt="Klima Hub icon: the Klima logo on a dark tile">
</p>

<h1 align="center">Klima Hub</h1>

<p align="center">
  <b>One place to install, update and open Klima's open-source apps.</b><br>
  A native app in pure Rust: no Electron, no web view.
</p>

<p align="center">
  <img alt="100% Rust" src="https://img.shields.io/badge/100%25-Rust-b7410e?style=flat-square&logo=rust">
  <img alt="License: MIT OR Apache-2.0" src="https://img.shields.io/badge/license-MIT%20%2F%20Apache--2.0-3a3a3a?style=flat-square">
  <img alt="Status: early alpha" src="https://img.shields.io/badge/status-early%20alpha-d69e2e?style=flat-square">
</p>

Klima Hub is based on [ArtCraft Launcher](https://github.com/storytold/craft-launcher) by the
ArtCraft team. It is not an ArtCraft product and is not endorsed by the ArtCraft team.

## What it does

Klima Hub lists the apps in its catalog, shows which ones you have and which version, installs the
right build for your operating system and processor from each app's GitHub releases (checked
against the release's SHA-256 sums), and tells you when an update is out. It can sit in the menu
bar or system tray.

## Apps

| App | What | Source |
|---|---|---|
| **Kligma** | Interface design and prototyping (Klima's build of FigCraft) | [klima-open-source/figcraft](https://github.com/klima-open-source/figcraft) |
| **Klimundo** | Maps and KMZ editing | Private; installers in [klima-open-source/klimundo-releases](https://github.com/klima-open-source/klimundo-releases) |

The list lives in [`catalog/`](catalog/): a TOML file signed with Klima's Ed25519 key. To add an
app, follow [`catalog/README.md`](catalog/README.md).

## Build from source

You need a recent stable Rust (1.95 or newer). On Linux, install the windowing headers first
(Debian/Ubuntu: `sudo apt install libxkbcommon-dev libwayland-dev libx11-dev libxrandr-dev libxi-dev libgl1-mesa-dev`).

```sh
git clone https://github.com/klima-open-source/klima-hub
cd klima-hub
cargo run --release -p artcraft-launcher   # the desktop app
cargo xtask ci                             # fmt, clippy, tests and the wasm check
```

Crates, binaries and package ids keep their upstream names (`artcraft-launcher-*`,
`ai.storyteller.artcraft-launcher`) so that changes from upstream still merge. The data folder is
`~/Library/Application Support/Klima Hub` on macOS (`~/.local/share/klima-hub` on Linux), and the
log is `logs/artcraft-launcher.log` inside it.

To bring in upstream changes:

```sh
git fetch upstream && git merge upstream/main
```

## Brand

The Klima name and logo (`docs/brand/klima/`, `assets/app-icon/`) belong to Klima and are not
covered by the code licence: see [`docs/brand/LICENSE-brand.txt`](docs/brand/LICENSE-brand.txt).
The ArtCraft marks were removed from this fork, as their licence requires.

## License

The code is dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option,
like the upstream project. Third-party assets are listed in [`ATTRIBUTION.md`](ATTRIBUTION.md).
