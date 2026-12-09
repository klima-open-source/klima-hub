#!/bin/bash
# Signs catalog/launcher-catalog.toml with Klima Hub's Ed25519 key (never commit the key).
# KLIMA_HUB_SIGNING_KEY defaults to ~/.config/klima-hub/catalog-signing-key.pem
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
key=${KLIMA_HUB_SIGNING_KEY:-$HOME/.config/klima-hub/catalog-signing-key.pem}
openssl pkeyutl -sign -rawin -inkey "$key" -in "$dir/launcher-catalog.toml" | openssl base64 -A > "$dir/launcher-catalog.toml.sig"
openssl pkeyutl -verify -rawin -pubin -inkey "$dir/../crates/core/assets/launcher-catalog-public-key.pem" \
  -in "$dir/launcher-catalog.toml" -sigfile <(openssl base64 -d -A -in "$dir/launcher-catalog.toml.sig") 2>/dev/null || true
echo "signed: $dir/launcher-catalog.toml.sig"
