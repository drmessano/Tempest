# Ghost theme (fork)

A fourth theme for the HA1G (P003) and HA1UV (P003U) builds: Menu → Radio Setting → **16 Theme** → **Ghost**.

![Ghost theme](docs/img/ghost_theme.png)

| Role | Colour |
|---|---|
| Text, including text on bars | `#75F271` |
| **Transmit** | `#D5FF77` panel with black text |
| Other accents | `#94FD7C`, `#5AC76C`, `#4EB086` |
| Background and inactive VFO | `#05100C` (black) |
| Active VFO and selected menu row | `#75F271` bar with black text (inverse of the inactive VFO) |
| Header and Menu/Exit bar | `#10322A` |
| Waterfall | dark teal up through the palette to `#D5FF77` |

There is no red: transmit is the lime (the brightest colour on screen). Stock, Dark and Tactical are unchanged.

## What changed
Only `tools/vfo3/scope/scope.c` in `ha1g/src` and `ha1uv/src`:
- a third entry in `THEMES[]` and a fourth row in `WF_PAL[]`, `TH_TXT[]`, `pg_n()`;
- `th_map` accepts theme 3, `th_apply` accepts row 3;
- storage: the theme still lives in EEPROM `0xFC` bits 5-6. Ghost is `3` **with bit 7 clear**, so a blank `0xFF` byte still means Stock (Ghost would otherwise collide with "blank").

## Building
`build.sh` insists on the released sha256, which a changed `scope.c` can never match. `build_dev.sh` is `build.sh` without that final check (it still checks the stock file and every intermediate stage). Run it with `--test` for the emulator checks:

```sh
cd ha1uv/src && ./build_dev.sh /path/to/HA1UV_V1.01.14.002_20260422.bin out --test
```

`ghost/tools/verify_ghost.py IMG.bin scope_cave.sym` runs the firmware's own `th_map` in Unicorn for Dark, Ghost and Stock and compares it with a model of the mapper.

On macOS (Apple clang, no `ld.lld`/`llvm-objcopy`/`llvm-nm`) it was built with Zig's `ld.lld` and `objcopy` plus `ghost/tools/nm.py` standing in for `llvm-nm`, and Keystone running as x86_64 under Rosetta. That build is **not byte-identical** to the release (different compiler), but the unmodified source built the same way passes all the emulator tests, as do both Ghost builds.

## Flashing
`ghost/flasher.html` is the stock flasher page with both Ghost patches (`P003-Ghost`, `P003U-Ghost`) embedded; `ghost/*.json` are the same patches on their own. Open the page in Chrome or Edge and pick your own stock V1.01.14.002 file. The patches contain no Retevis code; built `.bin` files do, so they are not in this repository.

**Not tested on a radio.**
