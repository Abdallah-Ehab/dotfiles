<div align="center">

<img src="assets/screenshots/banner.png" alt="BERSERK: a rice for Omarchy. Hyprland, kitty, chezmoi" width="100%">

<br>

[![Omarchy](https://img.shields.io/badge/Omarchy-0c0000?style=for-the-badge&logo=archlinux&logoColor=ffb94b)](https://omarchy.org)
[![Hyprland](https://img.shields.io/badge/Hyprland-8b0101?style=for-the-badge&logo=hyprland&logoColor=ffb94b)](https://hyprland.org)
[![kitty](https://img.shields.io/badge/kitty-c23800?style=for-the-badge)](https://sw.kovidgoyal.net/kitty/)
[![chezmoi](https://img.shields.io/badge/chezmoi-de0000?style=for-the-badge&logoColor=ffb94b)](https://www.chezmoi.io)
<br>
[![Release](https://img.shields.io/github/v/release/Abdallah-Ehab/dotfiles?style=for-the-badge&color=ff7200&labelColor=0c0000)](https://github.com/Abdallah-Ehab/dotfiles/releases)
[![License](https://img.shields.io/github/license/Abdallah-Ehab/dotfiles?style=for-the-badge&color=68605f&labelColor=0c0000)](LICENSE)
[![Stars](https://img.shields.io/github/stars/Abdallah-Ehab/dotfiles?style=for-the-badge&color=de0000&labelColor=0c0000)](https://github.com/Abdallah-Ehab/dotfiles/stargazers)

**A Berserk-themed rice for [Omarchy](https://omarchy.org) (Arch + Hyprland), managed with [chezmoi](https://www.chezmoi.io).**<br>
Red, orange and grey, with a JRPG flavour.

[Showcase](#showcase) · [Features](#features) · [Install](#install) · [Keybindings](#keybindings) · [Palette](#palette) · [Credits](#credits)

</div>

## Showcase

<div align="center">

<img src="assets/screenshots/terminal-demo.gif" alt="Terminal demo: greeting, live syntax colors, transient prompt, portraits that change every prompt, and the failed-command mark" width="100%">

<sub>The terminal: greeting, transient prompt, a new portrait every prompt · <a href="assets/screenshots/terminal-demo.mp4">full quality MP4</a></sub>

<br><br>

<img src="assets/screenshots/menu-demo.gif" alt="The Omarchy menu rebuilt as a JRPG command menu: portrait, nameplate, HP bars, blinking cursor, typed header and search" width="70%">

<sub>The Omarchy menu (<code>Super+Space</code>) as a JRPG command menu</sub>

</div>

<details>
<summary><b>More screenshots</b></summary>
<br>

| Terminal | VS Code: Berserk Ember |
| --- | --- |
| ![Fastfetch greeting, transient prompt with the Brand of Sacrifice, and an animated Griffith portrait](assets/screenshots/terminal.png) | ![VS Code with the Berserk Ember theme](assets/screenshots/vscode.png) |

| JRPG menu | Submenu with typed header |
| --- | --- |
| ![The JRPG command menu over the eclipse wallpaper](assets/screenshots/menu.png) | ![The Setup submenu in the pixel font](assets/screenshots/menu-setup.png) |

</details>

## Features

| | Part | What it does |
| :---: | --- | --- |
| 🖥️ | **kitty** | Glassy terminal, cursor trail, roomy line height, slanted tab bar |
| ❯ | **Prompt** | Starship "minimal floating" prompt with the Brand of Sacrifice inside it; ble.sh transient prompt, live syntax colors and history suggestions |
| ⚔️ | **Portraits** | An animated Guts or Griffith portrait beside the active prompt, a new one every command (kitty graphics protocol) |
| 🌑 | **Greeting** | fastfetch with a random Berserk image, sized to keep its shape |
| 🩸 | **Theme** | Berserktheme for Omarchy, plus a hook that tints GTK apps (Nautilus) and folder icons |
| 🎮 | **JRPG menu** | The Omarchy menu and launcher rebuilt: portrait, nameplate, HP bars, pixel font, typed header, chiptune sounds |
| 📝 | **VS Code** | Berserk Ember: VS Code's Red theme, softened for long sessions |
| 🤖 | **Claude Code** | A powerline status line: model, folder, git branch, context use, cost |

## Install

On an Omarchy machine:

```bash
sudo pacman -S chezmoi
chezmoi init --apply --branch berserk Abdallah-Ehab
```

<details>
<summary><b>What the install does</b></summary>
<br>

`chezmoi init` clones this repo into `~/.local/share/chezmoi`; `--apply` copies the files into your home folder and runs the setup scripts once:

1. installs missing packages (kitty, starship, fastfetch, python-pillow, jq)
2. installs ble.sh
3. refreshes the font cache
4. sets Berserktheme, swaps in the JRPG menu, restarts the Omarchy shell
5. installs the Berserk Ember VS Code theme if VS Code is present

To preview first, run `chezmoi init --branch berserk Abdallah-Ehab`, then `chezmoi diff`, then `chezmoi apply`.

Personal settings and secrets go in `~/.bashrc.local`, which `.bashrc` loads and this repo never contains.

</details>

<details>
<summary><b>Everyday use</b></summary>
<br>

| Task | Command |
| --- | --- |
| Edit a tracked file | `chezmoi edit ~/.config/kitty/kitty.conf` (or edit it in place, then `chezmoi re-add`) |
| See what differs | `chezmoi diff` |
| Apply the repo to your home folder | `chezmoi apply` |
| Track a new file | `chezmoi add ~/.config/foo/bar.conf` |
| Stop tracking a file (keeps it) | `chezmoi forget ~/.config/foo/bar.conf` |
| Save and upload | `chezmoi cd`, then `git add -A && git commit -m "..." && git push` |
| Pull updates on another machine | `chezmoi update` |

</details>

<details>
<summary><b>Switching rices</b></summary>
<br>

Each rice is a git branch. This one is `berserk`.

```bash
chezmoi cd
git switch -c my-new-rice             # start a new rice from this one
# ...change files with chezmoi edit / re-add, commit...
git switch berserk && chezmoi apply   # come back to Berserk
```

`chezmoi apply` writes the files a branch has; files that only another rice added stay in your home folder until you delete them.

</details>

<details>
<summary><b>Uninstall</b></summary>
<br>

chezmoi copies real files, so removing it leaves them in place:

- `chezmoi purge` deletes chezmoi's own data and this repo clone, keeping your files.
- Back to the stock Omarchy menu: `omarchy plugin remove abdallahehab.menu`.
- Remove the prompt portrait and logo: delete the two `source` lines near the end of `~/.bashrc`.
- Remove ble.sh: delete its two lines from `~/.bashrc` and set kitty's `shell_integration` back to `no-cursor`.

</details>

## Keybindings

| Where | Keys / command | Action |
| --- | --- | --- |
| Desktop | `Super+Space` | Open the JRPG menu (apps under **Apps**) |
| Menu | `↑` `↓` | Move the ▶ cursor |
| Menu | `→` / `Enter` | Open or run the selected entry |
| Menu | `←` / `Backspace` | Back to the previous menu |
| Menu | type | Search everything |
| Menu | `Esc` | Clear the search, then close |
| kitty | `Ctrl+Shift+A`, then `M` / `L` | More / less opaque |
| kitty | `Ctrl+Shift+\` / `Ctrl+Shift+-` | Split vertically / horizontally |
| Shell | `rpg off` / `rpg on` | Hide / show the prompt portrait |
| Shell | `touch ~/.config/omarchy/sfx/muted` | Mute the menu sounds (`rm` it to unmute) |

## Palette

<img src="assets/screenshots/palette.png" alt="Berserktheme palette: background 0C0000, accent DE0000, foreground FFB94B, and the terminal colors" width="100%">

The names are terminal color slots: in this theme "cyan" is orange and "green" is pale gold, so every program that asks for them stays on palette.

<details>
<summary><b>Repo layout</b></summary>
<br>

| Path | What it is |
| --- | --- |
| `dot_*`, `private_*`, `executable_*` | chezmoi names: `dot_bashrc` becomes `~/.bashrc`; `private_` sets mode 600; `executable_` sets mode 755 |
| `.chezmoiscripts/` | setup scripts (`run_once_` run once per machine, `run_onchange_` rerun when their content changes) |
| `.chezmoiignore` | repo-only files that are never copied home |
| `assets/build/` | scripts that generated parts of the rice: menu patches, sound effects, the VS Code theme, the README art |
| `assets/vscode/` | the Berserk Ember theme package and its source |
| `assets/screenshots/` | the images and recordings on this page |

</details>

## Credits

- Berserk and its characters are by Kentaro Miura (Hakusensha). The portraits, logos and wallpaper are fan material used for personal theming and are **not** covered by this repo's license (see [NOTICE](NOTICE)).
- [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P) by CodeMan38, SIL Open Font License (see `OFL.txt`).
- [ble.sh](https://github.com/akinomyoga/ble.sh) by Koichi Murase, downloaded at install time.
- The JRPG menu is a modified copy of [Omarchy](https://omarchy.org)'s menu plugin. Berserk Ember is derived from VS Code's built-in Red theme (MIT).

<div align="center">
<br>
<sub>Struggle on. ⚔️</sub>
</div>
