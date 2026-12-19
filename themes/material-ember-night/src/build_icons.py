#!/usr/bin/env python3
"""Build the bundled file-icon theme (icon-theme/).

Material Icon Theme (MIT, Material Extensions) supplies the icons; we swap in our
own Java icon, add folder-name mappings Material lacks, and keep their licence.

    python3 src/build_icons.py                      # re-apply our changes to icon-theme/
    python3 src/build_icons.py <material-icon-theme dir>   # resync from a Material release
        e.g. ~/.vscode/extensions/pkief.material-icon-theme-<version>
"""
import json
import shutil
import sys
from pathlib import Path

ICON_THEME_FILE = "material-ember-icons.json"
OVERRIDES = {            # Material icon id -> our svg in ../icons/
    "java": "java-cup.svg",
}

# Extra folder names -> existing Material folder icon (without the "-open" suffix)
FOLDER_NAMES = {
    "folder-global": ["knowledgebase", "knowledge-base", "knowledge_base", "knowledgebases", "kb"],
    "folder-api": ["rest", "rest-api", "rest_api", "restapi", "rest-base", "rest-client", "curl"],
    "folder-connection": ["mcp", "mcp-server", "mcp-servers", "mcp_server", "mcp_servers", "mcpserver", "mcp-client"],
    "folder-project": ["impl", "impls", "implementation", "implementations"],
    "folder-app": ["platform", "platforms"],
    "folder-secure": ["signin", "sign-in", "sign_in", "login", "signup", "sign-up"],
    "folder-admin": ["account", "accounts", "user", "users", "profile", "profiles"],
    "folder-test": ["api-test", "api-tests", "apitest", "apitests", "harness", "e2e-tests"],
    "folder-core": ["engine", "engines"],
    "folder-cloud-functions": ["cloud"],
    "folder-shared": ["share"],
    "folder-docs": ["decisions", "adr", "adrs", "changelog", "changelogs"],
    "folder-mock": ["mockcheck", "mocks-check"],
}


def apply_folder_names(manifest):
    defs = manifest["iconDefinitions"]
    n = 0
    for icon, names in FOLDER_NAMES.items():
        if icon not in defs or icon + "-open" not in defs:
            sys.exit(f"missing Material icon: {icon}")
        for name in names:
            manifest["folderNames"][name] = icon
            manifest["folderNamesExpanded"][name] = icon + "-open"
            n += 1
    return n


def reapply(out):
    path = out / ICON_THEME_FILE
    manifest = json.loads(path.read_text())
    n = apply_folder_names(manifest)
    path.write_text(json.dumps(manifest, separators=(",", ":")))
    print(f"applied {n} folder-name mappings to {path.name}")


def main():
    root = Path(__file__).resolve().parent.parent
    out = root / "icon-theme"
    if len(sys.argv) == 1:
        return reapply(out)
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1]).expanduser().resolve()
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
    apply_folder_names(manifest)
    (out / ICON_THEME_FILE).write_text(json.dumps(manifest, separators=(",", ":")))
    for lic in ("LICENSE.txt", "LICENSE", "LICENSE.md"):
        if (src / lic).exists():
            shutil.copy2(src / lic, out / "LICENSE-material-icon-theme.txt")
            break
    (out / "SOURCE.md").write_text(
        f"Icons from Material Icon Theme {version} by Material Extensions (MIT licence, "
        "see LICENSE-material-icon-theme.txt).\n"
        f"Replaced: {', '.join(f'{k} -> {v}' for k, v in OVERRIDES.items())}.\n"
        "Added folder-name mappings: see FOLDER_NAMES in src/build_icons.py.\n")
    print(f"icon theme built from Material Icon Theme {version}: {len(defs)} icons")


if __name__ == "__main__":
    main()
