#!/usr/bin/env python3
"""Build a Prism Launcher instance zip that installs and updates the pack with packwiz-installer.

The instance's Minecraft and loader versions come from modpack/pack.toml. On every launch, its
pre-launch command runs packwiz-installer-bootstrap against the published pack.toml.

Usage: build-prism-instance.py --pack-url URL [--pack-dir modpack] [--out dist/instance.zip]
"""

import argparse
import hashlib
import json
import tomllib
import urllib.request
import zipfile
from pathlib import Path

BOOTSTRAP_URL = (
    "https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/"
    "packwiz-installer-bootstrap.jar"
)
BOOTSTRAP_SHA256 = "a8fbb24dc604278e97f4688e82d3d91a318b98efc08d5dbfcbcbcab6443d116c"

# pack.toml [versions] key -> Prism component uid
LOADER_UIDS = {
    "neoforge": "net.neoforged",
    "forge": "net.minecraftforge",
    "fabric": "net.fabricmc.fabric-loader",
    "quilt": "org.quiltmc.quilt-loader",
}


def qsettings_quote(value: str) -> str:
    """Quote a string the way Qt's QSettings IniFormat reads it (Prism uses ConfigVersion 1.3)."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def download_bootstrap() -> bytes:
    req = urllib.request.Request(BOOTSTRAP_URL, headers={"User-Agent": "prism-instance-builder"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != BOOTSTRAP_SHA256:
        raise SystemExit(f"packwiz-installer-bootstrap.jar hash mismatch: got {digest}")
    return data


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack-url", required=True, help="Public URL of the pack's pack.toml")
    ap.add_argument("--pack-dir", default="modpack", type=Path)
    ap.add_argument("--out", default="dist/instance.zip", type=Path)
    args = ap.parse_args()

    pack = tomllib.loads((args.pack_dir / "pack.toml").read_text())
    name = pack["name"]
    versions = pack["versions"]

    components = [{"uid": "net.minecraft", "version": versions["minecraft"], "important": True}]
    loaders = [key for key in LOADER_UIDS if key in versions]
    if len(loaders) != 1:
        raise SystemExit(f"expected exactly one mod loader in pack.toml [versions], found {loaders}")
    components.append({"uid": LOADER_UIDS[loaders[0]], "version": versions[loaders[0]]})
    mmc_pack = {"components": components, "formatVersion": 1}

    pre_launch = f'"$INST_JAVA" -jar packwiz-installer-bootstrap.jar {args.pack_url}'
    instance_cfg = "\n".join(
        [
            "[General]",
            "ConfigVersion=1.3",
            "InstanceType=OneSix",
            f"name={qsettings_quote(name)}",
            "OverrideCommands=true",
            f"PreLaunchCommand={qsettings_quote(pre_launch)}",
            "",
        ]
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("instance.cfg", instance_cfg)
        zf.writestr("mmc-pack.json", json.dumps(mmc_pack, indent=4) + "\n")
        zf.writestr("minecraft/packwiz-installer-bootstrap.jar", download_bootstrap())

    print(f"Wrote {args.out} ({name}: Minecraft {versions['minecraft']}, {loaders[0]} {versions[loaders[0]]})")


if __name__ == "__main__":
    main()
