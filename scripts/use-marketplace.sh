#!/bin/zsh
# Replace a locally installed test build with the Marketplace copy, so updates
# come from the Marketplace again. Keeps the current colour and icon theme settings
# (VS Code can drop them while the theme is briefly uninstalled).
#   scripts/use-marketplace.sh material-ember-night
set -e
ROOT=${0:A:h:h}
NAME=${1:?usage: scripts/use-marketplace.sh <theme-folder>}
ID=$(python3 -c "import json,sys;p=json.load(open(sys.argv[1]));print(p['publisher']+'.'+p['name'])" "$ROOT/themes/$NAME/package.json")
CODE="/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code"
U="$HOME/Library/Application Support/Code/User/settings.json"

SAVED=$(python3 -c "import json,sys;s=json.load(open(sys.argv[1]));print(json.dumps({k:s[k] for k in ('workbench.colorTheme','workbench.iconTheme') if k in s}))" "$U")

"$CODE" --uninstall-extension "$ID" >/dev/null 2>&1 || true
"$CODE" --install-extension "$ID" 2>/dev/null | grep -i "install"

python3 - "$U" "$SAVED" <<'EOF'
import json, sys
p, saved = sys.argv[1], json.loads(sys.argv[2])
s = json.load(open(p)); s.update(saved); json.dump(s, open(p, "w"), indent=4)
EOF
python3 -c "
import json,os
for e in json.load(open(os.path.expanduser('~/.vscode/extensions/extensions.json'))):
    if e['identifier']['id'].lower()=='$ID'.lower(): print('now installed:', e['identifier']['id'], e['version'], 'from', e.get('metadata',{}).get('source'))"
echo "reload VS Code (Developer: Reload Window)"
