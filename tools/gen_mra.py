#!/usr/bin/env python3
"""Generate MRAs for the Qix core straight from MAME source. Engine: RodimusCoresMaster_MiSTer/tools/mra_lib.py
(its docstring has the release layout, the ioctl index map and the game-ID block).

Usage:
    gen_mra.py <releases_dir> [set ...]      (no sets: every supported, working set)
    gen_mra.py --check                       every GAME() in DRIVERS accounted for, every ROM_START parsed

The top level reads only byte 0 of the game-ID block (the game: 00 Qix, 01 Complex X, 02 Space Dungeon, 03 Kram,
04 Zoo Keeper, 05 Slither, 06 Electric Yo-Yo); the inputs are the board's own wiring in Arcade-Qix.sv, so the block's
port bytes are not read (passaudit 8d: a top that reads no input slots is not matched).
Index 0 (qix_dispatcher.sv download decode): data CPU ROM, video CPU ROM, sound CPU ROM, back to back:
    other sets: data 0xA000-0xFFFF -> 0x0000, video 0xA000-0xFFFF -> 0x6000, sound 0xD000-0xFFFF -> 0xC000
    Zoo Keeper: data 0x8000-0xFFFF -> 0x0000, video 0xA000-0x11FFF -> 0x8000, sound 0xD000-0xFFFF -> 0x10000
Index 2: the 68705 MCU program (MCU sets). Index 4: the 1 KB CMOS RAM (NVRAM).
"""
import re
import sys
sys.path.insert(0, "/Work/Projects/RodimusCoresMaster_MiSTer/tools")
import mra_lib

MACHINES = ("qix", "mcu", "zookeep", "zookeepbl", "slither")
# region -> (start of the window in the MAME region, ioctl index, base, size)
WINDOWS = {"maincpu": (0xA000, 0, 0x0000, 0x6000), "videocpu": (0xA000, 0, 0x6000, 0x6000),
           "audiocpu": (0xD000, 0, 0xC000, 0x3000), "mcu": (0x0000, 2, 0x0000, 0x0800)}
WINDOWS_ZK = {"maincpu": (0x8000, 0, 0x0000, 0x8000), "videocpu": (0xA000, 0, 0x8000, 0x8000),
              "audiocpu": (0xD000, 0, 0x10000, 0x3000), "mcu": (0x0000, 2, 0x0000, 0x0800)}

class Core(mra_lib.Core):
    RBF = "Qix"
    DRIVERS = ["qix.cpp"]
    MACRO_HEADERS = []
    ARTWORK = False
    PLAYERS = "2 (alternating)"
    # the game byte (game-ID byte 0) per parent
    GAME_BYTE = {"qix": 0x00, "complexx": 0x01, "sdungeon": 0x02, "kram": 0x03, "zookeep": 0x04, "slither": 0x05,
                 "elecyoyo": 0x06}
    SUPPORTED = {("qix", "empty_init"): 0, ("mcu", "empty_init"): 0, ("zookeep", "empty_init"): 0,
                 ("zookeepbl", "empty_init"): 0, ("slither", "empty_init"): 0}
    NVRAM = {m: 1024 for m in MACHINES}
    WINDOWS, WINDOWS_ZK = WINDOWS, WINDOWS_ZK
    REGION_OVERRIDE = {m: {r: w[1:] for r, w in (WINDOWS_ZK if m.startswith("zookeep") else WINDOWS).items()}
                       for m in MACHINES}
    PORTS = []          # the top level wires the board's inputs itself and reads no port bytes (see above): idle 0xFF
    SKIP = {"krame": "MAME MACHINE_UNEMULATED_PROTECTION (encrypted 6809, kram3 board): not on this core",
            "zookeepbl": "bootleg without the 68705 coin MCU (machine zookeepbl = qix + zookeep maps): the core's Zoo Keeper "
                         "path needs the MCU; a no-MCU Zoo Keeper mode would be new board logic"}
    # owner's button layouts (J1: 15 slots, Test Advance / Next Line / Slew on the pad), per parent
    BUTTONS = {
        "qix":      ("Draw Fast,Draw Slow,Test Advance,-,Coin,Start 1P,Start 2P,Pause,-,-,-,-,Test Next Line,Test Slew Up,Test Slew Down", "A,B,X,Select,Start,R,L"),
        "complexx": ("Jump,-,Test Advance,-,Coin,Start 1P,Start 2P,Pause,-,-,-,-,Test Next Line,Test Slew Up,Test Slew Down", "R,X,Select,Start,Y,L"),
        "sdungeon": ("-,-,Test Advance,-,Coin,Start 1P,Start 2P,Pause,-,-,-,-,Test Next Line,Test Slew Up,Test Slew Down", "X,Select,Start,R,L"),
        "elecyoyo": ("-,-,Test Advance,-,Coin,Start 1P,Start 2P,Pause,-,-,-,-,Test Next Line,Test Slew Up,Test Slew Down", "X,Select,Start,R,L"),
        "kram":     ("Walls,Bustout,Test Advance,-,Coin,Start 1P,Start 2P,Pause,-,-,-,-,Test Next Line,Test Slew Up,Test Slew Down", "A,B,X,Select,Start,R,L"),
        "zookeep":  ("Jump,-,Test Advance,-,Coin,Start 1P,Start 2P,Pause,-,-,-,-,Test Next Line,Test Slew Up,Test Slew Down", "A,X,Select,Start,R,L"),
        "slither":  ("Fire Up,Fire Down,Test Advance,-,Coin,1 Player,2 Player,Pause,-,-,-,-,Test Next Line,Test Slew Up,Test Slew Down", "A,B,X,Select,Start,R,L"),
    }
    SERIES_BY_PARENT = {"qix": ("Qix", "Puzzle"), "complexx": ("Complex X", "Shooter"),
                        "sdungeon": ("Space Dungeon", "Shooter"), "elecyoyo": ("The Electric Yo-Yo", "Maze"),
                        "kram": ("Kram", "Breakout"), "zookeep": ("Zoo Keeper", "Action"),
                        "slither": ("Slither", "Shooter")}

    def root(self, g):
        return g["parent"] or g["name"]

    def variant(self, g):
        return self.GAME_BYTE[self.root(g)]

    def pre_place(self, segs, g, variant):
        w = self.WINDOWS_ZK if g["machine"].startswith("zookeep") else self.WINDOWS
        out = []
        for s in segs:
            lo = w[s["region"]][0] if s["region"] in w else 0
            if s["dst"] < lo:
                raise SystemExit(f'{g["name"]}: {s["name"]} at {s["dst"]:#x} below the {s["region"]} window {lo:#x}')
            out.append(dict(s, dst=s["dst"] - lo))
        return out

    def mra(self, g, games, with_art=False):
        names, pad = self.BUTTONS[self.root(g)]
        text = super().mra(g, games, with_art)
        text, n = re.subn(r'<buttons [^>]*/>', f'<buttons names="{names}" default="{pad}"/>', text)
        assert n == 1, g["name"]
        if g["machine"] == "slither":
            text = re.sub(r'<joystick>[^<]*</joystick>', '<joystick>Trackball</joystick>', text)
        return text


if __name__ == "__main__":
    Core().main(sys.argv)
