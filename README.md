# Neo Factory

A Herdr desktop app layout: your coding agents as Neo, the OutSystems mascot,
wearing a Santa hat in a snowy low-code factory at night. Click a Neo to focus
that agent; its terminals fill the bottom of the window.

![Neo Factory layout in Herdr](docs/screenshot.png)

| Agent status | What Neo does |
| --- | --- |
| working | walks back and forth; the conveyor gears turn |
| needs you | bounces, with a red "! <agent>" bubble |
| done | a wrapped gift with a green "✓ done" tag at his feet |
| idle | stands still beside a steaming mug of cocoa |

## Files

- `layouts/neo-factory.json`: four bands: the factory scene, a red rail
  (`space / tab`, "THE ASSEMBLY LINE"), the active tab's terminals (no pane headers),
  and a footer reusing Herdr's own `sheet-side` footer: the machines picker (left)
  and the settings cog (right), exactly as in the default layout.
- `mods/neo-factory/main.js`: draws the scene and the rail.
- `mods/neo-factory/neo.webp`: the official OutSystems Neo image, unchanged
  (source: https://www.outsystems.com/mascot). Neo is an OutSystems trademark;
  check their brand rules before sharing this layout publicly.
- `mods/neo-factory/*.svg`: Santa hat, gift, cocoa mug, steam, gear, factory, tree.

## Install

PowerShell: `./install.ps1` · Git Bash: `bash install.sh`

Both copy the layout and mod into `~/.config/herdr-app` (or `$HERDR_APP_HOME`),
check the mod and switch to it. Herdr must be open for the switch.
`Ctrl+Shift+L` cycles layouts; `herdr-app do layout.switch --name main` goes back.

## Create and share your own layout

Build your own Herdr layout and share it with the community on the gallery:
https://herdr.dev/gallery/#share

Popular layouts for inspiration:

1. [skillshare](https://herdr.dev/layouts/runkids/skillshare--herdr--skillshare/) by runkids

   ![skillshare layout](docs/skillshare.png)

2. [herdr-powertools](https://herdr.dev/layouts/stefanoginella/herdr-powertools/) by stefanoginella

   ![herdr-powertools layout](docs/herdr-powertools.png)
