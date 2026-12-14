#!/usr/bin/env python3
"""Lock the Character, Lock the Look - entry generator (stdlib only)."""
import os
from pathlib import Path

FORMULA = """LOCK FORMULA - Kira Vale, 22, courier
1 REF: 3-view sheet, neutral+smile. Anchors: heart face, amber eyes, scar L brow, black bob+teal undercut, 1:7 slim. Palette #FF4D6D #00C2A8 #111827. Outfit lock: red jacket, white tee, black cargo, sneakers, teal satchel.
2 SHOT TEMPLATE: [Kira+anchors][ACTION][CAMERA 35mm push-in][LIGHT soft key+neon rim][STYLE anime-3D 24fps] NEG: extra fingers, face drift, text, blur.
3 CONTINUITY: Seed 4217 fixed; ref R1 first always; LoRA kira_v3 0.8; lock outfit/prop/background plate per arc; match axis/eyeline; cut on action, 6f dissolve=time jump.
4 SOUND: Voice alto, fast, rasp. Dialogue <=12 words/shot, 0.4s beat /; lip-sync phoneme+jaw check per frame. Ambience rain -18dB; music synth 100BPM -14dB; SFX on contact.
5 QC: Upscale 2x to 1080p; interpolate to 48fps if judder; deflicker, fix artifacts hands/eyes at 200%. Export H.264 1080p 20Mbps sRGB AAC 48kHz.
6 FIX: Drift>LoRA 0.9, denoise-0.1; Mouth off>shorten line, resync; Flicker>lock light/seed."""


def validate(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("formula must be non-empty")
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"formula length {len(text)} out of 1-1000")
    return text


def main() -> None:
    text = validate(FORMULA)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    print(f"wrote entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
