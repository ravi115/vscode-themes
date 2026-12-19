#!/usr/bin/env python3
"""Build the bundled file-icon theme from an installed Material Icon Theme.

Material Icon Theme (MIT, Material Extensions) supplies the icons; we swap in our
own Java icon and keep their licence next to the copy.

    python3 src/build_icons.py ~/.vscode/extensions/pkief.material-icon-theme-<version>

Run it again when you want to pick up a newer Material Icon Theme release.
"""
import json
import shutil
import sys
from pathlib import Path

ICON_THEME_FILE = "material-ember-icons.json"
OVERRIDES = {            # Material icon id -> our svg in ../icons/
    "java": "java-cup.svg",
}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1]).expanduser().resolve()
    root = Path(__file__).resolve().parent.parent
    out = root / "icon-theme"
    if out.exists():
        shutil.rmtree(out)
    (out / "icons").mkdir(parents=True)

    manifest = json.loads((src / "dist" / "material-icons.json").read_text())
    version = json.loads((src / "package.json").read_text())["version"]

    # drop entries a user's own settings may have added to their local copy
    defs = {k: v for k, v in manifest["iconDefinitions"].items() if not k.startswith("../")}
    used = set(defs)

    def clean(mapping):
        return {k: v for k, v in mapping.items() if v in used}

    for section in ("fileExtensions", "fileNames", "folderNames", "folderNamesExpanded",
                    "rootFolderNames", "rootFolderNamesExpanded", "languageIds"):
        if section in manifest:
            manifest[section] = clean(manifest[section])
    for variant in ("light", "highContrast"):
        for section, mapping in manifest.get(variant, {}).items():
            if isinstance(mapping, dict):
                manifest[variant][section] = clean(mapping)
    manifest.setdefault("fileExtensions", {})["java"] = "java"

    for name, d in defs.items():
        svg = Path(d["iconPath"]).name
        shutil.copy2(src / "icons" / svg, out / "icons" / svg)
        d["iconPath"] = f"./icons/{svg}"
    for icon_id, ours in OVERRIDES.items():
        shutil.copy2(root / "icons" / ours, out / "icons" / ours)
        defs[icon_id] = {"iconPath": f"./icons/{ours}"}

    manifest["iconDefinitions"] = defs
    (out / ICON_THEME_FILE).write_text(json.dumps(manifest, separators=(",", ":")))
    for lic in ("LICENSE.txt", "LICENSE", "LICENSE.md"):
        if (src / lic).exists():
            shutil.copy2(src / lic, out / "LICENSE-material-icon-theme.txt")
            break
    (out / "SOURCE.md").write_text(
        f"Icons from Material Icon Theme {version} by Material Extensions (MIT licence, "
        "see LICENSE-material-icon-theme.txt).\n"
        f"Replaced: {', '.join(f'{k} -> {v}' for k, v in OVERRIDES.items())}.\n")
    print(f"icon theme built from Material Icon Theme {version}: {len(defs)} icons")


if __name__ == "__main__":
    main()
