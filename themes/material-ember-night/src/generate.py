#!/usr/bin/env python3
"""Generate every Material Ember Night variant into ../themes/.

One Material-based palette is shared by all variants. Each variant only picks the
accent colour used for the top (title) bar, bottom (status) bar and small accents.
To add a variant, add one line to VARIANTS and run ../build.sh.
"""
import json
from pathlib import Path

# name -> accent colour (bars use black text, so keep accents light/bright)
VARIANTS = {
    "Coral":  "#ff6b6b",
    "Teal":   "#80cbc4",
    "Blue":   "#82aaff",
    "Green":  "#c3e88d",
    "Purple": "#c792ea",
    "Amber":  "#ffcb6b",
}

# ---- Material palette -------------------------------------------------------
BG       = "#263238"   # editor
CHROME   = "#1e272c"   # side bar, activity bar, tabs, panel
WIDGET   = "#1e272c"
BORDER   = "#2a373e"
HOVER    = "#2a373e"
SELECT   = "#314549"
FG       = "#eeffff"
UI_FG    = "#b0bec5"
MUTED    = "#607a86"
COMMENT  = "#546e7a"
INK      = "#000000"   # text on the coloured bars

RED, PINK, ORANGE, YELLOW = "#ff5370", "#f07178", "#f78c6c", "#ffcb6b"
GREEN, CYAN, BLUE, PURPLE, SLATE = "#c3e88d", "#89ddff", "#82aaff", "#c792ea", "#b2ccd6"


def shade(hex_color, factor):
    """Darken (factor < 1) a #rrggbb colour."""
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return "#{:02x}{:02x}{:02x}".format(*(max(0, min(255, round(v * factor))) for v in (r, g, b)))


def ui_colors(accent):
    a_dim = shade(accent, 0.85)
    return {
        "focusBorder": accent + "80",
        "foreground": UI_FG,
        "disabledForeground": MUTED,
        "descriptionForeground": MUTED,
        "errorForeground": RED,
        "icon.foreground": UI_FG,
        "widget.shadow": "#00000060",
        "selection.background": accent + "40",
        "textLink.foreground": BLUE,
        "textLink.activeForeground": CYAN,
        "textCodeBlock.background": CHROME,
        "textBlockQuote.background": CHROME,
        "textBlockQuote.border": accent,
        "textPreformat.foreground": YELLOW,

        # editor
        "editor.background": BG,
        "editor.foreground": FG,
        "editorCursor.foreground": "#ffcc00",
        "editor.lineHighlightBackground": "#00000040",
        "editor.lineHighlightBorder": "#00000000",
        "editor.selectionBackground": "#546e7a66",
        "editor.inactiveSelectionBackground": "#546e7a33",
        "editor.selectionHighlightBackground": "#546e7a40",
        "editor.wordHighlightBackground": "#82aaff26",
        "editor.wordHighlightStrongBackground": "#c3e88d26",
        "editor.findMatchBackground": YELLOW + "55",
        "editor.findMatchHighlightBackground": YELLOW + "26",
        "editor.findRangeHighlightBackground": "#546e7a33",
        "editor.rangeHighlightBackground": "#546e7a33",
        "editor.hoverHighlightBackground": "#546e7a40",
        "editorLineNumber.foreground": "#4c606a",
        "editorLineNumber.activeForeground": accent,
        "editorIndentGuide.background1": "#37474f80",
        "editorIndentGuide.activeBackground1": accent + "70",
        "editorWhitespace.foreground": "#37474f",
        "editorRuler.foreground": "#37474f",
        "editorBracketMatch.background": "#00000000",
        "editorBracketMatch.border": accent + "aa",
        "editorBracketHighlight.foreground1": YELLOW,
        "editorBracketHighlight.foreground2": PURPLE,
        "editorBracketHighlight.foreground3": BLUE,
        "editorBracketHighlight.foreground4": CYAN,
        "editorBracketHighlight.foreground5": ORANGE,
        "editorBracketHighlight.foreground6": GREEN,
        "editorBracketHighlight.unexpectedBracket.foreground": RED,
        "editorError.foreground": RED,
        "editorWarning.foreground": YELLOW,
        "editorInfo.foreground": BLUE,
        "editorHint.foreground": CYAN,
        "editorGutter.background": BG,
        "editorGutter.addedBackground": GREEN,
        "editorGutter.modifiedBackground": BLUE,
        "editorGutter.deletedBackground": RED,
        "editorCodeLens.foreground": MUTED,
        "editorInlayHint.foreground": MUTED,
        "editorInlayHint.background": "#00000030",
        "editorGhostText.foreground": MUTED,
        "editorLink.activeForeground": BLUE,
        "editorOverviewRuler.border": "#00000000",
        "editorOverviewRuler.errorForeground": RED,
        "editorOverviewRuler.warningForeground": YELLOW,
        "editorOverviewRuler.findMatchForeground": YELLOW + "99",
        "editorStickyScroll.background": BG,
        "editorStickyScrollHover.background": HOVER,

        # widgets
        "editorWidget.background": WIDGET,
        "editorWidget.border": BORDER,
        "editorSuggestWidget.background": WIDGET,
        "editorSuggestWidget.border": BORDER,
        "editorSuggestWidget.selectedBackground": SELECT,
        "editorSuggestWidget.highlightForeground": accent,
        "editorSuggestWidget.focusHighlightForeground": accent,
        "editorHoverWidget.background": WIDGET,
        "editorHoverWidget.border": BORDER,
        "peekView.border": accent,
        "peekViewEditor.background": "#1b2327",
        "peekViewResult.background": WIDGET,
        "peekViewTitle.background": WIDGET,
        "peekViewEditor.matchHighlightBackground": YELLOW + "44",
        "peekViewResult.matchHighlightBackground": YELLOW + "44",
        "peekViewResult.selectionBackground": SELECT,
        "diffEditor.insertedTextBackground": GREEN + "22",
        "diffEditor.removedTextBackground": RED + "22",
        "diffEditor.insertedLineBackground": GREEN + "12",
        "diffEditor.removedLineBackground": RED + "12",

        # TOP: title bar (variant colour)
        "titleBar.activeBackground": accent,
        "titleBar.activeForeground": INK,
        "titleBar.inactiveBackground": a_dim,
        "titleBar.inactiveForeground": "#1a1a1a",
        "titleBar.border": accent,
        "commandCenter.background": "#00000022",
        "commandCenter.foreground": INK,
        "commandCenter.border": "#00000033",
        "commandCenter.activeBackground": "#00000033",
        "commandCenter.activeForeground": INK,

        # BOTTOM: status bar (variant colour)
        "statusBar.background": accent,
        "statusBar.foreground": INK,
        "statusBar.border": accent,
        "statusBar.noFolderBackground": accent,
        "statusBar.noFolderForeground": INK,
        "statusBar.debuggingBackground": ORANGE,
        "statusBar.debuggingForeground": INK,
        "statusBarItem.hoverBackground": "#00000026",
        "statusBarItem.activeBackground": "#00000040",
        "statusBarItem.remoteBackground": shade(accent, 0.8),
        "statusBarItem.remoteForeground": INK,
        "statusBarItem.prominentBackground": shade(accent, 0.8),
        "statusBarItem.prominentForeground": INK,
        "statusBarItem.errorBackground": "#a8231c",
        "statusBarItem.errorForeground": "#ffffff",
        "statusBarItem.warningBackground": YELLOW,
        "statusBarItem.warningForeground": INK,

        # SIDES: dark
        "activityBar.background": CHROME,
        "activityBar.foreground": FG,
        "activityBar.inactiveForeground": MUTED,
        "activityBar.border": "#00000000",
        "activityBar.activeBorder": accent,
        "activityBarBadge.background": accent,
        "activityBarBadge.foreground": INK,
        "activityBarTop.foreground": FG,
        "activityBarTop.inactiveForeground": MUTED,
        "activityBarTop.activeBorder": accent,
        "sideBar.background": CHROME,
        "sideBar.foreground": UI_FG,
        "sideBar.border": BORDER,
        "sideBarTitle.foreground": FG,
        "sideBarSectionHeader.background": CHROME,
        "sideBarSectionHeader.foreground": FG,
        "sideBarSectionHeader.border": BORDER,
        "sideBarStickyScroll.background": CHROME,

        "list.activeSelectionBackground": SELECT,
        "list.activeSelectionForeground": "#ffffff",
        "list.inactiveSelectionBackground": HOVER,
        "list.inactiveSelectionForeground": FG,
        "list.hoverBackground": HOVER,
        "list.focusBackground": SELECT,
        "list.focusOutline": accent + "66",
        "list.highlightForeground": accent,
        "list.errorForeground": RED,
        "list.warningForeground": YELLOW,
        "tree.indentGuidesStroke": "#37474f",

        # tabs
        "editorGroupHeader.tabsBackground": CHROME,
        "editorGroupHeader.tabsBorder": "#00000000",
        "editorGroup.border": BORDER,
        "tab.activeBackground": BG,
        "tab.activeForeground": "#ffffff",
        "tab.activeBorder": accent,
        "tab.activeBorderTop": "#00000000",
        "tab.inactiveBackground": CHROME,
        "tab.inactiveForeground": MUTED,
        "tab.hoverBackground": HOVER,
        "tab.border": "#00000000",
        "tab.unfocusedActiveBorder": accent + "55",
        "tab.modifiedBorder": YELLOW,
        "breadcrumb.foreground": MUTED,
        "breadcrumb.focusForeground": FG,
        "breadcrumb.activeSelectionForeground": accent,
        "breadcrumbPicker.background": WIDGET,

        # panel / terminal
        "panel.background": CHROME,
        "panel.border": BORDER,
        "panelTitle.activeForeground": FG,
        "panelTitle.inactiveForeground": MUTED,
        "panelTitle.activeBorder": accent,
        "terminal.background": CHROME,
        "terminal.foreground": FG,
        "terminalCursor.foreground": "#ffcc00",
        "terminal.selectionBackground": "#546e7a66",
        "terminal.ansiBlack": "#263238", "terminal.ansiBrightBlack": "#546e7a",
        "terminal.ansiRed": PINK,        "terminal.ansiBrightRed": RED,
        "terminal.ansiGreen": GREEN,     "terminal.ansiBrightGreen": "#d5f2a8",
        "terminal.ansiYellow": YELLOW,   "terminal.ansiBrightYellow": "#ffe08f",
        "terminal.ansiBlue": BLUE,       "terminal.ansiBrightBlue": "#a8c4ff",
        "terminal.ansiMagenta": PURPLE,  "terminal.ansiBrightMagenta": "#ddb8f5",
        "terminal.ansiCyan": CYAN,       "terminal.ansiBrightCyan": "#b4ecff",
        "terminal.ansiWhite": UI_FG,     "terminal.ansiBrightWhite": "#ffffff",

        # inputs / buttons
        "input.background": HOVER,
        "input.foreground": FG,
        "input.border": "#00000000",
        "input.placeholderForeground": MUTED,
        "inputOption.activeBorder": accent,
        "inputOption.activeBackground": accent + "33",
        "inputValidation.errorBackground": "#3a1d22",
        "inputValidation.errorBorder": RED,
        "inputValidation.warningBackground": "#3a3120",
        "inputValidation.warningBorder": YELLOW,
        "dropdown.background": WIDGET,
        "dropdown.border": BORDER,
        "dropdown.foreground": FG,
        "checkbox.background": HOVER,
        "checkbox.border": BORDER,
        "button.background": accent,
        "button.foreground": INK,
        "button.hoverBackground": a_dim,
        "button.secondaryBackground": HOVER,
        "button.secondaryForeground": FG,
        "button.secondaryHoverBackground": SELECT,
        "badge.background": accent,
        "badge.foreground": INK,
        "progressBar.background": accent,
        "scrollbar.shadow": "#00000000",
        "scrollbarSlider.background": "#546e7a40",
        "scrollbarSlider.hoverBackground": "#546e7a80",
        "scrollbarSlider.activeBackground": accent + "80",

        # pickers, menus, notifications
        "quickInput.background": WIDGET,
        "quickInputList.focusBackground": SELECT,
        "quickInputTitle.background": WIDGET,
        "pickerGroup.foreground": accent,
        "pickerGroup.border": BORDER,
        "keybindingLabel.background": HOVER,
        "keybindingLabel.foreground": FG,
        "keybindingLabel.border": BORDER,
        "keybindingLabel.bottomBorder": BORDER,
        "menu.background": WIDGET,
        "menu.foreground": UI_FG,
        "menu.selectionBackground": SELECT,
        "menu.separatorBackground": BORDER,
        "menu.border": BORDER,
        "notifications.background": WIDGET,
        "notifications.border": BORDER,
        "notificationCenterHeader.background": WIDGET,
        "notificationsErrorIcon.foreground": RED,
        "notificationsWarningIcon.foreground": YELLOW,
        "notificationsInfoIcon.foreground": BLUE,

        "gitDecoration.addedResourceForeground": GREEN,
        "gitDecoration.modifiedResourceForeground": YELLOW,
        "gitDecoration.deletedResourceForeground": RED,
        "gitDecoration.untrackedResourceForeground": CYAN,
        "gitDecoration.ignoredResourceForeground": COMMENT,
        "gitDecoration.conflictingResourceForeground": ORANGE,
        "gitDecoration.renamedResourceForeground": PURPLE,

        "minimap.selectionHighlight": SELECT,
        "minimap.findMatchHighlight": YELLOW + "88",
        "minimapGutter.addedBackground": GREEN,
        "minimapGutter.modifiedBackground": BLUE,
        "minimapGutter.deletedBackground": RED,
        "debugToolBar.background": WIDGET,
        "editor.stackFrameHighlightBackground": YELLOW + "22",
        "editor.focusedStackFrameHighlightBackground": GREEN + "22",
        "welcomePage.tileBackground": WIDGET,
        "settings.headerForeground": FG,
        "settings.modifiedItemIndicator": accent,
        "notebook.cellBorderColor": BORDER,
        "notebook.focusedCellBorder": accent + "88",
        "notebook.cellEditorBackground": CHROME,
        "charts.foreground": UI_FG,
        "charts.red": RED, "charts.blue": BLUE, "charts.yellow": YELLOW,
        "charts.orange": ORANGE, "charts.green": GREEN, "charts.purple": PURPLE,
    }


def rule(name, scope, fg=None, style=None):
    s = {}
    if fg: s["foreground"] = fg
    if style is not None: s["fontStyle"] = style
    return {"name": name, "scope": scope, "settings": s}


# Material syntax colours
TOKEN_COLORS = [
    rule("Comments", ["comment", "punctuation.definition.comment"], COMMENT, "italic"),
    rule("Variables", ["variable", "variable.other", "meta.definition.variable", "string constant.other.placeholder"], FG),
    rule("Keywords, storage", ["keyword", "storage.type", "storage.modifier"], PURPLE),
    rule("Control flow, declarations", ["keyword.control", "storage.type"], None, "italic"),
    rule("Operators, punctuation", ["keyword.operator", "punctuation", "meta.brace", "punctuation.separator",
                                     "punctuation.terminator", "punctuation.accessor", "meta.tag",
                                     "punctuation.definition.tag"], CYAN),
    rule("Word operators", ["keyword.operator.new", "keyword.operator.expression", "keyword.operator.instanceof",
                            "keyword.operator.word", "keyword.operator.logical.python"], PURPLE),
    rule("Tags", ["entity.name.tag", "meta.tag.sgml"], PINK),
    rule("Functions", ["entity.name.function", "meta.function-call", "variable.function", "support.function",
                       "keyword.other.special-method"], BLUE),
    rule("Links, other variables", ["support.other.variable", "string.other.link"], PINK),
    rule("Numbers, constants, parameters", ["constant.numeric", "constant.language", "support.constant",
                                            "constant.character", "constant.other", "variable.parameter",
                                            "keyword.other.unit", "variable.other.constant",
                                            "variable.other.enummember"], ORANGE),
    rule("Strings", ["string", "constant.other.symbol", "constant.other.key", "markup.inline.raw.string"], GREEN, ""),
    rule("Inherited classes", ["entity.other.inherited-class"], GREEN),
    rule("Classes, types", ["entity.name.class", "entity.name.type", "entity.name.type.class", "support.type",
                            "support.class", "storage.type.primitive", "storage.type.java"], YELLOW),
    rule("Packages, namespaces", ["entity.name.namespace", "storage.modifier.import", "storage.modifier.package",
                                  "entity.name.type.module", "entity.name.type.namespace"], FG, ""),
    rule("this / self", ["variable.language", "variable.language.this", "variable.language.self",
                         "variable.language.super"], RED, "italic"),
    rule("Attributes", ["entity.other.attribute-name"], PURPLE),
    rule("HTML attributes", ["text.html entity.other.attribute-name"], YELLOW, "italic"),
    rule("CSS classes", ["entity.other.attribute-name.class", "entity.other.attribute-name.id"], YELLOW, ""),
    rule("CSS properties", ["source.css support.type", "source.scss support.type", "source.less support.type",
                            "support.type.property-name.css"], SLATE),
    rule("Annotations, decorators", ["storage.type.annotation", "punctuation.definition.annotation",
                                     "meta.declaration.annotation", "meta.decorator", "entity.name.function.decorator",
                                     "punctuation.decorator"], PURPLE, "italic"),
    rule("Object keys", ["meta.object-literal.key", "support.type.property-name"], PINK),
    rule("JSON keys", ["support.type.property-name.json"], PURPLE),
    rule("YAML keys", ["entity.name.tag.yaml"], PINK),
    rule("Regex, escapes", ["string.regexp", "constant.character.escape"], CYAN),
    rule("Template expressions", ["punctuation.definition.template-expression", "punctuation.section.embedded"], CYAN),
    rule("Markdown headings", ["markup.heading", "entity.name.section", "punctuation.definition.heading"], GREEN, "bold"),
    rule("Markdown bold", ["markup.bold"], PINK, "bold"),
    rule("Markdown italic", ["markup.italic"], PINK, "italic"),
    rule("Markdown inline code", ["markup.inline.raw", "markup.raw.block"], PURPLE),
    rule("Markdown links", ["markup.underline.link", "string.other.link.title.markdown"], BLUE),
    rule("Markdown quotes", ["markup.quote"], "#65737e", "italic"),
    rule("Inserted", ["markup.inserted"], GREEN),
    rule("Deleted", ["markup.deleted"], RED),
    rule("Changed", ["markup.changed"], PURPLE),
    rule("Invalid", ["invalid", "invalid.illegal"], RED),
]

SEMANTIC = {
    "namespace": FG,
    "class": YELLOW, "interface": YELLOW, "enum": YELLOW, "type": YELLOW,
    "struct": YELLOW, "record": YELLOW, "typeParameter": YELLOW,
    "enumMember": ORANGE,
    "function": BLUE, "method": BLUE,
    "macro": PURPLE, "keyword": PURPLE, "modifier": PURPLE,
    "parameter": FG, "variable": FG, "property": FG,
    "variable.static.readonly": ORANGE, "property.static.readonly": ORANGE,
    "annotation": {"foreground": PURPLE, "italic": True},
    "annotationMember": FG,
    "decorator": {"foreground": PURPLE, "italic": True},
    "selfParameter": {"foreground": RED, "italic": True},
    "*.deprecated": {"strikethrough": True},
}


def main():
    root = Path(__file__).resolve().parent.parent
    out = root / "themes"
    out.mkdir(exist_ok=True)
    for old in out.glob("*.json"):
        old.unlink()
    contributes = []
    for name, accent in VARIANTS.items():
        label = f"Material Ember Night {name}"
        fname = f"material-ember-night-{name.lower()}-color-theme.json"
        theme = {
            "name": label,
            "type": "dark",
            "semanticHighlighting": True,
            "colors": ui_colors(accent),
            "tokenColors": TOKEN_COLORS,
            "semanticTokenColors": SEMANTIC,
        }
        (out / fname).write_text(json.dumps(theme, indent=2) + "\n")
        contributes.append({"label": label, "uiTheme": "vs-dark", "path": f"./themes/{fname}"})
    pkg_path = root / "package.json"
    pkg = json.loads(pkg_path.read_text())
    pkg["contributes"]["themes"] = contributes
    pkg_path.write_text(json.dumps(pkg, indent=2) + "\n")
    print(f"generated {len(contributes)} variants:", ", ".join(VARIANTS))


if __name__ == "__main__":
    main()
