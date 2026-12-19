# VS Code Themes

Colour themes for Visual Studio Code. Each folder in `themes/` is a separate extension with its own version number and changelog.

| Theme | Folder | Variants |
|---|---|---|
| Ember Night | [`themes/ember-night`](themes/ember-night) | Coral, Teal, Blue, Green, Purple, Amber |

## Layout

```
themes/<theme>/        one Marketplace extension
  package.json         name, version, the colour themes it contributes
  src/generate.py      palette and variants (writes themes/*.json)
  themes/*.json        generated colour themes (committed, so packaging needs no Python)
  README.md            the Marketplace page
  CHANGELOG.md         per-release notes
scripts/
  install-local.sh     build a theme and install it into this Mac's VS Code
```

## Working on a theme

```sh
# edit themes/ember-night/src/generate.py, then:
scripts/install-local.sh ember-night      # regenerate, build, install locally
```

Reload VS Code (**Developer: Reload Window**) to see the change.

## Adding a new theme

1. Copy `themes/ember-night` to `themes/<new-theme>`.
2. Change `name`, `displayName`, `description` and `version` (start at `1.0.0`) in its `package.json`.
3. Change the palette and variants in `src/generate.py`.
4. Add a row to the table above.

## Releasing an update

1. Bump `version` in `themes/<theme>/package.json`.
2. Add an entry to `themes/<theme>/CHANGELOG.md`.
3. Commit, then tag the release as `<theme>@v<version>`, for example `ember-night@v1.1.0`.
