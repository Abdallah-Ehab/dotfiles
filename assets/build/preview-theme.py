import json, sys
from PIL import Image, ImageDraw, ImageFont
font = ImageFont.truetype(sys.argv[3], 17)
def colors(path):
    t = json.load(open(path)); c = t["colors"]; tok = {}
    for tc in t["tokenColors"]:
        sc = tc.get("scope"); sc = [sc] if isinstance(sc, str) else (sc or [])
        for x in sc: tok.setdefault(x, tc["settings"].get("foreground"))
    return c, tok
def rgb(h): h = h.lstrip("#"); return "#" + h[:6]
code = [[("comment", "// Runs a chain of nodes, one step a frame")],
        [("storage", "class "), ("entity", "ChainRunner"), ("fg", " {")],
        [("fg", "  "), ("storage", "static const "), ("variable", "maxSteps"), ("fg", " = "), ("constant", "1000"), ("fg", ";")],
        [("fg", "  "), ("keyword", "if"), ("fg", " (node == "), ("constant", "null"), ("fg", ") "), ("keyword", "return"), ("fg", " "), ("string", "'done'"), ("fg", ";")],
        [("fg", "  "), ("support.function", "print"), ("fg", "("), ("string", "'step $"), ("fg", "i"), ("string", "'"), ("fg", ");")],
        [("fg", "}")]]
def panel(path, title):
    c, tok = colors(path); W, H = 620, 330
    im = Image.new("RGB", (W, H), rgb(c["editor.background"])); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 34), fill=rgb(c.get("titleBar.activeBackground", c["editor.background"])))
    d.text((12, 8), title, fill=rgb(c.get("titleBar.activeForeground", c["editor.foreground"])), font=font)
    d.rectangle((0, 34, 44, H - 26), fill=rgb(c["activityBar.background"]))
    d.rectangle((44, 34, 170, H - 26), fill=rgb(c["sideBar.background"]))
    for i, n in enumerate(["lib", "node_feature", "chain_runner"]):
        d.text((54, 50 + i * 26), n, fill=rgb(c.get("sideBar.foreground", c["editor.foreground"])), font=font)
    d.rectangle((44, 98, 170, 122), fill=rgb(c["list.activeSelectionBackground"]))
    d.text((54, 102), "chain_runner", fill=rgb(c.get("list.activeSelectionForeground", c["editor.foreground"])), font=font)
    d.rectangle((0, H - 26, W, H), fill=rgb(c["statusBar.background"]))
    d.text((12, H - 24), "main  Dart", fill=rgb(c.get("statusBar.foreground", c["editor.foreground"])), font=font)
    y = 56
    for li, line in enumerate(code):
        if li == 3: d.rectangle((170, y - 3, W, y + 22), fill=rgb(c["editor.selectionBackground"]))
        x = 184
        for kind, txt in line:
            col = c["editor.foreground"] if kind == "fg" else (tok.get(kind) or c["editor.foreground"])
            d.text((x, y), txt, fill=rgb(col), font=font); x += font.getlength(txt)
        y += 30
    return im
a = panel("/usr/lib/code/extensions/theme-red/themes/Red-color-theme.json", "Red (current)")
b = panel(sys.argv[1], "Berserk Ember (new)")
out = Image.new("RGB", (1260, 330)); out.paste(a, (0, 0)); out.paste(b, (640, 0)); out.save(sys.argv[2])
