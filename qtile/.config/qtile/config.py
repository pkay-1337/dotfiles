import os
import subprocess
from libqtile import bar, layout, qtile, widget, hook
from libqtile.config import Click, Drag, Group, Key, Match, Screen
from libqtile.lazy import lazy
mod = "mod4"
terminal = "alacritty"

gruvbox = {
    "bg0": "#1d2021",
    "bg1": "#282828",
    "bg2": "#3c3836",
    "bg3": "#504945",
    "fg": "#ebdbb2",
    "fg_dim": "#a89984",
    "gray": "#928374",
    "red": "#fb4934",
    "green": "#b8bb26",
    "yellow": "#fabd2f",
    "blue": "#83a598",
    "purple": "#d3869b",
    "aqua": "#8ec07c",
    "orange": "#fe8019",
}


@lazy.function
def grow(qtile, direction):
    method = getattr(qtile.current_layout, f"grow_{direction}", None)
    if method is not None:
        method()
    elif qtile.current_window is not None and qtile.current_window.floating:
        deltas = {
            "left": (-40, 0),
            "right": (40, 0),
            "down": (0, 40),
            "up": (0, -40),
        }
        qtile.current_window.resize_floating(*deltas[direction])


@lazy.function
def toggle_split(qtile):
    method = getattr(qtile.current_layout, "toggle_split", None)
    if method is not None:
        method()


@lazy.function
def move_window_to_screen(qtile, offset):
    if qtile.current_window is None:
        return
    index = qtile.screens.index(qtile.current_screen)
    target = index + offset
    if 0 <= target < len(qtile.screens):
        qtile.current_window.toscreen(target)


@lazy.function
def toggle_bar(qtile):
    screen = qtile.current_screen
    if screen and hasattr(screen, "bottom") and screen.bottom:
        screen.bottom.show(not screen.bottom.is_show())


keys = [
   Key([mod], "x", lazy.spawn("slock"), desc="Lock the screen"),
   Key([mod, "shift"], "x", lazy.spawn(["sh", "-c", "slock & sleep 0.3; systemctl suspend"]), desc="Lock and suspend"),
   Key([mod], "d", lazy.spawn("rofi -show drun -show-icons"), desc="Rofi app launcher"),
   Key([mod], "p", lazy.spawn("rofi -show run"), desc="Rofi run command"),
   Key([mod, "shift"], "d", lazy.spawn("rofi -show window -show-icons"), desc="Rofi window switcher"),
   Key([mod], "b", lazy.spawn("brave --use-gl=egl"), desc="Brave Browser"),
   Key([mod, "shift"], "b", toggle_bar, desc="Toggle bottom bar on/off"),
   Key([mod], "w", lazy.spawn(os.path.expanduser("~/.config/qtile/wallpaper-daemon.sh next")), desc="Switch to next wallpaper"),
   Key([mod, "shift"], "s", lazy.spawn("flameshot gui"), desc="screenshot"),
   Key([mod], "h", lazy.layout.left(), desc="Move focus to left"),
   Key([mod], "l", lazy.layout.right(), desc="Move focus to right"),
   Key([mod], "j", lazy.layout.down(), desc="Move focus down"),
   Key([mod], "k", lazy.layout.up(), desc="Move focus up"),
   Key([mod], "space", lazy.layout.next(), desc="Move window focus to other window"),
   Key([mod, "shift"], "h", lazy.layout.shuffle_left(), desc="Move window to the left"),
   Key([mod, "shift"], "l", lazy.layout.shuffle_right(), desc="Move window to the right"),
   Key([mod, "shift"], "j", lazy.layout.shuffle_down(), desc="Move window down"),
   Key([mod, "shift"], "k", lazy.layout.shuffle_up(), desc="Move window up"),
    Key([mod, "control"], "h", grow("left"), desc="Grow window to the left"),
    Key([mod, "control"], "l", grow("right"), desc="Grow window to the right"),
    Key([mod, "control"], "j", grow("down"), desc="Grow window down"),
    Key([mod, "control"], "k", grow("up"), desc="Grow window up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"),
    Key([mod, "mod1"], "l", lazy.window.resize_floating(100, 0), desc="Increase width"),
    Key([mod, "mod1"], "h", lazy.window.resize_floating(-100, 0), desc="Decrease width"),
    Key([mod, "mod1"], "j", lazy.window.resize_floating(0, 100), desc="Increase height"),
    Key([mod, "mod1"], "k", lazy.window.resize_floating(0, -100), desc="Decrease height"),
    Key([mod, "mod1"], "Left", lazy.window.move_floating(-50, 0), desc="Move floating window left"),
    Key([mod, "mod1"], "Right", lazy.window.move_floating(50, 0), desc="Move floating window right"),
    Key([mod, "mod1"], "Up", lazy.window.move_floating(0, -50), desc="Move floating window up"),
    Key([mod, "mod1"], "Down", lazy.window.move_floating(0, 50), desc="Move floating window down"),
    Key([mod, "shift"], "Return", toggle_split(), desc="Toggle between split and unsplit sides of stack"),
    Key([mod], "Return", lazy.spawn(terminal), desc="Launch terminal"),
   Key([mod], "Tab", lazy.next_layout(), desc="Toggle between layouts"),
    Key([mod], "q", lazy.window.kill(), desc="Kill focused window"),
    Key( [mod], "f", lazy.window.toggle_fullscreen(), desc="Toggle fullscreen on the focused window"),
    Key([mod], "t", lazy.window.toggle_floating(), desc="Toggle floating on the focused window"),
    Key([mod], "m", lazy.window.toggle_maximize(), desc="Toggle maximize on the focused window"),
    Key([mod], "period", lazy.next_screen(), desc="Focus next monitor"),
    Key([mod], "comma", lazy.prev_screen(), desc="Focus previous monitor"),
    Key([mod, "control"], "Right", lazy.screen.next_group(), desc="Switch to next group"),
    Key([mod, "control"], "Left", lazy.screen.prev_group(), desc="Switch to previous group"),
    Key([mod, "shift"], "period", move_window_to_screen(1), desc="Move window to next monitor"),
    Key([mod, "shift"], "comma", move_window_to_screen(-1), desc="Move window to previous monitor"),
    Key([mod, "control"], "r", lazy.reload_config(), desc="Reload the config"),
    Key([mod, "control", "shift"], "r", lazy.restart(), desc="Restart Qtile"),
    Key([mod, "control"], "q", lazy.shutdown(), desc="Shutdown Qtile"),
    Key([mod], "r", lazy.spawncmd(), desc="Spawn a command using a prompt widget"),
    Key([], "XF86MonBrightnessUp", lazy.spawn("brightnessctl set +1%"), desc="Increase brightness"),
    Key([], "XF86MonBrightnessDown", lazy.spawn("brightnessctl set 3%-"), desc="Decrease brightness"),
    Key([], "XF86AudioMute", lazy.spawn("pamixer -t"), desc="Toggle mute"),
    Key([], "XF86AudioLowerVolume", lazy.spawn("pamixer -d 5"), desc="Decrease volume"),
    Key([], "XF86AudioRaiseVolume", lazy.spawn("pamixer -i 5"), desc="Increase volume"),
    Key([], "XF86PowerOff", lazy.spawn(os.path.expanduser("~/.config/qtile/power-menu.sh")), desc="Power menu (lock/logout/reboot/shutdown)"),
]
for vt in range(1, 8):
   keys.append(
       Key(
           ["control", "mod1"],
           f"f{vt}",
           lazy.core.change_vt(vt).when(func=lambda: qtile.core.name == "wayland"),
           desc=f"Switch to VT{vt}",
       )
   )
groups = [Group(i) for i in "123456789"]
for i in groups:
   keys.extend(
       [
           Key(
               [mod],
               i.name,
               lazy.group[i.name].toscreen(),
               desc=f"Switch to group {i.name}",
           ),
           Key(
               [mod, "shift"],
               i.name,
               lazy.window.togroup(i.name, switch_group=True),
               desc=f"Switch to & move focused window to group {i.name}",
           ),
       ]
   )
layouts = [
   layout.Columns(
       border_focus=gruvbox["orange"],
       border_normal=gruvbox["bg3"],
       border_focus_stack=[gruvbox["orange"], "#d65d0e"],
       border_width=2,
       margin=10,
   ),
   layout.Max(margin=10),
   # Try more layouts by unleashing below layouts.
   # layout.Stack(num_stacks=2),
   # layout.Bsp(),
   # layout.Matrix(),
   # layout.MonadTall(),
   # layout.MonadWide(),
   # layout.RatioTile(),
   # layout.Tile(),
   # layout.TreeTab(),
   # layout.VerticalTile(),
   layout.Zoomy(margin=10),
]
widget_defaults = dict(
   font="Mononoki Nerd Font",
   fontsize=14,
   padding=3,
)
extension_defaults = widget_defaults.copy()


def _build_bar():
    return bar.Bar(
        [

                widget.CurrentLayout(padding=10, foreground=gruvbox["orange"]),
                widget.GroupBox(
                    highlight_method="block",
                    rounded=True,
                    borderwidth=0,
                    margin_x=2,
                    margin_y=2,
                    padding_x=7,
                    padding_y=2,
                    active=gruvbox["fg"],
                    inactive=gruvbox["gray"],
                    this_current_screen_border=gruvbox["orange"],
                    this_screen_border="#1d202100",
                    other_current_screen_border="#1d202100",
                    other_screen_border="#1d202100",
                    block_highlight_text_color=gruvbox["bg0"],
                    urgent_border=gruvbox["red"],
                    urgent_text=gruvbox["fg"],
                    highlight_color=[gruvbox["bg2"], gruvbox["bg3"]],
                    spacing=4,
                    disable_drag=True,
                ),
                widget.Prompt(foreground=gruvbox["orange"]),
                widget.WindowName(padding=10, foreground=gruvbox["fg_dim"], max_chars=55),
                widget.Chord(
                    chords_colors={"launch": (gruvbox["red"], gruvbox["fg"])},
                    name_transform=lambda name: name.upper(),
                ),
                # CPU Section
                widget.TextBox(" ", foreground='#83a598', fontsize=16, padding=0), 
                widget.CPU(
                    format='{load_percent}%', 
                    foreground='#83a598',
                    mouse_callbacks={'Button1': lazy.spawn(terminal + ' -e htop')},
                ),
                widget.Sep(linewidth=1, padding=8, foreground=gruvbox["bg3"], size_percent=60),

                # RAM Section
                widget.TextBox(" ", foreground='#d3869b', fontsize=16, padding=0),
                widget.Memory(
                    format='{MemUsed:.0f}{mm}', 
                    foreground='#d3869b',
                    mouse_callbacks={'Button1': lazy.spawn(terminal + ' --class floating -e htop')},
                ),
                widget.Sep(linewidth=1, padding=8, foreground=gruvbox["bg3"], size_percent=60),

                # Volume Section
                widget.TextBox(" ", foreground="#fe8019", fontsize=16, padding=0),
                widget.PulseVolume(
                    limit_max_volume=True,
                    foreground=gruvbox["orange"],
                    mouse_callbacks={
                        'Button3': lazy.spawn("pavucontrol &"),
                        'Button4': lazy.spawn("pamixer -i 1"),
                        'Button5': lazy.spawn("pamixer -d 1")
                    },
                ),
                widget.Sep(linewidth=1, padding=8, foreground=gruvbox["bg3"], size_percent=60),

                # Brightness Section
                widget.TextBox("󰃠 ", foreground="#fabd2f", fontsize=16, padding=0),
                widget.Backlight(
                    backlight_name='intel_backlight',
                    format='{percent:2.0%}',
                    foreground=gruvbox["yellow"],
                    change_command='brightnessctl set {0}%',
                ),
                widget.Sep(linewidth=1, padding=8, foreground=gruvbox["bg3"], size_percent=60),

                # Network Section
                widget.TextBox("\uf1eb ", foreground="#8ec07c", fontsize=16, padding=0),
                widget.Net(
                    format='{down:.0f}{down_suffix} ↓ {up:.0f}{up_suffix} ↑',
                    foreground="#8ec07c",
                    update_interval=2,
                ),
                widget.Sep(linewidth=1, padding=8, foreground=gruvbox["bg3"], size_percent=60),

                 # Storage Section
                 widget.TextBox("󰋽 ", foreground="#b8bb26", fontsize=16, padding=0),
                 widget.DF(
                     format='{u:.0f}{m} / {s:.0f}{m}',
                     visible_on_warn=False,
                     foreground='#b8bb26',
                 ),
                 widget.Spacer(length=10),

                 # Date & Time Section
                 widget.TextBox("\uf073 ", foreground="#ebdbb2", fontsize=16),
                widget.Clock(format="%d-%m-%y  %I:%M %p", foreground=gruvbox["fg"]),
                widget.Spacer(length=10),

                # Battery Section
                widget.Battery(
                    format='{char} {percent:2.0%}',
                    charge_char='󰂄',
                    discharge_char='󰁹',
                    empty_char='󰂃',
                    foreground='#b8bb26',
                    low_foreground='#fb4934',
                    padding=5,
                ),
                widget.Spacer(length=10),
                widget.Systray(padding=10),
                widget.Spacer(length=10),
                widget.TextBox("\uf011", padding=10, foreground=gruvbox["red"], fontsize=16,
                               mouse_callbacks={"Button1": lazy.spawn(os.path.expanduser("~/.config/qtile/power-menu.sh"))}),
                widget.Spacer(length=5),
            ],
            34,
            background="#1d2021f2",
            margin=[0, 10, 10, 10],
            border_width=1,
            border_color="#3c3836",
        )

_screen_cache = []


def generate_screens(output_info):
    global _screen_cache
    screens = []
    used = set()
    for output in output_info:
        screen = None
        for cached_output, cached_screen in _screen_cache:
            if id(cached_screen) not in used and cached_output == output:
                screen = cached_screen
                break
        if screen is None:
            screen = Screen(bottom=_build_bar())
        used.add(id(screen))
        screens.append(screen)
    _screen_cache = list(zip(output_info, screens))
    return screens


screens = []


mouse = [
   Drag([mod], "Button1", lazy.window.set_position_floating(), start=lazy.window.get_position()),
   Drag([mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()),
   Click([mod], "Button2", lazy.window.bring_to_front()),
]
dgroups_key_binder = None
dgroups_app_rules = []  # type: list
follow_mouse_focus = True
bring_front_click = False
floats_conversion_rules = []
cursor_warp = False
floating_layout = layout.Floating(
    float_rules=[
        # Run the utility of `xprop` to see the wm class and name of an X client.
        *layout.Floating.default_float_rules,
        Match(wm_class="confirmreset"),  # gitk
        Match(wm_class="makebranch"),  # gitk
        Match(wm_class="maketag"),  # gitk
        Match(wm_class="ssh-askpass"),  # ssh-askpass
        Match(title="branchdialog"),  # gitk
        Match(title="pinentry"),  # GPG key password entry
        Match(wm_class="pavucontrol"), # Audio control
        Match(wm_class="floating"), # Custom class for htop or others
        Match(wm_class="feh"), # termlearn graph viewer (auto-centered)
    ]
)
auto_fullscreen = True
focus_on_window_activation = "smart"
reconfigure_screens = True
auto_minimize = True
wl_input_rules = None
# Autostart script
@hook.subscribe.startup
def autostart():
    home = os.path.expanduser('~/.config/qtile/autostart.sh')
    if os.path.exists(home):
        subprocess.Popen([home])


# Applications that automatically hide the bottom bar when focused
AUTOHIDE_BAR_APPS = {
    "brave-browser",
    "brave",
    "google-chrome",
    "chromium",
    "firefox",
}


def update_bar_visibility():
    try:
        if not qtile or not qtile.current_screen:
            return
        screen = qtile.current_screen
        if not hasattr(screen, "bottom") or not screen.bottom:
            return

        win = screen.group.current_window if (screen.group and hasattr(screen.group, "current_window")) else None
        should_hide = False
        if win and hasattr(win, "get_wm_class"):
            wm_classes = win.get_wm_class() or []
            classes = [c.lower() for c in wm_classes]
            if any(c in AUTOHIDE_BAR_APPS for c in classes):
                should_hide = True

        screen.bottom.show(not should_hide)
    except Exception:
        pass


@hook.subscribe.focus_change
def on_focus_change():
    update_bar_visibility()


@hook.subscribe.setgroup
def on_setgroup():
    update_bar_visibility()


@hook.subscribe.client_killed
def on_client_killed(client):
    update_bar_visibility()


# XXX: Gasp! We're at the end of the config. In Python, this might be a 
# OS-specific name, but it's usually just 'qtile'.
wmname = "LG3D"
