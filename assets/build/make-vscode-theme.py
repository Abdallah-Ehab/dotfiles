"""Build 'Berserk Ember': VS Code's built-in Red theme, softened.

Backgrounds (dark colors) lose most of their saturation and become warm greys;
bright colors keep their hue but lose some saturation. Re-run after editing
the knobs below, then reinstall the VSIX (see README).
"""
import colorsys, json, re, sys

SRC = "/usr/lib/code/extensions/theme-red/themes/Red-color-theme.json"
OUT = sys.argv[1]

BG_SAT = 0.30      # how much saturation dark colors keep (Red = 1.0)
BG_LIGHT = 0.85    # dark colors get this much of their lightness
FG_SAT = 0.62      # how much saturation bright colors keep
DARK_LIMIT = 0.30  # colors darker than this count as backgrounds
BONE = "#e8ddd3"   # replaces pure white text

def soften(hexcol):
    h = hexcol.lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h)
    rgb, alpha = h[:6], h[6:]
    r, g, b = (int(rgb[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    if light >= 0.95 and sat < 0.2 or rgb.lower() in ("f8f8f8", "ffffff"):
        return BONE + alpha
    if light < DARK_LIMIT:
        sat *= BG_SAT
        light *= BG_LIGHT
    else:
        sat *= FG_SAT
    r, g, b = colorsys.hls_to_rgb(hue, light, sat)
    return "#%02x%02x%02x" % tuple(round(x * 255) for x in (r, g, b)) + alpha

def walk(node):
    if isinstance(node, dict):
        return {k: walk(v) for k, v in node.items()}
    if isinstance(node, list):
        return [walk(v) for v in node]
    if isinstance(node, str) and re.fullmatch(r"#[0-9a-fA-F]{3,8}", node):
        return soften(node)
    return node

theme = walk(json.load(open(SRC)))
theme["name"] = "Berserk Ember"
# Calmer chrome: title and status bars match the side bar instead of glowing.
c = theme["colors"]
c["titleBar.activeBackground"] = c.get("sideBar.background")
c["statusBar.background"] = c.get("sideBar.background")
c["statusBar.foreground"] = "#c9b8ad"
c["editorCursor.foreground"] = "#e05a3a"
c["editor.lineHighlightBackground"] = "#a0303022"
# A few crimson accents so it still reads as Berserk.
CRIMSON = "#b8403a"
c["tab.activeBorderTop"] = CRIMSON
c["activityBar.activeBorder"] = CRIMSON
c["statusBarItem.remoteBackground"] = CRIMSON
c["focusBorder"] = "#b8403a99"
c["editorLineNumber.activeForeground"] = "#e0a07a"
# Quiet comments: they should recede, not compete with code.
for tc in theme["tokenColors"]:
    if tc.get("scope") == "comment":
        tc["settings"]["foreground"] = "#8c7772"
json.dump(theme, open(OUT, "w"), indent=2)
print("wrote", OUT)
