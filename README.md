# Alice75 Keymap

A macOS keymap for the FEKER Alice75 with one-tap capture, forward delete, and voice controls.

![Alice75 with Del highlighted beside the knob for screenshots and the right column marked for forward delete, ask, translate, and dictate, from top to bottom.](assets/alice75-line.png)

| Physical key | Sends | Action |
| --- | --- | --- |
| Del (left of knob) | F1 | Capture a region in [Snipaste](https://www.snipaste.com/) |
| Home | Delete | Delete the character to the right |
| End | F18 | Ask [Typeless](https://www.typeless.com/) a question |
| PgUp | F17 | Translate speech |
| PgDn | F16 | Start or stop dictation |

**Fn + Del** still deletes forward. Press the knob to toggle mute. **Ctrl + Cmd + V** pastes the last transcript.

## Setup

1. Press **Fn + S** for Mac mode (blue flash) or **Fn + A** for Windows mode.
2. Follow the [VIA guide](Alice75/RESTORE.md) to apply all seven remaps on layer 1, including left Command and Option. Windows and Fn layers stay unchanged.
3. Set **F1** for Snipaste capture and match **F16** through **F18** to the [Typeless shortcuts](Alice75/shortcuts-after.json).

<details>
<summary>Verify the keymap</summary>

Run `python3 check.py` to check all five snapshots and the [VIA definition](Alice75/Alice75.json).

To compare the keyboard with the [current snapshot](Alice75/keymap-home-del.txt), close VIA, connect over USB, and run `uv run check.py --live`. Both checks are read-only.

</details>
