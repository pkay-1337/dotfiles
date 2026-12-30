# dotfiles

Gruvbox Dark Qtile desktop dotfiles in a GNU Stow-compatible layout.

## What's included

- **qtile** — `~/.config/qtile/{config.py,autostart.sh,power-menu.sh,wallpaper-daemon.sh}` (includes built-in bottom bar)
- **rofi** — `~/.config/rofi/config.rasi`
- **dunst** — `~/.config/dunst/dunstrc`
- **picom** — `~/.config/picom/picom.conf`
- **alacritty** — `~/.config/alacritty/alacritty.toml`
- **flameshot** — `~/.config/flameshot/flameshot.ini`
- **gestures** — `~/.config/libinput-gestures.conf`, `~/.config/autostart/libinput-gestures.desktop`
- **gtk** — `~/.config/gtk-3.0/{settings.ini,gtk.css}`, `~/.config/gtk-4.0/settings.ini`, `~/.gtkrc-2.0`
- **scripts** — `~/.local/bin/battery-watch.sh`

## Restore with GNU Stow

```bash
git clone git@github.com:pkay-1337/dotfiles.git ~/dotfiles
cd ~/dotfiles
mkdir -p ~/.config/{qtile,rofi,dunst,picom,alacritty,flameshot,autostart,gtk-3.0,gtk-4.0} ~/.local/bin
stow --no-folding qtile rofi dunst picom alacritty flameshot gestures gtk scripts
```

## Notes

- **Neovim** is tracked in its own repository: <https://github.com/pkay-1337/nvim> (`~/.config/nvim`).
- **Packages:** see [packages.txt](packages.txt).
- **GTK 4 theme symlinks** (recreate after installing `relic-gruvbox-gtk-theme`):
  ```bash
  ln -s /usr/share/themes/Gruvbox-Dark/gtk-4.0/assets ~/.config/gtk-4.0/assets
  ln -s /usr/share/themes/Gruvbox-Dark/gtk-4.0/gtk.css ~/.config/gtk-4.0/gtk.css
  ln -s /usr/share/themes/Gruvbox-Dark/gtk-4.0/gtk-dark.css ~/.config/gtk-4.0/gtk-dark.css
  ```
- **Wallpapers** are not committed; place images in `~/wallpaper/`.
- **System-level configs** (`ly`, compile-time `slock`) are not stored in `$HOME`.
