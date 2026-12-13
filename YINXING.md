# Tempest: Yinxing Edition

<table>
<tr>
<td width="40%" valign="top"><img src="docs/img/tempest_yinxing_logo.png" alt="Yinxing Edition boot splash" width="100%"></td>
<td valign="top">This fork's firmware is <b>Tempest: Yinxing Edition</b>: the boot splash is a dark red flying wing over the TEMPEST wordmark on a green horizon line with a mirrored, fading YINXING (<code>tools/vfo3/mock_yinxing.py</code>), and the flasher is titled to match. The theme list has Stock, Dark, Infrared and Ghost.<br><br>Two themes are new: <b>Infrared</b> (black and red) and <b>Ghost</b> (black and green). Pick them in Menu → Radio Setting → <b>16 Theme</b>. They are for the HA1G (P003) and HA1UV (P003U) builds.</td>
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

On the standby screen a long press on `1`, `2` or `3` fills the screen **red**, **white** or **green** at full backlight (red keeps night vision). Another long press switches colour; a short press on one of them, or any other key, turns it off, and PTT turns it off and transmits. The backlight returns to your setting. Details are in [MANUAL.md](MANUAL.md). It is in both the HA1G and HA1UV builds and has **not been tried on a radio yet**.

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

`yinxing/tools/verify_themes.py IMG.bin scope_cave.sym` runs the firmware's own `th_map` in Unicorn for Dark, Ghost and Stock and compares it with a model of the mapper.

On macOS (Apple clang, no `ld.lld`/`llvm-objcopy`/`llvm-nm`) it was built with Zig's `ld.lld` and `objcopy` plus `yinxing/tools/nm.py` standing in for `llvm-nm`, and Keystone running as x86_64 under Rosetta. That build is **not byte-identical** to the release (different compiler), but the unmodified source built the same way passes all the emulator tests, as do both Ghost builds.

## S-meter and soft-key bar
The S-meter fill is a ramp that gets brighter with strength: S1-S3 #64D6A4, S3-S6 text green #75F271, S6-S9 #94FD7C, above S9 lime #D5FF77. The empty part of the meter is the dark #10322A and there is a 1 px gap at S3, S6 and S9. The Menu / Exit bar at the bottom has no fill (screen background); menu title bars keep theirs.

## Icons
The 30 true-colour menu and status icons (antenna, signal bars, speaker, lock, headphones, arrows, weather and so on) are drawn for a white screen and bypass the colour API, so Ghost recolours them in the pixel converter: white becomes the background, blue and black glyphs become the text green, red and yellow details become lime. Other themes draw them as stock.

## Flashing
`yinxing/flasher.html` is the stock flasher page with both patches (`P003-Yinxing`, `P003U-Yinxing`) embedded; `yinxing/*.json` are the same patches on their own. Open the page in Chrome or Edge and pick your own stock V1.01.14.002 file. The patches contain no Retevis code; built `.bin` files do, so they are not in this repository.

**Not tested on a radio.**
