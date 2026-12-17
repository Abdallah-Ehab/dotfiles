import sys
p = sys.argv[1]; s = open(p).read()
old = '''  FileView {
    id: sfxMuteFile
    path: root.sfxDir + "muted"
    watchChanges: true
    printErrors: false
    onFileChanged: reload()
  }
  function sfx(name) {
    if (sfxMuteFile.loaded) return
    Quickshell.execDetached(["pw-play", "--volume", "0.5", root.sfxDir + name + ".wav"])
  }'''
new = '''  function sfx(name) {
    Quickshell.execDetached(["bash", "-c", '[[ -e "$1muted" ]] || exec pw-play --volume 0.5 "$1$2.wav"', "sfx", root.sfxDir, name])
  }'''
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new)); print("patched")
