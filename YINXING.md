# Tempest: Yinxing Edition

<table>
<tr>
<td width="40%" valign="top"><img src="docs/img/tempest_yinxing_logo.png" alt="Yinxing Edition boot splash" width="100%"></td>
<td valign="top">This fork's firmware is <b>Tempest: Yinxing Edition</b>: the boot splash is a dark red flying wing over the TEMPEST wordmark on a green horizon line with a mirrored, fading YINXING (<code>tools/vfo3/mock_yinxing.py</code>), and the flasher is titled to match. The theme list has Stock, Dark, Infrared and Ghost.<br><br>Two themes are new: <b>Infrared</b> (black and red) and <b>Ghost</b> (black and green). Pick them in Menu → Radio Setting → <b>16 Theme</b>. They are for the HA1G, HA1UV and HA2 builds (v1.2.0Y).</td>
</tr>
</table>

<sub>The Infrared and Ghost pictures on this page are renders made by recolouring the stock screenshots with the firmware's own colour rules, not photos of a radio. The small RXB / TXC badges and the tiny text on the transmit card are rougher here than on the real screen.</sub>

## Infrared

<table>
<tr>
<td valign="top"><img src="docs/img/yinxing_infrared_rx.png" alt="Infrared, receiving" width="240"><br><b>Receiving.</b></td>
<td valign="top"><img src="docs/img/yinxing_infrared_tx.png" alt="Infrared, transmitting" width="240"><br><b>Transmitting.</b></td>
<td valign="top"><img src="docs/img/yinxing_infrared_waterfall.png" alt="Infrared, waterfall" width="240"><br><b>Waterfall.</b></td>
</tr>
<tr>
<td valign="top"><img src="docs/img/yinxing_menu_infrared.png" alt="Infrared, theme menu" width="240"><br><b>Theme menu.</b></td>
<td colspan="2" valign="top">

Black and shades of red, no other hue. It replaces Tactical in theme slot 2 (the EEPROM theme field only has four values). Same rules as Ghost (strength ramp, recoloured icons, no fill on the Menu / Exit bar) except the receiving panel: it is dark maroon with bright red text, and the transmitting panel is the bright one.

| Role | Colour |
|---|---|
| Text | `#D61818` |
| Selected VFO / highlights | `#FF3030` |
| Background | `#080000` |
| Header, selection bar, empty meter | `#340606` |
| Receiving VFO | `#5C0A0A` panel, `#FF3030` text |
| Transmitting VFO | `#FF2828` panel, black text |
| Warning tag (tone / bandwidth mismatch) | `#FF2828`, black text |
| S-meter ramp | `#6E0E0E`, `#AA1414`, `#E61C1C`, `#FF4646` (above S9) |
| Waterfall | dark red up to bright red |

</td>
</tr>
</table>

## Ghost

<table>
<tr>
<td valign="top"><img src="docs/img/yinxing_ghost_rx.png" alt="Ghost, receiving" width="240"><br><b>Receiving.</b></td>
<td valign="top"><img src="docs/img/yinxing_ghost_tx.png" alt="Ghost, transmitting" width="240"><br><b>Transmitting.</b></td>
<td valign="top"><img src="docs/img/yinxing_ghost_waterfall.png" alt="Ghost, waterfall" width="240"><br><b>Waterfall.</b></td>
</tr>
<tr>
<td valign="top"><img src="docs/img/yinxing_menu_ghost.png" alt="Ghost, theme menu" width="240"><br><b>Theme menu.</b></td>
<td colspan="2" valign="top">

| Role | Colour |
|---|---|
| Text | `#75F271` |
| Selected VFO (idle) | black, lime `#D5FF77` text |
| Other VFO (idle) | black, `#75F271` text |
| Receiving VFO | `#75F271` panel, black text |
| **Transmitting** VFO | `#D5FF77` panel, black text |
| Header and Menu/Exit bar | `#10322A` |
| Background | `#05100C` (black) |
| Waterfall | dark teal up through the palette to `#D5FF77` |

There is no red: transmit is the lime (the brightest colour on screen). Stock and Dark are unchanged.

</td>
</tr>
</table>

## Flashlight
<img src="docs/img/yinxing_flashlight.png" alt="Flashlight: the whole screen red, white or green" width="420"><br><sub>A mock-up, not a photo: the screen at full backlight in each colour.</sub>

On the standby screen a long press on `1`, `2` or `3` fills the screen **red**, **white** or **green** at full backlight (red keeps night vision). Another long press switches colour; a short press on one of them, or any other key, turns it off, and PTT turns it off and transmits. The backlight returns to your setting. Details are in [MANUAL.md](MANUAL.md). It is in the HA1G, HA1UV and HA2 builds and has **not been tried on a radio yet**.

On the **HA2** the light fills the main screen below the 16-pixel status bar, which stays as it is. The HA1G and HA1UV skip the long press while a frequency is being typed (they read the stock "typing" flag); the HA2 has no such flag found yet, so it skips it for 4 seconds after any keypad key.

## What changed
Upstream Tempest v1.2.0 moved the shared code into `common/`; this fork's changes are on top of it:
- `common/theme.c` (all three radios): `THEMES[]` has Dark, Infrared and Ghost (Infrared replaces Tactical; Ghost is the new fourth theme), and `th_map` has the Ghost rules (bright receiving / transmitting panels turn their white text dark, the Menu / Exit bar rule). Each port provides `th_softbar()`.
- HA1G / HA1UV `scope.c`: the Ghost drawing (meter ramp, panel text, tag text, icons), the flashlight, the fourth waterfall palette, `TH_TXT[]`, `pg_n()`. Storage: the theme still lives in EEPROM `0xFC` bits 5-6; Ghost is `3` **with bit 7 clear**, so a blank `0xFF` byte still means Stock.
- HA2 `addon/tempest.c`: the same Ghost drawing, the flashlight and the Yinxing boot logo (`addon/yx_logo.h`, the same picture as the HA1 one). Storage: settings byte `+0x97` bits 5-6; Ghost is `3`, and only the byte `0xFF` (blank) reads as Stock, because bit 7 is the Soft Key Bar there.
- Branding: Radio Information shows `Tempest v1.2.0Y` (HA1G, HA1UV) or `Tempest v1.2.1Y` (HA2, which upstream versions on its own); the flasher is titled to match.

## Building
`build.sh` insists on the released sha256, which a changed source can never match, but a build with its own revision skips that check (it still checks the stock file and every stage). The Yinxing build is revision `P007` (HA2: `P008`, because upstream's HA2 v1.2.1 release is P007), version `v1.2.0Y` (HA2: `v1.2.1Y`):

```sh
cd ha1uv/src && TEMPEST_REV=P007 TEMPEST_SEMVER=v1.2.0Y TEMPEST_DATE=2026-12-14 ./build.sh /path/to/HA1UV_V1.01.14.002_20260422.bin out --test
cd ha2/src   && TEMPEST_REV=P008 TEMPEST_SEMVER=v1.2.1Y ./build.sh /path/to/HA2_appV1.00.07.007_1111.bin out --test
```

(`ha1g/src` is the same as `ha1uv/src`.) `yinxing/tools/verify_themes.py IMG.bin scope_cave.sym` runs the HA1G firmware's own `th_map` in Unicorn for Dark, Infrared, Ghost and Stock and compares it with a model of the mapper (set `SMAGIC=0x54430007`).

On macOS (Apple clang, no `ld.lld` / `llvm-objcopy` / `llvm-nm`) it was built with Zig's `ld.lld` and `objcopy`, `yinxing/tools/nm.py` standing in for `llvm-nm`, Keystone running as x86_64 under Rosetta, and a shim that lets Apple clang answer `--version` as 18 (`make_cave_clang.sh` insists on LLVM 18). That build is **not byte-identical** to what an LLVM 18 build would give, but the emulator tests (HA1G and HA1UV: all eight scripts; HA2: `verify_ha2.py`, 454 checks) pass.

## S-meter and soft-key bar
The S-meter fill is a ramp that gets brighter with strength: S1-S3 #64D6A4, S3-S6 text green #75F271, S6-S9 #94FD7C, above S9 lime #D5FF77. The empty part of the meter is the dark #10322A and there is a 1 px gap at S3, S6 and S9. The Menu / Exit bar at the bottom has no fill (screen background); menu title bars keep theirs.

## Icons
The 30 true-colour menu and status icons (antenna, signal bars, speaker, lock, headphones, arrows, weather and so on) are drawn for a white screen and bypass the colour API, so Ghost recolours them in the pixel converter: white becomes the background, blue and black glyphs become the text green, red and yellow details become lime. Other themes draw them as stock.

## Flashing
`flasher/index.html` (also copied to `yinxing/flasher.html`) is upstream's v1.2.0 flasher with upstream's own releases replaced by one Yinxing patch per radio (**Tempest v1.2.0Y**; HA2: **v1.2.1Y**, with upstream's v1.2.1 TX power bar fix); the page can still flash a radio back to stock. `yinxing/*-Yinxing-v1.2.0Y.json` are the same patches on their own; `yinxing/tools/make_flasher.py` rebuilds the page from upstream's. Open the page in Chrome or Edge and pick your own stock file (HA1G or HA1UV V1.01.14.002, HA2 V1.00.07.007). The patches contain no Retevis code; built `.bin` files do, so they are not in this repository.

**Not tested on a radio.** That includes the HA2 port of everything on this page, which has only run in the emulator.
