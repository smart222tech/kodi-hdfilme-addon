# PVUL Kodi Repository

Curated Kodi repository index for exactly these video add-ons:

- **xVAULT** — provided by its official repository at `https://xvault.repowork.de/`
- **xShip** — package maintained by Michaz in `DroidIPTV/michaz`
- **xStream** — package maintained by Michaz in `DroidIPTV/michaz`

## Kodi compatibility

The repository descriptor is scoped to Kodi 22 (Piers), versions 21.9.9–22.9.0. The add-ons declare Python 3 dependencies. This metadata scope is not a claim that every add-on has been runtime-tested on every Kodi 22 device.

## Installation

1. Download `repository.pvul-1.0.0.zip` from the Releases section.
2. In Kodi, open **Add-ons → Install from ZIP file**.
3. Select the ZIP.
4. Open **Install from repository → PVUL Kodi Repository → Video add-ons**.
5. Install xVAULT, xShip or xStream separately.

## Distribution model

This repository does not repackage or modify third-party add-ons. xVAULT is supplied through its official xVAULT repository. xShip and xStream packages are fetched from the original Michaz repository. This preserves upstream package ownership and update paths.

The xVAULT project explicitly states that support is available only for installations from its official repository. Installing xVAULT via this index does not replace or override its official update channel.

## Sources

- xVAULT: https://github.com/mojomedia1812/xVAULT
- xVAULT official repository: https://xvault.repowork.de/
- xShip and xStream packages: https://github.com/DroidIPTV/michaz
- xStream project page: https://streamxstream.github.io/xStreamRepoWeb/

## Notes

- This repository index intentionally lists only xShip and xStream from the Michaz feed; the official xVAULT feed is included as a separate upstream source.
- Dependencies such as ResolveURL and Python modules are resolved by Kodi from configured repositories. Some dependencies may require an additional upstream repository.
- No XShim add-on is included.

## Research archive

The inventory of nine Kodi ZIP archives recovered from the user's device is documented in [Kodi archive inventory — 2026-12-04](docs/kodi-archive-inventory-2026-12-04.md). It records relevant upstream repository candidates and rejects an altered xVAULT installer containing an unrelated audio file. The inventory is research only; unverified repositories and wizard tools are not automatically included in the PVUL catalogue.
