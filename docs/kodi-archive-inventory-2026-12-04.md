# Kodi archive inventory — 2026-12-04

Source: Gmail message **„Информация о репозиториях и аддонах Kodi“**, received 2026-12-04. The message contains a textual inventory of 9 ZIP archives (about 15.55 MB compressed / 19.93 MB unpacked). No original ZIP attachments were present in the message, so this is an inventory of reported metadata, not a binary/security audit.

## Findings relevant to PVUL

| Item | Reported identity | Relevance | Decision |
|---|---|---|---|
| `repository.xvault` 1.0.2 ORIG | Official xVAULT repository installer | Directly relevant to xVAULT | Prefer the current official feed at https://xvault.repowork.de/; do not use the old archive as a replacement without checking its current manifest. |
| `repository.xvault` 1.0.2 modified | Same ID/version as ORIG, but includes an unrelated 3,087,455-byte M4A audio file | Untrusted modified duplicate | Reject. Use neither as a PVUL package source. |
| `repository.michaz` 5.0 | Marked “NUR XSHIP” | Relevant to xShip | Candidate upstream installer; compare its manifest/feed with the current Michaz feed before changing distribution. |
| `repository.hsk.crew.repo` | HSK Crew repository, described as related to xStream | Relevant to xStream | Candidate upstream repository; inspect its actual feed and package versions before adding. |
| `repository.kus.allinone` 3.8 | KUS All-in-One repository | Broad third-party repository | Not added to PVUL: the report does not include its feed URLs, package index, or a verified list of relevant add-ons. |
| `repository.kus.allinone` 3.7 Cumination variant | Same repository ID as 3.8 | Older/alternate variant | Not added; duplicate identity and unclear update lineage. |

## Other archives found

- `plugin.video.filmpalast.ex-kodi19-`: standalone video add-on reported as Kodi 19+ / Python 3, with English and German localization. Compatibility with Kodi 22 and current upstream status are unverified.
- `Paranoid-Wizard-2.1`: build installer / maintenance wizard for xStream, Vavoo and xShip. Includes advancedsettings presets for Kodi Nexus, Omega and Piers (Kodi 22), plus backup, restore, maintenance and skin tools. Not a video add-on and not part of the three-add-on PVUL scope.
- `plugin.program.gok20-wizard`: build/maintenance wizard with backup, restore, account-related integrations, APK/build/theme lists and UI resources. Not part of PVUL video add-ons.
- `plugin.program.legacy.stube.omega-wizard`: structurally similar to gok20-wizard, reported as targeting Kodi 21 Omega. Not part of PVUL video add-ons.

## Duplicate and integrity observations

- The two KUS archives share the same add-on ID but have different versions (3.8 and 3.7); they should not be treated as two independent repositories.
- The two xVAULT 1.0.2 ZIPs share the same add-on ID/version and identical reported `addon.xml` and icon. The modified ZIP contains an unrelated M4A file and is roughly ten times larger. Reject the modified archive.
- Wizard packages are utilities/build installers, not sources of video add-on packages by themselves.
- The report lists archive contents and sizes but does not provide repository `info` URLs, checksums, signing information, or the actual ZIP bytes. No repository endpoint has been inferred or added from filenames alone.

## PVUL policy after this inventory

PVUL remains focused on exactly **xVAULT, xShip and xStream**. This report is retained as research/reference material. It does not automatically add KUS All-in-One, Cumination, FilmPalast, Vavoo, wizard tools, or any other add-ons to the public PVUL catalogue.

Before adopting an additional upstream repository, verify its `addon.xml`, repository feed URL, `addons.xml`, package URLs, checksums, dependencies, Kodi 22 compatibility, update ownership and publisher provenance. Prefer each add-on's official publisher repository and update path.
