# Black_Arch - Omarchy Theme

A dead simple theme for the digital minimalist. (Inspired by Felix theme)
<img width="2237" height="1397" alt="screenshot-2026-01-08_18-38-59" src="https://github.com/user-attachments/assets/58d71b64-6f70-4a1d-a5b7-d2d5cfd1a886" />
<img width="2237" height="1397" alt="screenshot-2026-01-07_20-08-11" src="https://github.com/user-attachments/assets/de886e32-249a-4abd-813c-da67092f0953" />

<img width="2240" height="1400" alt="screenshot-2025-12-12_12-45-16" src="https://github.com/user-attachments/assets/d0b5e7fc-9b5c-4e3b-a0d8-71cd89a3c9b4" />
<img width="2240" height="1400" alt="screenshot-2026-01-05_12-55-18" src="https://github.com/user-attachments/assets/af3e59da-f237-4101-a574-b2fb1086761d" />


## Installation

To install this theme, simply use the `omarchy-theme-install` command:

```sh
omarchy-theme-install https://github.com/ankur311sudo/black_arch.git
```

---

## This fork: BlackWhite Warmer

Black, warm off-white text, and a few soft colors that each mean one thing.

All colors live in **`extras/palette.py`**. To change one:

```sh
python3 extras/build.py && omarchy theme refresh
```

- Code: strings sand, constants peach, keywords rose, types sage, functions blue. Variables are the brightest text. No bold.
- Status: red errors, amber warnings and changes, green additions, teal info. `palette.py` refuses a status color that looks like a code color, or text under 4.5:1 contrast.

What the build writes:

- `colors.toml`, which Omarchy renders the terminals and most apps from, plus the shipped terminal files and `shell.lock.toml` (lock screen field).
- `btop.theme`: gray frames, color only for load.
- `extras/zed/blackwhite.json`: *BlackWhite*, *BlackWhite Warm* and *BlackWhite Warmer* for Zed. Symlink it into `~/.config/zed/themes/`. My Neovim config reads the same file.
- `extras/herdr/`: `themes/blackwhite-warmer.json` for the Herdr app, `theme.toml` for the TUI.

```sh
omarchy-theme-install https://github.com/edgarsgogolevs/black_arch.git
```
