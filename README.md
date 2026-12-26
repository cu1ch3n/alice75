# Alice75 Keymap

A macOS layout for the FEKER Alice75. The key next to the knob starts a screenshot. The four keys down the right edge handle forward delete, questions, translation, and dictation. The Windows layer and both Fn layers keep their original mappings.

| Physical key | Action | Sends |
| --- | --- | --- |
| Del between F12 and the knob | Start a region capture in [Snipaste](https://www.snipaste.com/) | F1 |
| Home | Delete the character to the right of the cursor | Delete |
| End | Ask a question in [Typeless](https://www.typeless.com/) | F18 |
| PgUp | Translate speech in Typeless | F17 |
| PgDn | Start or stop dictation in Typeless | F16 |

**Fn + Del** still deletes forward. Pressing the knob still toggles mute. Use **Control + Command + V** to paste the last transcript.

## Set up the keyboard

1. Hold **Fn** beside the right spacebar and tap **S**. A blue flash confirms Mac mode. **Fn + A** switches back to Windows mode with a green flash.
2. If the keyboard already has this layout, skip to the app settings. Otherwise, connect it over USB and follow the [VIA setup and recovery guide](Alice75/RESTORE.md). The guide lists all seven changes on layer 1, including the two left modifiers.
3. In Snipaste, set the capture shortcut to **F1**. In Typeless, bind **F16** to Dictation, **F17** to Translation, and **F18** to Ask Anything. The [shortcut reference](Alice75/shortcuts-after.json) also lists the original combinations.
4. Focus a text field and tap **PgDn**. Tap it again to finish recording, or press **Esc** to cancel. If the page scrolls instead, check the keyboard mode first.

## Verify the layout

From the repository root, run the offline check with Python 3.9 or later.

```sh
python3 check.py
```

To compare a connected keyboard with the [current keymap](Alice75/keymap-home-del.txt), close any VIA tab using the device, connect one Alice75 over USB, and run the live check with [uv](https://docs.astral.sh/uv/).

```sh
uv run check.py --live
```

The [checker](check.py) reads all 384 matrix positions across four layers. Each mismatch includes the layer, row, column, expected code, and actual code. It never changes the keyboard or triggers app shortcuts.

## Saved layouts

Each snapshot records the full four-layer keymap at one stage. Use the files for comparison when applying or reverting changes in VIA.

| Snapshot | Change |
| --- | --- |
| [Baseline](Alice75/keymap-before.txt) | Initial readout from this keyboard |
| [Typeless](Alice75/keymap-after.txt) | Assign the right column to paste, ask, translate, and dictate |
| [Modifiers](Alice75/keymap-with-modifiers.txt) | Set the left Win and Alt positions to Command and Option |
| [Snipaste](Alice75/keymap-with-snipaste.txt) | Assign the top-right Del key to F1 |
| **[Current](Alice75/keymap-home-del.txt)** | Replace one-key transcript paste on Home with forward delete |

The [VIA device definition](Alice75/Alice75.json) comes from [FEKER](https://www.fekergaming.com/download/alice75qmk/). It describes the board's physical layout and controls. Loading it in VIA leaves the saved key assignments on the keyboard untouched.
