# VS Code Themes

Colour themes for Visual Studio Code. Each folder in `themes/` is a separate extension with its own version number and changelog.

| Theme | Folder | Variants |
|---|---|---|
| [Material Ember Night](https://marketplace.visualstudio.com/items?itemName=ravi115ranjan.material-ember-night) | [`themes/material-ember-night`](themes/material-ember-night) | Coral, Teal, Blue, Green, Purple, Amber, plus Material Ember Icons |

![Material Ember Night](https://raw.githubusercontent.com/ravi115/vscode-themes/main/themes/material-ember-night/images/preview.png)

![Accent variants](https://raw.githubusercontent.com/ravi115/vscode-themes/main/themes/material-ember-night/images/variants.png)

## Layout

```
themes/<theme>/        one Marketplace extension
  package.json         name, version, the colour themes it contributes
  src/generate.py      palette and variants (writes themes/*.json)
  themes/*.json        generated colour themes (committed, so packaging needs no Python)
  src/build_icons.py   rebuilds icon-theme/ from an installed Material Icon Theme
  README.md            the Marketplace page
  CHANGELOG.md         per-release notes
scripts/
  install-local.sh     build a theme and install it into this Mac's VS Code (for testing)
  use-marketplace.sh   switch this Mac back to the published Marketplace copy
```

## Working on a theme

```sh
# edit themes/material-ember-night/src/generate.py, then:
scripts/install-local.sh material-ember-night      # regenerate, build, install locally
```

Reload VS Code (**Developer: Reload Window**) to see the change.

## Adding a new theme

1. Copy `themes/material-ember-night` to `themes/<new-theme>`.
2. Change `name`, `displayName`, `description` and `version` (start at `1.0.0`) in its `package.json`.
3. Change the palette and variants in `src/generate.py`.
4. Add a row to the table above.

## Releasing an update

1. Bump `version` in `themes/<theme>/package.json` and add an entry to `themes/<theme>/CHANGELOG.md`.
2. Test: `scripts/install-local.sh <theme>`, reload VS Code, check it.
3. Commit, then tag the release as `<theme>@v<version>`, for example `material-ember-night@v1.1.0`.
4. Package (`npx vsce package --out ../../dist/` in the theme folder) and publish to the Marketplace.
5. Once it is live: `scripts/use-marketplace.sh <theme>` swaps the local test build back to the Marketplace copy, so this Mac updates like every other user.
