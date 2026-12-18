# neru-config

My config for [Neru](https://github.com/y3owk1n/neru), the keyboard-driven mouse replacement, on macOS. Written against Neru v1.63.0.

## What's in it

- `config.toml`: the Neru config.
- `snap-next.py`: a small script that cycles the cursor through clickable elements, nearest first. Neru's built-in `snap` stays on the same element when pressed again; this one moves on to the next nearest.

## Install

```sh
git clone https://github.com/Guidez-travel/neru-config ~/.config/neru
neru config validate
neru config reload
```

The config calls the script at `~/.config/neru/snap-next.py`, so keep the two files together there. The script needs Python 3 and `neru` on the `PATH`.

## Global hotkeys

| Key | What it does |
|---|---|
| Cmd+Alt+M | Toggle mouse mode |
| Cmd+Alt+P | Open mouse mode and snap to the nearest clickable element |
| Cmd+Alt+C | Recursive grid over the whole screen |
| Cmd+Alt+X | Recursive grid opened at the cursor (`--zoom-to-depth 2`) |
| Cmd+Shift+G | Grid, then left click |
| Cmd+Alt+. | Hints, then left click |
| Cmd+Shift+S | Scroll mode |
| Cmd+Alt+O | Move the cursor to the center of the screen |
| Cmd+Alt+N | Move the cursor to the next monitor |
| Ctrl+Shift+L / Ctrl+Shift+R | Left / right click at the cursor |
| Cmd+Ctrl+Shift+L | Cmd + left click |

## Mouse mode

A custom mode (`[modes.mouse]`) with no overlay: the cursor only moves when a key is pressed.

| Key | What it does |
|---|---|
| Arrows or W/A/S/D | Move the cursor 10 px |
| Shift + arrows or W/A/S/D | Move the cursor 50 px |
| `p` | Snap to the nearest clickable element; press again for the next nearest |
| Shift+P | Undo the last `p` jump; repeat to return to where the cursor started |
| `h` / `j` / `k` / `l` | Snap to the next element left / down / up / right |
| `v` | Drag: hold the left button, press again to release |
| Shift+L / Shift+R | Left / right click, then exit |
| `q` or Escape | Exit |

`p` measures distance from where the cursor was before the first press, so repeated presses spread outward from that spot. Moving the cursor any other way starts the cycle over.

## Scroll mode

Neru's default scroll keys (`j`/`k`, `h`/`l`, `u`, `gg`, Shift+G) still apply. These are added on top:

| Key | What it does |
|---|---|
| W/A/S/D | Move the cursor 10 px, to pick what gets scrolled |
| `y` | Page down (pairs with `u` for page up; `d` is taken by cursor-right) |
| Cmd+J / Cmd+K | Scroll down / up with Cmd held, which zooms in most apps |
| Shift+L / Shift+R | Left / right click, then exit |
| `q` | Exit |

## Grid mode

Cell labels use `fghjklzxcvbnmeru`, leaving W/A/S/D free for cursor movement.

| Key | What it does |
|---|---|
| W/A/S/D | Move the cursor 10 px |
| Shift+L / Shift+R | Left / right click, then exit |
| Ctrl+Shift+L / Ctrl+Shift+R | Same, so the global click keys also work inside the mode |
| `q` | Exit |

## Recursive grid mode

A 2x2 grid on `u` `i` `j` `k`: each press keeps one quarter.

| Key | What it does |
|---|---|
| `u` / `i` / `j` / `k` | Keep the top-left / top-right / bottom-left / bottom-right quarter |
| `b` | Go back one step |
| W/A/S/D | Move the cursor 10 px |
| Shift+L / Shift+R | Left / right click, then exit |
| Ctrl+Shift+L / Ctrl+Shift+R | Same, so the global click keys also work inside the mode |
| `q` | Exit |
