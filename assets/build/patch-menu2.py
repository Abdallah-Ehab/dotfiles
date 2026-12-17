import sys
p = sys.argv[1]
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)

rep('''  readonly property var portraitTitles: ({ "guts": "THE STRUGGLER", "griffith": "THE HAWK" })''',
'''  readonly property var portraitTitles: ({ "guts": "THE STRUGGLER", "griffith": "THE HAWK" })
  // Stat box under the portrait: [label, fill 0-1] pairs per character.
  readonly property var portraitStats: ({
    "guts": [["HP", 0.27], ["RAGE", 1.0]],
    "griffith": [["HP", 1.0], ["DREAM", 0.92]]
  })
  property var portraitStatRows: [["HP", 1.0], ["MP", 0.6]]''')

rep('''    root.portraitTitle = root.portraitTitles[key] || "LV 99"''',
'''    root.portraitTitle = root.portraitTitles[key] || "LV 99"
    root.portraitStatRows = root.portraitStats[key] || [["HP", 1.0], ["MP", 0.6]]''')

rep('''          font.pixelSize: Style.font.caption
          font.letterSpacing: Style.space(1)
        }
      }
''', '''          font.pixelSize: Style.font.caption
          font.letterSpacing: Style.space(1)
        }

        // RPG stat box pinned to the bottom of the portrait column.
        Rectangle {
          anchors.bottom: parent.bottom
          width: portraitBox.width
          height: statColumn.height + Style.space(10) * 2
          visible: parent.height > portraitBox.height + root.nameplateHeight + height + Style.space(40)
          color: "transparent"
          border.color: Util.alpha(root.foreground, 0.45)
          border.width: Math.max(1, Style.space(1))

          Column {
            id: statColumn
            anchors.centerIn: parent
            width: parent.width - Style.space(10) * 2
            spacing: Style.space(8)

            Repeater {
              model: root.portraitStatRows

              Row {
                required property var modelData
                width: statColumn.width
                spacing: Style.space(6)

                Text {
                  id: statLabel
                  width: Style.space(44)
                  textFormat: Text.PlainText
                  text: modelData[0]
                  color: root.foreground
                  font.family: root.fontFamily
                  font.pixelSize: Style.font.caption
                  font.weight: Font.Bold
                  anchors.verticalCenter: parent.verticalCenter
                }

                Rectangle {
                  width: parent.width - statLabel.width - parent.spacing
                  height: Style.space(7)
                  anchors.verticalCenter: parent.verticalCenter
                  color: Util.alpha(root.foreground, 0.12)
                  border.color: Util.alpha(root.foreground, 0.5)
                  border.width: 1

                  Rectangle {
                    x: 1; y: 1
                    height: parent.height - 2
                    width: (parent.width - 2) * modelData[1]
                    color: modelData[1] < 0.34 ? root.selectedText : (modelData[0] === "HP" ? "#c23800" : root.selectedText)
                  }
                }
              }
            }
          }
        }
      }
''')
open(p, "w").write(s)
print("patched")
