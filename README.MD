<p align="center">
  <img src="Useful Information/ComplexX.png" width="260">
  <img src="Useful Information/Kram.png" width="260">
  <img src="Useful Information/Qix.png" width="260">
  <img src="Useful Information/Slither.png" width="260">
  <img src="Useful Information/SpaceDungeon.png" width="260">
  <img src="Useful Information/ElectricYoYo.png" width="260">
  <img src="Useful Information/ZooKeeper.png" width="260">
</p>

<h1 align="center">Qix FPGA Core</h1>

<p align="center">
  Arcade hardware implementation for MiSTer FPGA
</p>

---

## Overview

FPGA implementation of **Qix (1981)** and the other games on Taito America's Qix hardware, 1981–1984: two 6809 CPUs
sharing a 256×256 bitmap, a 6802 sound board, and on most games a 68705 coin MCU. One core runs them all; the `.mra`
you launch selects the game.

This core targets MiSTer FPGA and aims for accurate gameplay behavior, video timing, and sound reproduction.

---

## Core Information

| Field        | Value |
|--------------|--------|
| Core Name    | Qix |
| Developer    | Taito America Corporation (Slither: Century II / GDI) |
| Players      | 1–2 alternating |

## Games

7 games, plus 10 other versions in `_alternatives`:

| Game | Year | Genre | MAME set | Other versions (`_alternatives`) |
|------|------|-------|----------|----------------------------------|
| Complex X | 1984 | Shooter | `complexx` | – |
| Kram | 1982 | Breakout | `kram` | Kram (`krama`) |
| Qix | 1981 | Puzzle | `qix` | Qix (Set 2, Smaller Roms), (Set 2, Larger Roms), (Set 3, Earlier), Qix II (Tournament) |
| Slither | 1982 | Shooter | `slither` | Slither (Set 2) |
| Space Dungeon | 1981 | Shooter | `sdungeon` | Space Dungeon (Larger Roms) |
| The Electric Yo-Yo | 1982 | Maze | `elecyoyo` | The Electric Yo-Yo (`elecyoyoa`) |
| Zoo Keeper | 1982 | Action | `zookeep` | Zoo Keeper (Set 2), (Set 3) |

Not included: Kram (encrypted), whose protection MAME does not emulate, and the Zoo Keeper bootleg, which has no coin
MCU.

---

## Controls

Default MiSTer gamepad mapping:

| Games | D-Pad / Joystick | A | B | X | Y | Select | Start | Right Shoulder | Left Shoulder |
|-------|------------------|---|---|---|---|--------|-------|----------------|---------------|
| Qix (and versions) | Move | Draw Fast | Draw Slow | Test Advance | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |
| Kram | Move | Walls | Bustout | Test Advance | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |
| Zoo Keeper | Move | Jump | – | Test Advance | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |
| The Electric Yo-Yo | Move | – | – | Test Advance | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |
| Slither | Trackball (also mouse, analog stick) | Fire Up | Fire Down | Test Advance | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |
| Complex X | Move; right stick fires | – | – | Test Advance | 2 Player Start | Insert Coin | 1 Player Start | Jump | Pause |
| Space Dungeon | Move; right stick fires | – | – | Test Advance | – | Insert Coin | 1 Player Start | 2 Player Start | Pause |

Test Next Line, Test Slew Up and Test Slew Down (the operator setup screens) have no default button; map them in the
OSD if you need them.

---

## Features

- Arcade-accurate CPU timing
- Every game's settings and high scores kept in its CMOS RAM, saved as NVRAM (Autosave NVRAM option)
- Twin-stick firing for Complex X and Space Dungeon (right analog stick)
- Slither trackball with a 16-step speed option
- Flip Screen option: the whole picture turned 180° in the core (HDMI and analog)
- MiSTer-compatible .mra provided
- Verified ROM definitions with checksums

---

## ROM Requirements

ROM files are **not included**.

To use this arcade core, you must provide legally obtained ROM files.

To simplify setup:

- `.mra` files are provided in the **Releases** section.
- The `.mra` specifies all required ROM files along with checksums.
- The ROM `.zip` filename corresponds to the naming convention used by the MAME project.

For setup instructions and environment configuration, refer to:

MiSTer Arcade ROM guide:  
https://github.com/MiSTer-devel/Main_MiSTer/wiki/Arcade-Roms

---

## Installation

1. Copy the core `.rbf` file to your MiSTer `/_Arcade/cores` folder.
2. Copy the `.mra` files to your MiSTer `/_Arcade` folder, including the `_alternatives` folder (other versions of
   the games).
3. Place the appropriate ROM `.zip` files in your `/games/mame` directory.
4. Launch the core from the MiSTer Arcade menu.

---

## Legal Notice

This project contains **no copyrighted game data**.

Users are responsible for obtaining and using ROM files in accordance with applicable laws.

Do not request ROM files in issues or discussions.

---

## Credits

FPGA core development: RodimusFVC  
Original arcade games © Taito America Corporation; Slither © Century II (GDI license)

---
