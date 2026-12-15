# Copies the layouts and mods into the Herdr desktop app's home and shows one.
# Usage: ./install.ps1 [neo-factory|ranger-factory]   (default: neo-factory)
param([string]$Show = "neo-factory")
$ErrorActionPreference = "Stop"
$appHome = if ($env:HERDR_APP_HOME) { $env:HERDR_APP_HOME } else { Join-Path $HOME ".config\herdr-app" }
New-Item -ItemType Directory -Force (Join-Path $appHome "layouts"), (Join-Path $appHome "mods") | Out-Null
foreach ($name in "neo-factory", "ranger-factory") {
  Copy-Item (Join-Path $PSScriptRoot "layouts\$name.json") (Join-Path $appHome "layouts") -Force
  $mod = Join-Path $appHome "mods\$name"
  if (Test-Path $mod) { Remove-Item $mod -Recurse -Force }
  Copy-Item (Join-Path $PSScriptRoot "mods\$name") (Join-Path $appHome "mods") -Recurse
  herdr-app check $mod
}
herdr-app do layout.switch --name $Show
