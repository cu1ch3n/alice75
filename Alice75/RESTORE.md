# Set up or restore the Alice75

This layout was recorded on a FEKER Alice75 with USB ID `36B0:3016`, VIA protocol 12, four layers, and a 6 by 16 matrix. Check your board revision before applying the codes below.

## Connect to VIA

1. Connect the keyboard by USB. Hold **Fn** beside the right spacebar and tap **S** to switch to Mac mode.
2. Open [VIA](https://usevia.app/) in a browser with WebHID support and authorize the Alice75.
3. If VIA does not recognize the board, turn on **Show Design tab** in **Settings**. In **Design**, leave **Use V2 definitions** off and load [Alice75.json](Alice75.json), the [original FEKER definition](https://cdn.fekergaming.com/download/Alice75.JSON).
4. Back up your existing layout in VIA before editing. Open **Configure > Keymap** and select **layer 1**. VIA saves each key change to the keyboard as you make it.

The device definition belongs in **Design**. The text snapshots and Typeless JSON files are references for manual setup. VIA's **Load Saved Layout** requires its own export format.

## Apply or undo individual changes

Use the **Current** column to reproduce the layout or **Baseline** to restore individual keys. Rows and columns start at zero. All seven positions are on the macOS base layer, L1.

| Physical position | Matrix | Current | Baseline |
| --- | --- | --- | --- |
| Del between F12 and the knob | R2 C14 | F1 `0x003A` | Delete `0x004C` |
| Home | R2 C15 | Delete `0x004C` | Home `0x004A` |
| End | R3 C14 | F18 `0x006D` | End `0x004D` |
| PgUp | R3 C15 | F17 `0x006C` | Page Up `0x004B` |
| PgDn | R4 C15 | F16 `0x006B` | Page Down `0x004E` |
| Left Win | R5 C1 | Command `0x0800` | Left GUI `0x00E3` |
| Left Alt | R5 C2 | Option `0x0400` | Left Alt `0x00E2` |

For the left modifiers, use the recorded codes if your board swaps Command and Option in Mac mode. The intended order from the left is **Control, Command, Option, left spacebar**. Test both modifier keys after changing them.

To bring back one-key transcript paste, assign **Control + Command + V** (`0x0919`) to Home. This matches the [previous snapshot](keymap-with-snipaste.txt). Leave the top-right Del position on F1 to keep Snipaste capture.

## Check the result

- Type a few characters and place the cursor between them. Both **Home** and **Fn + Del** should delete the character to the right.
- With Snipaste open, tap **Del** beside the knob. Press **Esc** to dismiss the capture overlay.
- In Typeless, compare the [current shortcuts](shortcuts-after.json) with the [original shortcuts](shortcuts-before.json). To undo the app changes, remove only the added F16, F17, and F18 bindings.
- Close VIA and run `uv run check.py --live` from the repository root. It always compares against the [current snapshot](keymap-home-del.txt), so any keys you intentionally restored will appear as differences.

[Back to the keymap](../README.md)
