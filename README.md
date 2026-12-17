# Berserk rice for Omarchy

A Berserk-themed rice for [Omarchy](https://omarchy.org) (Arch + Hyprland), managed with [chezmoi](https://www.chezmoi.io).
Red, orange and grey, with a JRPG flavour.

![Terminal demo: greeting, live syntax colors, transient prompt, portraits that change every prompt, and the failed-command mark](assets/screenshots/terminal-demo.gif)

<sub>[Watch in full quality (MP4)](assets/screenshots/terminal-demo.mp4)</sub>

![Terminal: fastfetch greeting, transient prompt with the Brand of Sacrifice, and an animated Griffith portrait](assets/screenshots/terminal.png)

| JRPG Omarchy menu | Submenu with typed header |
| --- | --- |
| ![The Omarchy menu as a JRPG command menu with a portrait, nameplate and HP bars](assets/screenshots/menu.png) | ![The Setup submenu in the pixel font](assets/screenshots/menu-setup.png) |

![VS Code with the Berserk Ember theme](assets/screenshots/vscode.png)

- **kitty**: glassy terminal, cursor trail, roomy line height
- **Prompt**: Starship "minimal floating" prompt with the Brand of Sacrifice in it, ble.sh transient prompt and live syntax colors
- **Portraits**: an animated Guts or Griffith portrait beside the active prompt (kitty graphics protocol)
- **Greeting**: fastfetch with a random Berserk image
- **Theme**: Berserktheme (Omarchy theme) plus a hook that tints GTK apps and folder icons
- **Menu**: the Omarchy menu and launcher rebuilt as a JRPG command menu (portrait, nameplate, HP bars, pixel font, typed header, chiptune sounds)
- **VS Code**: Berserk Ember, a softened version of VS Code's Red theme
- **Claude Code**: powerline status line

## Install

On an Omarchy machine:

```bash
sudo pacman -S chezmoi
chezmoi init --apply --branch berserk Abdallah-Ehab
```

`chezmoi init` clones this repo into `~/.local/share/chezmoi`; `--apply` copies the files into your home folder and runs the setup scripts once:

1. installs missing packages (kitty, starship, fastfetch, python-pillow, jq)
2. installs ble.sh
3. refreshes the font cache
4. sets Berserktheme, swaps in the JRPG menu, restarts the Omarchy shell
5. installs the Berserk Ember VS Code theme if VS Code is present

Preview first with `chezmoi diff` (after `chezmoi init` without `--apply`).

Personal settings and secrets go in `~/.bashrc.local`, which `.bashrc` loads and this repo never contains.

## Everyday use

| Task | Command |
| --- | --- |
| Edit a tracked file | `chezmoi edit ~/.config/kitty/kitty.conf` (or edit it in place, then `chezmoi re-add`) |
| See what differs | `chezmoi diff` |
| Apply the repo to your home folder | `chezmoi apply` |
| Track a new file | `chezmoi add ~/.config/foo/bar.conf` |
| Stop tracking a file (keeps it) | `chezmoi forget ~/.config/foo/bar.conf` |
| Save and upload | `chezmoi cd`, then `git add -A && git commit -m "..." && git push` |
| Pull updates on another machine | `chezmoi update` |

## Switching rices

Each rice is a git branch. This one is `berserk`.

```bash
chezmoi cd
git switch -c my-new-rice      # start a new rice from this one
# ...change files with chezmoi edit / re-add, commit...
git switch berserk && chezmoi apply   # come back to Berserk
```

Note that `chezmoi apply` writes the files a branch has; files that only another rice added stay in your home folder until you delete them.

## Uninstall

chezmoi copies real files, so removing it leaves them in place:

- `chezmoi purge` deletes chezmoi's own data and this repo clone, keeping your files.
- To go back to the stock Omarchy menu: `omarchy plugin remove abdallahehab.menu`.
- To remove the prompt portrait and logo: delete the two `source` lines near the end of `~/.bashrc`.
- To remove ble.sh: delete its two lines from `~/.bashrc` and set kitty's `shell_integration` back to `no-cursor`.

## Repo layout

| Path | What it is |
| --- | --- |
| `dot_*`, `private_*`, `executable_*` | chezmoi names: `dot_bashrc` becomes `~/.bashrc`; `private_` sets mode 600; `executable_` sets mode 755 |
| `.chezmoiscripts/` | setup scripts (`run_once_` run once per machine, `run_onchange_` rerun when their content changes) |
| `.chezmoiignore` | repo-only files that are never copied home |
| `assets/build/` | scripts that generated parts of the rice: menu patches, sound effects, the VS Code theme |
| `assets/vscode/` | the Berserk Ember theme package and its source |

## Credits

- Berserk and its characters are by Kentaro Miura (Hakusensha). The portraits and logo images are fan material used for personal theming; they are not covered by this repo's license.
- [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) by CodeMan38, SIL Open Font License (see `OFL.txt`).
- [ble.sh](https://github.com/akinomyoga/ble.sh) by Koichi Murase, downloaded at install time.
- The JRPG menu is a modified copy of Omarchy's menu plugin. Berserk Ember is derived from VS Code's built-in Red theme (MIT).
