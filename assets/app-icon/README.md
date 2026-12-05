# Klima Hub app icon

The app icon is the **Klima logo on the dark tile** ([`docs/brand/klima/klima-dark.svg`](../../docs/brand/klima/klima-dark.svg)).
Kligma uses the light tile, so the two stay apart in the Dock and taskbar. Every file in this
directory is rendered from it by `packaging/icons.sh` (needs `resvg`). File names keep the upstream
id (`artcraft-launcher`, `ai.storyteller.artcraft-launcher`) because packaging looks them up by it.

The Klima brand is not covered by the code licence: [`LICENSE.txt`](LICENSE.txt).

## Files

- `artcraft-launcher.svg`: a copy of `klima-dark.svg`; also the hicolor scalable icon.
- `artcraft-launcher-1024.png`: 1024 px render, with transparent margin for Apple's icon grid.
- `artcraft-launcher.icns`: macOS bundle icon.
- `artcraft-launcher.ico`: Windows icon, 16–256 px.
- `hicolor/<size>/apps/ai.storyteller.artcraft-launcher.png`: Linux icon theme sizes.
