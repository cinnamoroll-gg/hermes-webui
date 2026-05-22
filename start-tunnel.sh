#!/bin/zsh
set -euo pipefail
TOKEN_FILE="$HOME/.hermes/secrets/services/hermes-webui/cloudflared-token"
exec /opt/homebrew/bin/cloudflared tunnel \
  --loglevel info \
  --no-autoupdate \
  run \
  --protocol http2 \
  --token-file "$TOKEN_FILE" \
  --url http://127.0.0.1:8787 \
  hermes-webui
