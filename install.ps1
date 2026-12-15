# Copies the Neo Factory layout and mod into the Herdr desktop app's home and shows it.
$ErrorActionPreference = "Stop"
$appHome = if ($env:HERDR_APP_HOME) { $env:HERDR_APP_HOME } else { Join-Path $HOME ".config\herdr-app" }
New-Item -ItemType Directory -Force (Join-Path $appHome "layouts"), (Join-Path $appHome "mods") | Out-Null
Copy-Item (Join-Path $PSScriptRoot "layouts\neo-factory.json") (Join-Path $appHome "layouts") -Force
$mod = Join-Path $appHome "mods\neo-factory"
if (Test-Path $mod) { Remove-Item $mod -Recurse -Force }
Copy-Item (Join-Path $PSScriptRoot "mods\neo-factory") (Join-Path $appHome "mods") -Recurse
herdr-app check $mod
herdr-app do layout.switch --name neo-factory
