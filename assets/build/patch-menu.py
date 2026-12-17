import sys
p = sys.argv[1]
s = open(p).read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f"expected {count} of {old[:60]!r}, found {n}")
    s = s.replace(old, new)

rep('import QtQuick\n', 'import QtQuick\nimport Qt.labs.folderlistmodel\n')

# Square, pixel-style corners.
rep('readonly property int cornerRadius: Style.cornerRadius',
    'readonly property int cornerRadius: 0  // JRPG: square pixel frame')

# Random portrait each time the menu opens.
rep('onOpenedChanged: if (!opened) { deleteConfirmOpen = false; deleteTarget = null }',
    'onOpenedChanged: { if (opened) root.pickPortrait(); else { deleteConfirmOpen = false; deleteTarget = null } }')

# Card grows by the portrait column.
rep('property int cardWidth: Math.min(root.dmenuActive ?',
    'property int cardWidth: Math.min((root.dmenuActive ?')
rep('Style.space(300)), panel.width - Style.gapsOut * 2)',
    'Style.space(300))) + root.portraitColumnWidth, panel.width - Style.gapsOut * 2)')
rep('  property int cardHeight: root.dmenuActive\n',
    '  property int cardHeight: Math.max(root.portraitMinCardHeight, root.baseCardHeight)\n  property int baseCardHeight: root.dmenuActive\n')

rep('  function finishRequest(selection) {', '''  // ── JRPG command menu (Berserk rice) ──────────────────────────────
  // Portraits come from the same folder as the prompt sprites.
  readonly property string portraitDir: Quickshell.env("HOME") + "/.config/kitty/sprites"
  readonly property bool showPortrait: portraitFiles.count > 0 && !(root.dmenuActive && root.mode === "input")
  readonly property int portraitSize: Style.space(132)
  readonly property int portraitFramePad: Style.space(6)
  readonly property int portraitBoxSize: portraitSize + portraitFramePad * 2
  readonly property int nameplateHeight: Style.font.title + Style.space(10)
  readonly property int portraitColumnWidth: showPortrait ? portraitBoxSize + root.contentMargin : 0
  readonly property int portraitMinCardHeight: showPortrait
    ? root.contentMargin * 2 + portraitBoxSize + Style.space(6) + nameplateHeight + Style.space(4) + Style.font.caption * 2 + Style.space(8)
    : 0
  readonly property int cursorGutter: Style.space(14)
  readonly property var portraitTitles: ({ "guts": "THE STRUGGLER", "griffith": "THE HAWK" })
  property string portraitSource: ""
  property string portraitName: ""
  property string portraitTitle: ""
  property bool cursorBlink: true

  FolderListModel {
    id: portraitFiles
    folder: "file://" + root.portraitDir
    nameFilters: ["*.gif", "*.png"]
    showDirs: false
    onCountChanged: if (root.opened && !root.portraitSource) root.pickPortrait()
  }

  function pickPortrait() {
    if (portraitFiles.count === 0) return
    var i = Math.floor(Math.random() * portraitFiles.count)
    var base = String(portraitFiles.get(i, "fileBaseName")).toLowerCase()
    root.portraitSource = "file://" + portraitFiles.get(i, "filePath")
    root.portraitName = base.replace(/[-_]portrait$/, "").replace(/[-_]+/g, " ").toUpperCase()
    var key = base.split(/[-_ ]/)[0]
    root.portraitTitle = root.portraitTitles[key] || "LV 99"
  }

  Timer {
    interval: 530
    repeat: true
    running: root.opened
    onTriggered: root.cursorBlink = !root.cursorBlink
    onRunningChanged: root.cursorBlink = true
  }

  function finishRequest(selection) {''')

# Inner frame line + portrait column, drawn inside the card before the content column.
rep('''      Column {
        anchors.fill: parent
        anchors.topMargin: card.contentTopInset
        anchors.rightMargin: card.contentRightInset
        anchors.bottomMargin: card.contentBottomInset
        anchors.leftMargin: card.contentLeftInset
        spacing: root.contentSpacing
''', '''      // Inner rule of the double-line RPG frame.
      Rectangle {
        anchors.fill: parent
        anchors.margins: Style.space(6)
        color: "transparent"
        border.color: Util.alpha(root.foreground, 0.45)
        border.width: Math.max(1, Style.space(1))
        enabled: false
      }

      Item {
        id: portraitColumn
        visible: root.showPortrait
        x: card.contentLeftInset
        y: card.contentTopInset
        width: root.portraitBoxSize
        height: parent.height - card.contentTopInset - card.contentBottomInset

        Rectangle {
          id: portraitBox
          width: root.portraitBoxSize
          height: root.portraitBoxSize
          color: "#000000"
          border.color: root.foreground
          border.width: Math.max(1, Style.space(2))

          Rectangle {
            anchors.fill: parent
            anchors.margins: Style.space(4)
            color: "transparent"
            border.color: Util.alpha(root.foreground, 0.35)
            border.width: 1
          }

          AnimatedImage {
            anchors.centerIn: parent
            width: root.portraitSize - Style.space(4)
            height: width
            source: root.portraitSource
            playing: root.opened
            fillMode: Image.PreserveAspectFit
            smooth: true
            mipmap: true
          }
        }

        Rectangle {
          id: nameplate
          anchors.top: portraitBox.bottom
          anchors.topMargin: Style.space(6)
          width: portraitBox.width
          height: root.nameplateHeight
          color: root.selectedText

          Text {
            anchors.centerIn: parent
            textFormat: Text.PlainText
            text: root.portraitName
            color: root.background
            font.family: root.fontFamily
            font.pixelSize: Style.font.title
            font.weight: Font.Bold
            font.letterSpacing: Style.space(2)
          }
        }

        Text {
          anchors.top: nameplate.bottom
          anchors.topMargin: Style.space(4)
          width: portraitBox.width
          horizontalAlignment: Text.AlignHCenter
          textFormat: Text.PlainText
          text: root.portraitTitle
          color: root.foreground
          opacity: 0.6
          font.family: root.fontFamily
          font.pixelSize: Style.font.caption
          font.letterSpacing: Style.space(1)
        }
      }

      Column {
        anchors.fill: parent
        anchors.topMargin: card.contentTopInset
        anchors.rightMargin: card.contentRightInset
        anchors.bottomMargin: card.contentBottomInset
        anchors.leftMargin: card.contentLeftInset + root.portraitColumnWidth
        spacing: root.contentSpacing
''')

# Search line: ▸ prompt glyph, plus an underline rule under the header.
rep('''          FilterInput {
            id: filterInput
            anchors.left: backButton.visible ? backButton.right : parent.left
            anchors.leftMargin: backButton.visible ? Style.spacing.sm : 0''', '''          Text {
            id: promptGlyph
            textFormat: Text.PlainText
            anchors.left: backButton.visible ? backButton.right : parent.left
            anchors.leftMargin: backButton.visible ? Style.spacing.sm : 0
            anchors.verticalCenter: parent.verticalCenter
            text: "\\u25b8"
            color: root.selectedText
            font.family: root.fontFamily
            font.pixelSize: Style.font.heading
          }

          Rectangle {
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.bottom: parent.bottom
            anchors.bottomMargin: -Math.round(root.contentSpacing / 2)
            height: Math.max(1, Style.space(1))
            color: Util.alpha(root.foreground, 0.3)
          }

          FilterInput {
            id: filterInput
            anchors.left: promptGlyph.right
            anchors.leftMargin: Style.spacing.sm''')

# Rows: leave room for the cursor and drop the selected-row border.
rep('root.rowReservedBorderLeft + Style.space(8)', 'root.rowReservedBorderLeft + Style.space(8) + root.cursorGutter', 3)
rep('root.rowReservedBorderLeft + Style.space(18)', 'root.rowReservedBorderLeft + Style.space(18) + root.cursorGutter')
rep('borderSpec: row.hasCursor ? root.selectedBorderSpec : Border.none()',
    'borderSpec: Border.none()')

# The blinking ▶ cursor, placed as the first child of each row.
rep('''              Rectangle {
                visible: false
                width: Style.space(4)''', '''              Text {
                textFormat: Text.PlainText
                visible: row.hasCursor
                opacity: root.cursorBlink ? 1 : 0.15
                text: Commons.I18n.rightToLeft ? "\\u25c0" : "\\u25b6"
                color: root.selectedText
                font.family: root.fontFamily
                font.pixelSize: Style.font.body
                anchors.left: parent.left
                anchors.leftMargin: root.rowReservedBorderLeft + Style.space(6)
                y: contentColumn.y + labelText.y + (labelText.height - height) / 2
              }

              Rectangle {
                visible: false
                width: Style.space(4)''')

open(p, "w").write(s)
print("patched")
