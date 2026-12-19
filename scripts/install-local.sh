#!/bin/zsh
# Build a theme and install it into this Mac's VS Code, without publishing.
#   scripts/install-local.sh ember-night
# Runs the theme's generator (if it has one), packs a .vsix into dist/, installs it.
set -e
ROOT=${0:A:h:h}
NAME=${1:?usage: scripts/install-local.sh <theme-folder>}
D=$ROOT/themes/$NAME
[[ -d $D ]] || { echo "no theme folder: $D"; exit 1; }

[[ -f $D/src/generate.py ]] && python3 "$D/src/generate.py"
for f in $D/themes/*.json; do python3 -c "import json,sys;json.load(open(sys.argv[1]))" "$f"; done

read ID PUB VER < <(python3 -c "import json,sys;p=json.load(open(sys.argv[1]));print(p['name'],p['publisher'],p['version'])" "$D/package.json")

B=$(mktemp -d); mkdir -p $B/extension
cp -R $D/package.json $D/themes $B/extension/
[[ -d $D/icon-theme ]] && cp -R $D/icon-theme $B/extension/
[[ -f $D/README.md ]] && cp $D/README.md $B/extension/
cat > $B/extension.vsixmanifest <<XML
<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="$ID" Version="$VER" Publisher="$PUB" />
    <DisplayName>$ID</DisplayName>
    <Description xml:space="preserve">Local build</Description>
    <Categories>Themes</Categories>
    <Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.70.0" /></Properties>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
  <Dependencies/>
  <Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" /></Assets>
</PackageManifest>
XML
echo '<?xml version="1.0" encoding="utf-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension=".json" ContentType="application/json"/><Default Extension=".md" ContentType="text/markdown"/><Default Extension=".svg" ContentType="image/svg+xml"/><Default Extension=".txt" ContentType="text/plain"/><Default Extension=".vsixmanifest" ContentType="text/xml"/></Types>' > "$B/[Content_Types].xml"

mkdir -p $ROOT/dist
OUT=$ROOT/dist/$ID-$VER-local.vsix
rm -f $OUT
(cd $B && zip -qr $OUT "[Content_Types].xml" extension.vsixmanifest extension)
rm -rf $B
"/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code" --install-extension $OUT --force 2>/dev/null
echo "installed $PUB.$ID $VER  (reload VS Code to see changes)"
