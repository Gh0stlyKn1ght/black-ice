# BLACK ICE

Six desktop themes for Kali Linux and XFCE on X11. Each pairs a wallpaper with GTK, XFWM4, cursor, icon, terminal and editor colors. The screenshots below show Vim in QTerminal on an isolated 1920 × 1080 XFCE desktop.

## Wangan Sunset

Peach, lavender and burnt orange for programming at dusk. Tokyo Tower and the expressway stay visible beside a left-aligned editor.

![Wangan Sunset in Vim](screenshots/wangan-sunset.jpg)

## Install and switch

Run these commands as your desktop user from an XFCE terminal. The builder uses Bash, Python 3 with Pillow, fontconfig, xcursorgen, xrandr and xfconf-query. On Kali, the relevant packages include python3-pil, fontconfig, x11-apps, x11-xserver-utils and xfconf.

```sh
git clone https://github.com/Gh0stlyKn1ght/black-ice.git
cd black-ice
./blackice wangan-sunset
```

The command builds the collection locally, copies the selected theme into your home directory and changes the current appearance and workspace wallpapers. Record your previous selections first. You can switch back through XFCE Appearance, Window Manager, Mouse and Touchpad, and Desktop settings. Existing files with the same BI- names are replaced.

| Theme | Command | Wallpaper |
| --- | --- | --- |
| Wangan Sunset | `./blackice wangan-sunset` | [Expressway](wallpapers/wangan-sunset.jpg) |
| Kali Purple — Tokyo Bloom '96 | `./blackice purple-tokyo-bloom` | [Shinjuku](wallpapers/purple-tokyo-bloom.jpg) |
| Chiba Nights | `./blackice chiba` | [Last Train](wallpapers/chiba.jpg) |
| Black Ice | `./blackice ice` | [Dead Channel](wallpapers/ice.jpg) |
| Phosphor | `./blackice phosphor` | [Capsule 09](wallpapers/phosphor.jpg) |
| Folio | `./blackice folio` | [Orbit, static edition](wallpapers/folio.jpg) |

### Terminal and editor

Select the matching BI- scheme in QTerminal or XFCE Terminal preferences. For the Wangan screenshot colors, start Vim from the repository directory with the following command.

```sh
vim -c 'set termguicolors number cursorline' -c 'source config/editors/BI-wangan-sunset.vim'
```

The build also produces VS Code theme files under `config/editors/vscode`, tmux settings under `config/tmux`, and Rofi styles under `themes/rofi`. These are optional. The installer leaves your shell, panel layout, editor settings and login screen alone.

## Kali Purple — Tokyo Bloom '96

![Purple city lights and a rain-soaked rooftop](screenshots/purple-tokyo-bloom.jpg)

## Chiba Nights

![Cyan editor accents and an elevated train](screenshots/chiba.jpg)

## Black Ice

![Ice cyan on charcoal overlooking the harbor](screenshots/ice.jpg)

## Phosphor

![Green terminal palette in a capsule apartment](screenshots/phosphor.jpg)

## Folio

![Monochrome typography and a dithered planet](screenshots/folio.jpg)
