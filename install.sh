#!/usr/bin/env bash
# Copies the Neo Factory layout and mod into the Herdr desktop app's home and shows it.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
home="${HERDR_APP_HOME:-$HOME/.config/herdr-app}"
app="$(command -v herdr-app || echo "${LOCALAPPDATA:-}/Programs/herdr-app/herdr-app")"
mkdir -p "$home/layouts" "$home/mods"
cp "$here/layouts/neo-factory.json" "$home/layouts/"
rm -rf "$home/mods/neo-factory"
cp -r "$here/mods/neo-factory" "$home/mods/"
"$app" check "$home/mods/neo-factory"
"$app" do layout.switch --name neo-factory
