#!/usr/bin/env bash
# Copies the layouts and mods into the Herdr desktop app's home and shows one.
# Usage: bash install.sh [neo-factory|ranger-factory]   (default: neo-factory)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
home="${HERDR_APP_HOME:-$HOME/.config/herdr-app}"
app="$(command -v herdr-app || echo "${LOCALAPPDATA:-}/Programs/herdr-app/herdr-app")"
show="${1:-neo-factory}"
mkdir -p "$home/layouts" "$home/mods"
for name in neo-factory ranger-factory; do
  cp "$here/layouts/$name.json" "$home/layouts/"
  rm -rf "$home/mods/$name"
  cp -r "$here/mods/$name" "$home/mods/"
  "$app" check "$home/mods/$name"
done
"$app" do layout.switch --name "$show"
