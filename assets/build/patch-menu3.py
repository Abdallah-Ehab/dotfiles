import sys
p = sys.argv[1]
s = open(p).read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:70])
    s = s.replace(old, new)

# ── shared properties ──
rep('''  property bool cursorBlink: true
''', '''  property bool cursorBlink: true

  // Pixel font for labels; icons and detail lines keep the Nerd Font.
  readonly property string pixelFamily: "Press Start 2P"
  readonly property int pixelLabelSize: Math.round(Style.font.heading * 0.8)
  readonly property int pixelSmallSize: Math.max(8, Math.round(Style.font.caption * 0.85))

  // Typed-out header, like RPG dialogue.
  readonly property string headerFull: root.dmenuActive ? (root.dmenuPrompt + "…") : ((root.item(root.activeMenu) ? (root.item(root.activeMenu).title || root.item(root.activeMenu).label) : "Go") + "…")
  property int typedChars: 0
  onHeaderFullChanged: root.typedChars = 0
  Timer {
    interval: 32
    repeat: true
    running: root.opened && root.typedChars < root.headerFull.length
    onTriggered: root.typedChars += 1
  }

  // Chiptune sound effects (~/.config/omarchy/sfx/*.wav). Touch
  // ~/.config/omarchy/sfx/muted to silence them.
  readonly property string sfxDir: Quickshell.env("HOME") + "/.config/omarchy/sfx/"
  FileView {
    id: sfxMuteFile
    path: root.sfxDir + "muted"
    watchChanges: true
    printErrors: false
    onFileChanged: reload()
  }
  function sfx(name) {
    if (sfxMuteFile.loaded) return
    Quickshell.execDetached(["pw-play", "--volume", "0.5", root.sfxDir + name + ".wav"])
  }
''')

rep('onOpenedChanged: { if (opened) root.pickPortrait(); else',
    'onOpenedChanged: { if (opened) { root.pickPortrait(); root.typedChars = 0; root.sfx("open") } else')

# ── sound hooks ──
rep('''    cursorActive = true
    selectedIndex = target
    revealCursor()
  }''', '''    cursorActive = true
    if (selectedIndex !== target) root.sfx("cursor")
    selectedIndex = target
    revealCursor()
  }''')
rep('''  function goBack() {
    if (root.activeMenu === "root") return false
''', '''  function goBack() {
    if (root.activeMenu === "root") return false
    root.sfx("back")
''')
rep('''  function activateIndex(index, fromPointer) {
    if (root.deleteConfirmOpen) return
''', '''  function activateIndex(index, fromPointer) {
    if (root.deleteConfirmOpen) return
    root.sfx("select")
''')

# ── typed header ──
rep('''            text: root.dmenuActive ? (root.dmenuPrompt + "…") : ((root.item(root.activeMenu) ? (root.item(root.activeMenu).title || root.item(root.activeMenu).label) : "Go") + "…")
            color: root.foreground
            opacity: 0.58
            font.family: root.fontFamily
            font.pixelSize: Style.font.heading''', '''            text: root.headerFull.substring(0, root.typedChars) + (root.typedChars < root.headerFull.length && root.cursorBlink ? "_" : "")
            color: root.foreground
            opacity: 0.58
            font.family: root.pixelFamily
            font.pixelSize: root.pixelLabelSize''')

# ── pixel font on search text, row labels, nameplate, title, stats ──
rep('''            color: root.foreground
            font.family: root.fontFamily
            font.pixelSize: Style.font.heading
            onTextChanged''', '''            color: root.foreground
            font.family: root.pixelFamily
            font.pixelSize: root.pixelLabelSize
            onTextChanged''')
rep('''                  color: row.hasCursor ? root.selectedText : root.foreground
                  font.family: root.fontFamily
                  font.pixelSize: Style.font.heading
                  font.weight: Font.Medium''', '''                  color: row.hasCursor ? root.selectedText : root.foreground
                  font.family: root.pixelFamily
                  font.pixelSize: root.pixelLabelSize''')
rep('''            text: root.portraitName
            color: root.background
            font.family: root.fontFamily
            font.pixelSize: Style.font.title
            font.weight: Font.Bold
            font.letterSpacing: Style.space(2)''', '''            text: root.portraitName
            color: root.background
            font.family: root.pixelFamily
            font.pixelSize: root.pixelLabelSize''')
rep('''          text: root.portraitTitle
          color: root.foreground
          opacity: 0.6
          font.family: root.fontFamily
          font.pixelSize: Style.font.caption
          font.letterSpacing: Style.space(1)''', '''          text: root.portraitTitle
          color: root.foreground
          opacity: 0.6
          font.family: root.pixelFamily
          font.pixelSize: root.pixelSmallSize''')
rep('''                  text: modelData[0]
                  color: root.foreground
                  font.family: root.fontFamily
                  font.pixelSize: Style.font.caption
                  font.weight: Font.Bold''', '''                  text: modelData[0]
                  color: root.foreground
                  font.family: root.pixelFamily
                  font.pixelSize: root.pixelSmallSize''')
open(p, "w").write(s)
print("patched")
