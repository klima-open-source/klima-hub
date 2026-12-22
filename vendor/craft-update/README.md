# craft-update, patched

`crates/update` of [storytold/craft-libs](https://github.com/storytold/craft-libs) at
`ff07ce1b4697b53ce5ec56d71ebdc6fda6dba7cf` (MIT OR Apache-2.0), without its tests.

The change: `App` has a `mac_team`, the Apple Developer team whose signature a macOS update must
carry. Upstream accepts only ArtCraft's team, so an app signed by anyone else can never update
itself on a Mac. The default is still ArtCraft's.

When the craft-libs revision in the root `Cargo.toml` moves, copy the crate again and make the same
change, or drop this folder and the `[patch]` if craft-libs has it by then.
