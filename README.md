[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/tachyon0215/muse-lockchar1214-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/tachyon0215/muse-lockchar1214-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

# Lock the Character, Lock the Look

## Formula

```
LOCK FORMULA - Kira Vale, 22, courier
1 REF: 3-view sheet, neutral+smile. Anchors: heart face, amber eyes, scar L brow, black bob+teal undercut, 1:7 slim. Palette #FF4D6D #00C2A8 #111827. Outfit lock: red jacket, white tee, black cargo, sneakers, teal satchel.
2 SHOT TEMPLATE: [Kira+anchors][ACTION][CAMERA 35mm push-in][LIGHT soft key+neon rim][STYLE anime-3D 24fps] NEG: extra fingers, face drift, text, blur.
3 CONTINUITY: Seed 4217 fixed; ref R1 first always; LoRA kira_v3 0.8; lock outfit/prop/background plate per arc; match axis/eyeline; cut on action, 6f dissolve=time jump.
4 SOUND: Voice alto, fast, rasp. Dialogue <=12 words/shot, 0.4s beat /; lip-sync phoneme+jaw check per frame. Ambience rain -18dB; music synth 100BPM -14dB; SFX on contact.
5 QC: Upscale 2x to 1080p; interpolate to 48fps if judder; deflicker, fix artifacts hands/eyes at 200%. Export H.264 1080p 20Mbps sRGB AAC 48kHz.
6 FIX: Drift>LoRA 0.9, denoise-0.1; Mouth off>shorten line, resync; Flicker>lock light/seed.
```

Length: 995 characters.

## Selection reason

A wins because its anchors, fixed seed/LoRA, and per-shot sound/QC defaults are the most concrete, transferable, and checkable across any scene.

See `SELECTION.md` for the three candidates and the comparison table.

## How it works

`main.py` (Python standard library only, deterministic, no network) holds the formula in `FORMULA`, validates it with `validate()` (non-empty, non-whitespace, 1–1000 characters), and writes it as UTF-8 bytes to `entry.txt` in the output directory given by the `MAKEFUN_OUTPUT_DIR` environment variable, defaulting to `/output`.

Run:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/lockchar-out python3 main.py
```
