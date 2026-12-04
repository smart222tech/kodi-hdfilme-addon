#!/usr/bin/env python3
"""Build and validate the PVUL Kodi repository installer ZIP."""
from pathlib import Path
import argparse
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default="1.0.0")
    parser.add_argument("--output", default="dist")
    args = parser.parse_args()

    addon_xml = ROOT / "repository.pvul" / "addon.xml"
    feed_xml = ROOT / "addons.xml"
    for path in (addon_xml, feed_xml):
        ET.parse(path)

    root = ET.parse(feed_xml).getroot()
    ids = [node.attrib.get("id") for node in root.findall("addon")]
    expected = {"plugin.video.xship", "plugin.video.xstream"}
    if set(ids) != expected or len(ids) != len(expected):
        raise SystemExit(f"Unexpected curated feed entries: {ids}")

    # Keep the repository installer ZIP structure Kodi expects.
    out_dir = ROOT / args.output
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"repository.pvul-{args.version}.zip"
    with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(addon_xml, "repository.pvul/addon.xml")
    print(f"Built {out_file}")

if __name__ == "__main__":
    main()
