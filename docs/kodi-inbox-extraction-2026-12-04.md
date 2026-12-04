# Kodi inbox extraction — 2026-12-04

Source: four incoming messages from Stasya Klose on 2026-12-04:
- "Объединенный текст всех файлов"
- "Все в одном мне надо."
- "Я имею в виду информацию в каждом текстовом файле..."
- "Содержимое всех XML файлов"

This document records the newly extracted file contents and technical findings. The emails contain extracted text, not the original ZIP archives or a complete verified source checkout. Do not treat code fragments as production-ready.

## Confirmed repository metadata

### K.U.S AllInOne Repository

The extracted `addon.xml` entries for versions 3.7 and 3.8 both use the same add-on ID, `repository.kus.allinone`, and the same feed:

- Add-on ID: `repository.kus.allinone`
- Name: K.U.S AllInOne Repository
- Versions seen: 3.7 and 3.8
- Provider: K.U.S Team
- Kodi version range declared: min 19.0.0, max 22.0.0
- Add-ons index: `https://kodi-unlimited-support.de/repo/data/addons.xml.gz`
- SHA-256 file: `https://kodi-unlimited-support.de/repo/data/addons.xml.gz.sha256`
- Package directory: `https://kodi-unlimited-support.de/repo/data`
- Hash algorithm: SHA-256

Both versions point to the same live feed and are not separate repositories. This is a third-party repository, explicitly disclaimed as unrelated to the Kodi team. It is a candidate for further inspection only; it is NOT automatically added to PVUL.

## Video add-on metadata found

### FilmPalastEx

Extracted add-on descriptor:
- ID: `plugin.video.filmpalast.ex`
- Display name: `FilmPalastEx Kodi19+`
- Version: `0.5.0`
- Provider: `seizu`
- Python dependency: `xbmc.python 3.0.0`
- Required dependency: `script.module.resolveurl 5.1.149`
- Optional dependency: `script.module.web-pdb 1.6.2`
- Entry point: `default.py`
- Provides: `video`
- Platform: `all`
- German and English summaries are present.

This confirms the descriptor metadata only. The actual add-on package, source provenance, current host availability, dependency resolution and Kodi 22 runtime compatibility still need verification.

## Kodi advancedsettings profiles extracted

The emails contain several repeated XML profiles. The following distinct configurations were found; repeated copies are consolidated here.

Common network parameters in the profiles:
- `curlclienttimeout = 10`
- `curllowspeedtime = 20`
- `curlretries = 10`

### Legacy `filecache` profiles

| Label in extracted files | buffermode | memorysize value | readfactor | chunksize |
|---|---:|---:|---:|---:|
| 1 GB | 2 | 128 | 1000 | 131072 |
| 1.5 GB | 2 | 192 | 1000 | 131072 |
| 2 GB | 2 | 256 | 1000 | 131072 |

These are labels used by the source files, not verified guarantees of actual RAM consumption.

### `cache` profiles

| Label in extracted files | buffermode | memorysize value | readfactor |
|---|---:|---:|---:|
| 1 GB | 2 | 139460608 | 10 |
| 1.5 GB | 2 | 209190912 | 10 |
| 2 GB | 2 | 278921216 | 10 |

The XML uses different cache elements and different memorysize representations. Do not merge these values or apply a profile automatically. Kodi version, available device RAM, cache semantics and the exact XML structure must be checked first, especially for Fire TV devices.

## Python / framework contents

The extracted source includes:
- PyXBMCt framework package (`__init__`, addon window and skin imports), licensed GPL-3.0 in its header.
- Vendored urllib3 package code.
- A Kodi speed-test UI/add-on fragment that measures ping, download and upload using Speedtest endpoints.
- Paranoid Wizard descriptor: ID `plugin.program.paranoid-wizard`, version `3.0.8`, provider `Paranoid-Team`; it is a program/wizard add-on, not a video provider.
- FilmPalastEx descriptor described above.

### Security review flags

A vendored urllib3 fragment contains custom networking helpers that:
- request DNS-over-HTTPS from Cloudflare,
- construct a custom PoolManager with a resolved IP,
- use `CERT_NONE` as the default certificate setting,
- send requests with a custom User-Agent and Referer.

The speed-test fragment also submits test results to Speedtest's API when its share option is enabled.

These are review flags, not proof of malicious behavior. Do not copy this networking code into PVUL. Any reuse would require a focused security review, normal TLS certificate validation, dependency provenance checks and a clear reason to transmit diagnostics.

## Scope decisions for PVUL

PVUL remains deliberately limited to the three requested Kodi add-ons:
1. xVAULT
2. xShip
3. xStream

The new mail provides useful K.U.S feed metadata, FilmPalastEx metadata, wizard metadata, Python framework fragments and cache profiles. It does not by itself establish that K.U.S, FilmPalastEx or wizard tools should be included in PVUL. Keep them out of the install catalog until the live feed, package files, publisher provenance, dependencies, checksums and Kodi 22 compatibility have been independently verified.

The new messages did not contain the original ZIP binaries. Their extracted text is useful for inventory and review, but cannot replace inspection of the original archives or a clean source checkout.
